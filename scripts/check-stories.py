#!/usr/bin/env python3
"""Check story pages in content/stories/ against the story wiki rules.

Usage: scripts/check-stories.py [--base REF] [FILE ...]

With no FILE, checks every page in content/stories/ except _index.md. Exits 1 if any
page fails, so it can gate a pull request. Python standard library only, like the other
scripts here, so it runs anywhere the site builds.

A page fails on:
  - an em dash anywhere in the file
  - a missing required front matter field, a slug that does not match the file name,
    a status outside developing / stable / closed, or a draft flag that is not a boolean
  - a published page (draft: false) with no covering episode
  - a `controls` entry that is not a top-level CIS number from 1 to 18 (so "17.x" or
    "4.8" fail: sub-controls belong in the body)
  - a CVE in front matter that the body does not carry
  - an unknown disclosure key, or an open question missing q, raised, check or closed
  - a missing body section
  - a claim line in Timeline, Confirmed, Vendor-attested, Assessed or Alleged with no
    source number, unless it is a "None yet" line
  - a source number used in the page with no matching source
  - a source with no read date, sources not numbered 1..N in order, or a duplicate number
  - against --base (default origin/main), any source on the existing page that has been
    renumbered or deleted. Sources are append-only.

Front matter is read with a small parser for the shapes the archetype uses (scalars,
inline lists, and block lists of strings or of key: value mappings), not full YAML.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STORIES = ROOT / "content" / "stories"
DISCLOSURES = ROOT / "data" / "disclosures.yaml"

EM_DASH = "\u2014"
REQUIRED_FIELDS = [
    "title", "slug", "draft", "status", "summary", "episodes", "assigned", "cves",
    "controls", "vendors", "products", "actors", "disclosure", "law",
    "open_questions", "verify", "lastmod",
]
REQUIRED_SECTIONS = [
    "What happened", "Timeline", "Confirmed", "Vendor-attested", "Assessed", "Alleged",
    "Hype check", "Controls", "On the show", "Corrections", "Sources",
]
CLAIM_SECTIONS = {"Timeline", "Confirmed", "Vendor-attested", "Assessed", "Alleged"}
STATUSES = {"developing", "stable", "closed"}
QUESTION_KEYS = ("q", "raised", "check", "closed")

CONTROL = re.compile(r"^(?:[1-9]|1[0-8])$")
CVE = re.compile(r"^CVE-\d{4}-\d{4,}$")
REF = re.compile(r"\[(\d{1,3})\]")
READ_DATE = re.compile(r"\bread\b[^.]*?\b\d{4}-\d{2}-\d{2}\b", re.I)
SOURCE_LINE = re.compile(r"^(\d+)\.\s+(.*)$")
URL = re.compile(r"\]\((https?://[^)\s]+)\)")
TOP_KEY = re.compile(r"^([A-Za-z_][\w-]*):(?:\s+(.*))?$")
ITEM = re.compile(r"^\s+-\s+(.*)$")
SUB_KEY = re.compile(r"^\s+([A-Za-z_][\w-]*):(?:\s+(.*))?$")


# --- front matter -------------------------------------------------------------------

def scalar(raw):
    s = (raw or "").strip()
    if s in ("", "null", "~"):
        return None
    if s in ("true", "false"):
        return s == "true"
    if s.startswith("[") and s.endswith("]"):
        inner = s[1:-1].strip()
        if not inner:
            return []
        try:
            return json.loads(s)
        except ValueError:
            return [p.strip().strip("\"'") for p in inner.split(",")]
    if len(s) >= 2 and s[0] == s[-1] and s[0] in "\"'":
        return s[1:-1]
    if re.fullmatch(r"-?\d+", s):
        return int(s)
    return s


def parse_front_matter(lines):
    """Return {key: value} for the archetype's shapes."""
    data, key, block = {}, None, None
    for line in lines:
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        top = TOP_KEY.match(line)
        if top:
            key = top.group(1)
            value = top.group(2)
            if value is None or value.strip() == "":
                block = []
                data[key] = block
            else:
                data[key] = scalar(value)
                block = None
            continue
        if block is None:
            continue
        item = ITEM.match(line)
        if item:
            rest = item.group(1)
            sub = re.match(r"^([A-Za-z_][\w-]*):(?:\s+(.*))?$", rest)
            if sub and not rest.startswith(("\"", "'")):
                block.append({sub.group(1): scalar(sub.group(2))})
            else:
                block.append(scalar(rest))
            continue
        sub = SUB_KEY.match(line)
        if sub and block and isinstance(block[-1], dict):
            block[-1][sub.group(1)] = scalar(sub.group(2))
    return data


def split_page(text):
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        return None, None, 0
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            return lines[1:i], lines[i + 1:], i + 1
    return None, None, 0


# --- body ----------------------------------------------------------------------------

def body_sections(body, offset):
    """[(name, [(line_no, text), ...])] for each h2 section, in order."""
    out, current = [], None
    for i, line in enumerate(body, start=offset + 1):
        h2 = re.match(r"^##\s+(.*\S)\s*$", line)
        if h2:
            current = (h2.group(1), [])
            out.append(current)
        elif current is not None:
            current[1].append((i, line))
    return out


def bullets(lines):
    """Top-level '- ' bullets with their wrapped continuation lines joined."""
    items = []
    for no, line in lines:
        if line.startswith("- "):
            items.append([no, line[2:]])
        elif items and line.startswith("  ") and line.strip():
            items[-1][1] += " " + line.strip()
        elif not line.strip():
            continue
    return items


def sources_of(section_lines):
    """[(number, line_no, text)] for the numbered source list."""
    found = []
    for no, line in section_lines:
        m = SOURCE_LINE.match(line)
        if m:
            found.append((int(m.group(1)), no, m.group(2)))
    return found


def git_show(ref, relpath):
    try:
        r = subprocess.run(["git", "-C", str(ROOT), "show", f"{ref}:{relpath}"],
                           capture_output=True, text=True, timeout=60)
    except (OSError, subprocess.TimeoutExpired):
        return None
    return r.stdout if r.returncode == 0 else None


def source_urls(text):
    fm, body, offset = split_page(text)
    if body is None:
        return {}
    secs = dict(body_sections(body, offset))
    out = {}
    for n, _, line in sources_of(secs.get("Sources", [])):
        m = URL.search(line)
        out[n] = m.group(1) if m else line.strip()
    return out


def disclosure_keys():
    try:
        text = DISCLOSURES.read_text(encoding="utf-8")
    except OSError:
        return None
    return {m.group(1) for m in re.finditer(r"^([A-Za-z0-9_-]+):", text, re.M)}


# --- the check -----------------------------------------------------------------------

def check(path, base):
    problems = []
    name = path.name
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as exc:
        return [f"{name}: cannot read: {exc}"]

    for i, line in enumerate(text.split("\n"), start=1):
        if EM_DASH in line:
            problems.append(f"{name}:{i}: em dash")

    fm_lines, body, offset = split_page(text)
    if fm_lines is None:
        return problems + [f"{name}: no front matter between --- lines"]
    fm = parse_front_matter(fm_lines)
    body_text = "\n".join(body)

    for field in REQUIRED_FIELDS:
        if field not in fm:
            problems.append(f"{name}: front matter is missing {field!r}")
    if fm.get("slug") != path.stem:
        problems.append(f"{name}: slug {fm.get('slug')!r} does not match the file name")
    if "status" in fm and fm["status"] not in STATUSES:
        problems.append(f"{name}: status {fm['status']!r} is not one of {sorted(STATUSES)}")
    if "draft" in fm and not isinstance(fm["draft"], bool):
        problems.append(f"{name}: draft must be true or false, got {fm['draft']!r}")
    if fm.get("draft") is False and not fm.get("episodes"):
        problems.append(f"{name}: draft: false with no covering episode in episodes")

    for c in fm.get("controls") or []:
        if not CONTROL.fullmatch(str(c)):
            problems.append(f"{name}: controls entry {c!r} is not a top-level CIS number 1 to 18")
    for cve in fm.get("cves") or []:
        if not CVE.fullmatch(str(cve)):
            problems.append(f"{name}: cves entry {cve!r} is not a CVE ID")
        elif cve not in body_text:
            problems.append(f"{name}: {cve} is in front matter but not in the body")

    keys = disclosure_keys()
    for d in fm.get("disclosure") or []:
        if keys is not None and d not in keys:
            problems.append(f"{name}: disclosure key {d!r} is not in data/disclosures.yaml")

    for j, q in enumerate(fm.get("open_questions") or [], start=1):
        if not isinstance(q, dict):
            problems.append(f"{name}: open question {j} is not a q / raised / check / closed mapping")
            continue
        if not (q.get("q") or "").strip() and all(not q.get(k) for k in ("check", "raised")):
            continue  # the archetype's empty placeholder
        for k in QUESTION_KEYS:
            if k not in q:
                problems.append(f"{name}: open question {j} is missing {k!r}")

    secs = body_sections(body, offset)
    names = [s[0] for s in secs]
    for required in REQUIRED_SECTIONS:
        if required not in names:
            problems.append(f"{name}: missing section '## {required}'")
    by_name = {}
    for sec_name, lines in secs:
        by_name.setdefault(sec_name, []).extend(lines)

    for sec_name in CLAIM_SECTIONS:
        for no, item in bullets(by_name.get(sec_name, [])):
            if item.strip().lower().startswith("none yet"):
                continue
            if not REF.search(item):
                problems.append(f"{name}:{no}: claim in {sec_name} has no source number")

    sources = sources_of(by_name.get("Sources", []))
    numbers = [n for n, _, _ in sources]
    if len(set(numbers)) != len(numbers):
        dupes = sorted({n for n in numbers if numbers.count(n) > 1})
        problems.append(f"{name}: duplicate source numbers {dupes}")
    if numbers != list(range(1, len(numbers) + 1)):
        problems.append(f"{name}: sources are not numbered 1..{len(numbers)} in order: {numbers}")
    for n, no, line in sources:
        if not READ_DATE.search(line):
            problems.append(f"{name}:{no}: source {n} has no read date")

    known = set(numbers)
    source_block = {no for _, lines in secs if _ == "Sources" for no, _l in lines}
    _fm, _body, fm_end = split_page(text)
    for i, line in enumerate(text.split("\n"), start=1):
        if i <= fm_end or i in source_block:
            # Front matter lists such as episodes: [11] are YAML, not citations, and a
            # body line is skipped when it sits inside the Sources block.
            continue
        for m in REF.finditer(line):
            if int(m.group(1)) not in known:
                problems.append(f"{name}:{i}: [{m.group(1)}] has no matching source")

    rel = path.resolve().relative_to(ROOT).as_posix() if path.resolve().is_relative_to(ROOT) else None
    old = git_show(base, rel) if (base and rel) else None
    if old is not None:
        now = source_urls(text)
        for n, url in source_urls(old).items():
            if n not in now:
                problems.append(f"{name}: source {n} on {base} was deleted or renumbered ({url})")
            elif now[n] != url:
                problems.append(f"{name}: source {n} on {base} now points elsewhere: {url} -> {now[n]}")

    return problems


def main(argv):
    base = "origin/main"
    files = []
    args = iter(argv)
    for a in args:
        if a == "--base":
            base = next(args, "")
        elif a in ("-h", "--help"):
            print(__doc__.strip())
            return 0
        else:
            files.append(Path(a))
    if not files:
        files = sorted(STORIES.glob("*.md"))
    files = [p for p in files if p.name != "_index.md"]  # the section page, not a story
    if not files:
        print("no story pages to check")
        return 0

    failed = 0
    for path in files:
        problems = check(path, base)
        if problems:
            failed += 1
            print(f"FAIL {path.name}")
            for p in problems:
                print(f"  - {p}")
        else:
            print(f"PASS {path.name}")
    print(f"{len(files) - failed}/{len(files)} pages pass")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
