---
title: "Unpatched orjson vulnerabilities, and Home Assistant's same-day dependency swap"
slug: orjson-unpatched-vulnerabilities
draft: true
status: developing
summary: "Trail of Bits and OpenAI published five CVEs in orjson on 2026-12-10 with no patched upstream release, after the maintainer did not fix the reported issues. Home Assistant shipped 2026.12.2 the same day, swapping orjson for the patched meteorjson fork, and Nabu Casa disabled Link remote access for instances older than that."
episodes: []
assigned: 12
cves: ["CVE-2026-111182", "CVE-2026-111186", "CVE-2026-111189", "CVE-2026-120505", "CVE-2026-120506"]
controls: ["2", "7", "8", "16"]
vendors: ["Home Assistant", "Nabu Casa", "Trail of Bits", "OpenAI"]
products: ["orjson", "meteorjson", "Home Assistant Core", "Home Assistant Link", "Music Assistant"]
actors: []
disclosure: []
law: ""
open_questions:
  - q: "Does Home Assistant publish a security advisory for the orjson issue, and does it carry these CVE identifiers?"
    raised: 12
    check: "Re-read the Security page's past advisories list and the 2026.12.2 release notes [10] [3]."
    closed: null
    answer: ""
    note: "No entry as of 2026-12-10. The most recent advisory listed is 2026-10-29, CVE-2026-91131 [10], so the Home Assistant disclosure at that point is the release, the dependency change and Nabu Casa's notice, not an advisory page [2] [3] [7]."
  - q: "Does orjson get an upstream fix once the flaws are public, or does the ecosystem move to the fork?"
    raised: 12
    check: "The orjson release feed, and whether downstream projects adopt meteorjson or migrate off the library [1]."
    closed: null
    answer: ""
    note: "No patched upstream release as of the disclosure, and every release back to at least 3.10.6 is affected [1]. Trail of Bits commits to fixing confirmed vulnerabilities in meteorjson until 2027-05-31 [1]."
verify:
  - "Trail of Bits says the maintainer did not acknowledge or fix the reported issues after repeated outreach, including attempts by OpenAI and CERT and a single reply to the Python Software Foundation, while two releases shipped without fixes [1]. That is one side's account of a third party's conduct, and no statement from the maintainer was read. Attribute it rather than stating it flatly."
  - "The CVE record for CVE-2026-111182 lists affected versions as orjson 2.0.10 through 3.13.0 [2] [3], while Trail of Bits gives a conservative lower bound of 3.10.6, July 2024, and says older releases may also be affected [1]. Use the lower bound with its qualifier, and do not quote the 2.0.10 floor as the start of the range."
  - "The GitHub advisory for CVE-2026-111182 was read through the Vulnerability-Lookup mirror, not on github.com [4], and the supervisor release notes were read through newreleases.io rather than the repository's own releases page [8]."
lastmod: 2026-12-10
---

## What happened

Trail of Bits and OpenAI published five CVEs in orjson, a Python JSON library, on 2026-12-10. [1] There is no patched upstream release: Trail of Bits says it reached out to the maintainer twice from 2026-08-06, that OpenAI and CERT also tried, and that two orjson releases shipped in the meantime without fixing the reported issues. [1] The library matters at scale, with about 3,000 packages depending on it directly and 17,000 indirectly at roughly eight million downloads a day. [1] Trail of Bits published a temporary fork, meteorjson, which keeps the orjson 3.13 API and carries fixes only, and committed to fixing confirmed vulnerabilities in it until 2027-05-31. [1] Home Assistant shipped 2026.12.2 on the same day, replacing orjson with meteorjson [3] [6] [7] [8], and Nabu Casa disabled Home Assistant Link remote access for every instance on 2026.12.1 or older until it is updated. [2]

## Timeline

- **2024-07:** orjson 3.10.6 released, the conservative lower bound Trail of Bits gives for affected releases. [1]
- **2026-08-06:** Trail of Bits begins outreach to the maintainer. [1]
- **2026-08-14:** orjson 3.12.0 released, refactoring the code without fixing the reported issue. [1]
- **2026-10-15:** OpenAI, as CNA, assigns CVE-2026-111182, CVE-2026-111186 and CVE-2026-111189. [1]
- **2026-11-02:** CERT.org acknowledges the issues and assigns CVE-2026-120505 and CVE-2026-120506. [1]
- **2026-12-07:** Home Assistant 2026.12.1 released. [9]
- **2026-12-10:** Public disclosure of the orjson flaws, with 3.13.0 affected and unfixed. [1] Home Assistant 2026.12.2 released with the meteorjson swap [3] [6] [7] [8], and Nabu Casa disables Link remote access for instances on 2026.12.1 and older [2].

## Confirmed

- Five CVE identifiers cover the findings: CVE-2026-111182, CVE-2026-111186 and CVE-2026-111189 assigned by OpenAI as CNA on 2026-10-15, and CVE-2026-120505 and CVE-2026-120506 assigned by CERT.org on 2026-11-02. The CVE records reached the CVE List on 2026-12-10. [1] [2] [3]
- Affected versions per Trail of Bits: 3.13.0, the entire 3.12.x and 3.11.x series, and releases back at least to 3.10.6 of July 2024, with older releases possibly affected, so downgrading is not a workaround. [1]
- CVE-2026-111182 is titled "JSON Key Substitution Through Hash Collisions", affects orjson 2.0.10 through 3.13.0 per its record, and is unfixed upstream as of 3.13.0. [2] [3]
- The CVE description: `orjson.loads()` caches JSON object keys by their 64-bit hashes and reuses a cached key on a hash match without comparing the key strings, so an attacker who supplies a colliding key can poison the cache and have a value assigned to the wrong field, either within one document or in a later request handled by the same process. [2] [3]
- The GitHub advisory for CVE-2026-111182 states: "We are not aware of evidence of exploitation in the wild." [4]
- There is no patched upstream release of orjson, and Home Assistant's fix is a dependency swap rather than a version bump. [1] [7]
- Home Assistant 2026.12.2 replaces orjson with meteorjson across Home Assistant Core and the Supervisor. [3] [7] [8]
- Scale, per Trail of Bits: about 3,000 direct dependents, 17,000 indirect, roughly eight million downloads per day. [1]

## Vendor-attested

- Trail of Bits and OpenAI independently found the flaws, and both teams demonstrated code execution. Trail of Bits states the flaws allow arbitrary code execution when serializing untrusted data and let an attacker alter what an application reads when parsing untrusted JSON, and that the findings are exploitable under real-world conditions. [1]
- Trail of Bits states its teams found the flaws using GPT-5.6, GPT-6 and GPT-6 Cyber. [1]
- Trail of Bits states that about 3,000 packages depend on orjson directly and 17,000 indirectly, at roughly eight million downloads a day, and that it considers the risk severe. [1]
- Home Assistant's change temporarily redirects its own and third-party `orjson` imports to `meteorjson`, retaining `orjson` for dependency compatibility. [6]
- Nabu Casa states that remote access is being disabled for all users on Home Assistant 2026.12.1 and older because of a vulnerability, that it can be temporarily re-enabled from the Nabu Casa account page while an instance is updated, and that updating to 2026.12.2 restores it. [2]

## Assessed

- None yet. Beyond the two teams that found the flaws, no independent party has reproduced the findings, and neither Home Assistant nor Nabu Casa has published its own technical assessment. [1] [2]

## Alleged

- Trail of Bits alleges that the orjson maintainer did not acknowledge or fix the reported issues despite repeated outreach: two attempts of its own from 2026-08-06, attempts by OpenAI and CERT, and a single reply to Seth Larson of the Python Software Foundation, with two orjson releases shipped without fixes in the meantime. [1] No statement from the maintainer was read, so this is one side's account.

## Hype check

The severe framing is supported by the numbers rather than by adjectives: 3,000 direct dependents, 17,000 indirect, eight million downloads a day, two teams independently demonstrating code execution, and a JSON key cache that can hand a value to the wrong field, including one demonstration where a JWT signature still verified over the byte contents while `orjson.loads()` produced `{'admin': True}` and the standard library produced the expected claims. [1]

Two framings to refuse. First, "Home Assistant was hacked": it was not. A dependency was swapped on the day of public disclosure, and the advisory states no evidence of exploitation in the wild. [4] [6] [7] Second, "orjson is abandoned": what the sources support is that no fix and no patched release existed as of the disclosure after repeated outreach, and the maintainer's side is not in them. Say the first thing, not the second. [1]

The mechanism is worth reading slowly, and the cost is not in the record: the cache is keyed on a 64-bit hash and the decoder trusts a hash match without comparing the strings. [2] [3] Nothing read here states what finding a collision costs, so do not put a figure on that on air.

Where the primaries stop matters for the segment's framing. The Nabu Casa post names no CVE and describes no vulnerability, because it is a user-facing action notice. [2] The technical detail lives in the Trail of Bits post and the CVE records. [1] [3] There is also no Home Assistant advisory page entry yet, which is the first open question. [10]

The good-vendor claim is real and bounded. Home Assistant shipped a hotfix on the disclosure date, replaced a dependency instead of waiting for an unresponsive upstream, and Nabu Casa took a working feature offline to protect users while giving them a temporary way back. [2] [3] [7] What is not yet published is Home Assistant's own advisory, so the "good example" is good on action and still thin on its own disclosure. [10]

## Controls

Sub-control numbers checked against the CIS Controls v8.1 safeguard titles.

- **CIS 2.1, Establish and Maintain a Software Inventory:** you cannot answer "are we exposed" from an application inventory, because the affected thing is a library pulled in by something else. This story has 3,000 direct and 17,000 indirect dependents. [1]
- **CIS 2.6, Allowlist Authorized Libraries:** a JSON parser is a library, and this is the safeguard that says which ones are allowed and why.
- **CIS 7.1, Establish and Maintain a Vulnerability Management Process:** the process has to have an answer for "no fix exists", which is the case here. Trail of Bits's answer for everyone else was a temporary fork. [1]
- **CIS 7.7, Remediate Detected Vulnerabilities:** the remediation was a dependency swap rather than a patch, which is what remediation looks like when upstream is unresponsive. [1] [6]
- **CIS 16.4, Establish and Manage an Inventory of Third-Party Software Components:** the component inventory is the control that answers this in minutes instead of days, and it is what a dependency scanner actually reads.
- **CIS 16.5, Use Up-to-Date and Trusted Third-Party Software Components:** the story is what happens when the component cannot be updated and a trusted fork becomes the fix. [1]
- **CIS 8.11, Conduct Audit Log Reviews:** the cache persists across deserializations in the same worker, so a later request can parse into fields it never sent. [1] [3] Application logs and the fields actually used downstream are where that shows up.
- **Not a customer control:** CIS 16.1, 16.2 and 16.6 are the maintainer's own development, vulnerability intake and severity-rating safeguards, and no customer can apply them. The honest finding is that without a maintainer response the ecosystem's only lever was a fork. [1]
- **NIS2:** Article 21(2)(d), supply chain security, for any organisation shipping this dependency. Not re-checked against the text.

## On the show

- **EP12:** `TODO: transcript not yet pulled`

## Corrections

- None yet.

## Sources

1. [Trail of Bits: Unpatched critical vulnerabilities in orjson](https://blog.trailofbits.com/2026/12/10/unpatched-critical-vulnerabilities-in-orjson/). Published 2026-12-10, read 2026-12-10. Tier: independent testing.
2. [CVE.org: CVE-2026-111182, JSON Key Substitution Through Hash Collisions](https://www.cve.org/CVERecord?id=CVE-2026-111182). Published 2026-12-10, read 2026-12-10. Tier: CVE record.
3. [Vulnerability-Lookup: CVE-2026-111182](https://cve.circl.lu/vuln/cve-2026-111182). Published 2026-12-10, read 2026-12-10. Read through the Vulnerability-Lookup aggregator rather than the CVE List feed. Tier: CVE record.
4. [Vulnerability-Lookup: GHSA-8w9h-qcf8-jg86](https://cve.circl.lu/vuln/GHSA-8w9h-qcf8-jg86). Published 2026-12-10, read 2026-12-10. Read through the Vulnerability-Lookup mirror of the GitHub advisory. Tier: vendor advisory (GitHub).
5. [Nabu Casa: Update Home Assistant to keep remote access](https://www.nabucasa.com/news/2026-12-10-remote-access-security-update/). Published 2026-12-10, read 2026-12-10. Tier: vendor advisory.
6. [Home Assistant Core: Use meteorjson as a drop-in replacement for orjson, #197772](https://github.com/home-assistant/core/pull/197772). Opened 2026-12-10, read 2026-12-10. Tier: vendor advisory.
7. [Home Assistant Core: release 2026.12.2](https://github.com/home-assistant/core/releases/tag/2026.12.2). Published 2026-12-10, read 2026-12-10. Tier: vendor advisory.
8. [Home Assistant Supervisor: release 2026.12.2, replacing orjson with meteorjson](https://newreleases.io/project/github/home-assistant/supervisor/release/2026.12.2). Published 2026-12-10, read 2026-12-10 through a search-result snippet only: the page renders with JavaScript and was recorded unread by the snapshot run on 2026-12-10. Tier: vendor advisory.
9. [Home Assistant: full changelog for 2026.12](https://www.home-assistant.io/changelogs/core-2026.12). Lists 2026.12.1 on 2026-12-07 and 2026.12.2 on 2026-12-10. Read 2026-12-10. Tier: vendor advisory.
10. [Home Assistant: Security, past advisories](https://www.home-assistant.io/security/). Read 2026-12-10. Most recent entry is 2026-10-29, CVE-2026-91131. Tier: vendor advisory.
11. [r/homeassistant: Update Home Assistant to 2026.12.2 NOW](https://www.reddit.com/r/homeassistant/comments/1yhxvc4/update_home_assistant_to_2026122_now/). Read 2026-12-10 through a search-result snippet only: the page renders with JavaScript and was recorded unread by the snapshot run on 2026-12-10. Tier: opinion (discussion). Community thread, used only to show how the notice was relayed, never as a source for a claim.
