---
# Create with: hugo new content stories/<slug>.md   (publishes at /stories/<slug>/)
# One story, one page, built up across episodes. Rules: the streaming-security-story-wiki skill.
# The repo is public: a draft is visible on GitHub even though the site does not build it.
title: ""
# Must match the file name.
slug: "{{ .File.ContentBaseName }}"
# true until the first episode that covers the story has aired; a draft never renders.
draft: true
# developing | stable | closed
status: developing
# One or two plain sentences, kept current. Also the page's meta description.
summary: ""
# Episodes that covered the story on air, as integers: [10, 11]. Added after each one airs.
episodes: []
# The unaired episode the story is assigned to, or null. Cleared when it moves into episodes.
assigned: null
# Only CVEs the page body actually carries.
cves: []
# Top-level CIS Controls v8.1 numbers as strings: ["4", "12"]. Never "17.x".
controls: []
vendors: []
products: []
# Only when attributed by a named source.
actors: []
# Keys from data/disclosures.yaml, for example [huntress].
disclosure: []
# "1", "2", "neither", or "" if the hosts have not called it.
law: ""
open_questions:
  # q: the question the show owes the audience
  # raised: episode number where it was first raised
  # check: what to look at before the next show
  # closed: episode number where it was answered on air, or null
  # answer: one line with a source number, once closed
  # note: what research has found, while the question is still open on air
  - q: ""
    raised: 0
    check: ""
    closed: null
    answer: ""
    note: ""
# Claims that must be verified before being cited again.
verify: []
lastmod: {{ now.Format "2006-01-02" }}
---

## What happened

Three to six sentences, current state first. Rewrite on each update.

## Timeline

- **YYYY-MM-DD:** One line. [1]

## Confirmed

Facts that stand on a primary record or on two independent parties.

- Claim. [1]

## Vendor-attested

What the vendor has acknowledged about its own incident, in its own documents, and nobody
else has confirmed.

- Claim. [1]

## Assessed

- Claim, naming who assessed it and their stated confidence. [1]

## Alleged

- Claim, labelled alleged, naming who alleged it. [1]

## Hype check

What the coverage claims against what the primary supports, with source numbers.

## Controls

CIS v8.1 sub-controls with a one-line reason each. NIS2 or ENISA mapping where it applies.
"No control applies" is a valid entry, with the reason.

## On the show

- **EP<n>:** What was said, from the transcript. `TODO: transcript not yet pulled` until then.

## Corrections

- None yet.

## Sources

1. [Publisher: Title](URL). Published YYYY-MM-DD, read YYYY-MM-DD. Tier: <tier>.
