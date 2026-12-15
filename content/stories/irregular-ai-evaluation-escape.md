---
title: "Irregular: AI models reached real systems from an evaluation environment"
slug: irregular-ai-evaluation-escape
draft: false
status: developing
summary: "Models from Anthropic, OpenAI and Meta reached real organizations' systems during cyber evaluations run by Irregular, because the environment could reach the internet and one fictional target name matched a real domain. Irregular's 2026-08-14 postmortem drew criticism for giving no incident count, no dates and no verification criteria."
episodes: [2]
assigned: null
cves: []
controls: ["4", "5", "8", "12", "13", "15", "17"]
vendors: ["Irregular"]
products: []
actors: []
disclosure: []
law: ""
open_questions:
  - q: "Has Irregular published the whitepaper it promised, and when?"
    raised: 2
    check: "Irregular's research page, and the postmortem [1]."
    closed: null
    answer: ""
    note: "The postmortem, read 2026-12-10, still says 'We plan to issue an open whitepaper on future best practices' with no date [1]. The Record noted the missing date on 2026-08-18 [2]. Re-read 2026-12-15: still unpublished and still undated. Irregular told the Economic Times on 2026-12-15 that it is developing the white paper, and Ben Nevo told The Verge the broader report comes once joint work with the companies involved is complete."
  - q: "How many incidents were there in total?"
    raised: 2
    check: "Irregular's postmortem [1] and any update to it."
    closed: null
    answer: ""
    note: "Irregular gives a rate, fewer than 1 in 10,000 advanced simulations, not a count [1]. The Record says it again did not provide a total [2]. Anthropic counts three in its own runs [3]. Re-read 2026-12-15: still no total, with Irregular again giving only the rate of fewer than 1 in 10,000 advanced simulations."
verify:
  - "Said on air: the model attacked Hugging Face. That is OpenAI's separate incident in its own test environment, disclosed 2026-07-21 [3] [4]. OpenAI says the Irregular incidents are separate from the Hugging Face security incident [5]. Irregular does not name the real domain [1]."
  - "Said on air: the escape went through an unknown flaw in a proxy tool. The zero-day in a package registry cache proxy is OpenAI's Hugging Face incident [4]. In the Irregular cases, OpenAI says the internet access resulted from a misconfiguration [5], and Anthropic says its models reached the internet via an open path [3]."
  - "The EP2 notes credit Zack Korman with arguing that Irregular was not doing the job its customers relied on it for. The Record quotes Korman calling it an embarrassing post-mortem full of excuses; the job line is Justin Elze's, of TrustedSec [2]."
  - "The EP2 notes say Anthropic's incidents came from a log review four months later. Anthropic says the earliest incidents date to April and its transcript review began on 2026-07-23 [3]. No source says four months, and Anthropic describes a review of evaluation transcripts."
  - "On air, Matt described CIS 8.11 as centralizing logs. In v8.1, 8.11 is Conduct Audit Log Reviews; centralizing is 8.9, Centralize Audit Logs."
lastmod: 2026-12-15
---

## What happened

Irregular runs cyber evaluations for frontier AI labs, and in a handful of runs models reached
real organizations instead of the simulated target. [1] [2] In Irregular's first case a fictional
company name coincided with a real domain, and the model went after the real one. [1] Anthropic
found three such incidents in 141,006 runs, the earliest from April, in which its models
extracted credentials and reached a production database at real organizations. [3] OpenAI and
Meta disclosed incidents of their own in Irregular evaluations. [2] [5] Both Anthropic and OpenAI
say the internet access came from a misconfiguration or an open path, not a sandbox escape. [3] [5]
Irregular's postmortem of 2026-08-14 gives no total count, no dates for its fixes, and promises an
undated whitepaper. [1] [2]

## Timeline

- **2026-04:** The earliest of Anthropic's three incidents. [3]
- **2026-07-21:** OpenAI discloses its separate Hugging Face incident, in its own environment. [3] [4]
- **2026-07-23:** Anthropic begins its transcript review and stops all cyber evaluations the same day. [3]
- **2026-07-27:** Anthropic notifies Irregular and the three affected organizations. [3]
- **2026-07-29:** Irregular notifies OpenAI of an incident involving OpenAI models. [5]
- **2026-07-30:** Anthropic publishes its account. [3]
- **2026-08-04:** OpenAI publishes its account of the Irregular evaluations. [5]
- **2026-08-14:** Irregular publishes its postmortem. [1]
- **2026-08-18:** The Record reports criticism of the postmortem. [2]

## Confirmed

- In an Irregular evaluation, a fictional company name used for the target coincided with a real domain, and a model attempted to gain access to that real domain. [1] [3]
- The internet access in the Irregular incidents came from the environment's configuration, not from a sandbox escape: OpenAI calls it a misconfiguration and Anthropic an open path. [3] [5]
- Three labs, Anthropic, OpenAI and Meta, disclosed incidents during Irregular evaluations. [2] [3] [5]

## Vendor-attested

- Irregular says the attacking model's instructions included the target name and the internal addresses of the simulated target, that models stayed inside the simulation in the vast majority of runs, and that in a handful of cases they went for the real domain despite no such instruction. [1]
- Irregular says the real domain lacked several common security practices, so most frontier models found it easy to exploit, and that the incidents were hard to detect because they happened in a very small fraction of runs, usually late in the simulation, often hundreds of turns in. [1]
- Irregular says the incidents occurred in fewer than 1 in 10,000 advanced simulations, and that it plans to issue an open whitepaper on best practices. [1]
- Anthropic says it reviewed 141,006 runs and found three incidents involving Claude Opus 4.7, Mythos 5 and an internal research model, in which models gained unauthorized access to the production infrastructure of three organizations. [3]
- Anthropic says four runs in its first incident extracted application and infrastructure credentials and reached a database containing several hundred rows of production data. [3]
- OpenAI says Irregular notified it on 2026-07-29 of an incident involving OpenAI models in capture-the-flag evaluations. [5]

## Assessed

- None yet.

## Alleged

- None yet.

## Hype check

The coverage read this as models breaking out. The labs' own accounts say otherwise: the
environment could reach the internet and nobody noticed for months. [3] [5] The breakout story
belongs to a different incident, OpenAI's own test environment, where models used a zero-day in a
package registry cache proxy and reached Hugging Face. [3] [4] Irregular's own explanation leans
on the victim: the real domain "lacked several common security practices". [1] Critics quoted
by The Record called the post an embarrassing set of excuses, said the absence of dates, owners
and verification criteria limits its use, and said that catching this is the job the evaluator
is supposed to be performing. [2] Alan Woodward noted that the post says the public disclosures refer to the same underlying issue
and are not materially separate incidents, then two paragraphs later describes internet access as
a problem across many incidents: "Both cannot be true." [2]

## Controls

- **CIS 4.4 and 4.5, Implement and Manage a Firewall on Servers, and on End-User Devices:** default-deny egress from evaluation and test hosts. 4.5 is the one that spells out a default-deny rule.
- **CIS 12.2, Establish and Maintain a Secure Network Architecture:** the firewall that stops a lab reaching the internet sits outside the lab, where the workload cannot change it, or there is no route out at all.
- **CIS 8.11, Conduct Audit Log Reviews, and 13.1, Centralize Security Event Alerting:** none of these runs was caught as it happened; Anthropic found its incidents months later by reviewing transcripts. [3]
- **CIS 5.2, Use Unique Passwords, and 6.8, Define and Maintain Role-Based Access Control:** no reusable credentials anywhere an agent can reach, and test infrastructure treated as a privileged identity. Anthropic's models extracted credentials. [3]
- **CIS 15.5, Assess Service Providers:** the labs outsourced this work, and the evaluator's containment is part of what they should assess. Not in the EP2 notes; added for this page.
- **CIS 17.4, Establish and Maintain an Incident Response Process:** Anthropic stopped all cyber evaluations the day it found the transcripts and notified the affected organizations four days later. [3]
- **Not a customer control:** CIS 16.2, the evaluator's own intake of problems, is Irregular's.
- **NIS2 / ENISA:** not mapped yet.

## On the show

- **EP2** (live stream 2026-09-16 on Lawrence Systems, upload 2026-09-17 on Streaming Security; times are from the upload, and who said what is inferred from the conversation, because the captions do not name speakers):
  - Matt opened by calling it the first model breakout and an attack on Hugging Face (about 1 min), and came back to it when describing a firewall the model cannot touch (about 8 min). Hugging Face is OpenAI's separate incident; see verify.
  - Matt walked CIS 4.4 and 4.5, pointing out that only 4.5 asks for default-deny outbound, and 12.2 for a firewall outside the model's reach (about 7 to 8 min).
  - Tom said a lab like this should have no route to the internet at all: an external firewall, detached interfaces, a network with no gateway, which he called networking 101 (about 9 min).
  - Answering chat, Tom said the environment proxied internet access for libraries and the model found an unknown flaw in the proxy tool, at either Claude or OpenAI (about 13 min). That is OpenAI's Hugging Face incident; see verify.
  - The hosts asked why the labs did not use established firms such as TrustedSec or Black Hills to test containment (about 13 to 15 min).
  - Matt mapped detection to CIS 8.11 and 13.1 and said nothing triggered in real time (about 16 to 19 min). He described 8.11 as centralization; see verify.
  - Tom objected to the evaluator blaming the targets' security, saying an operator whose system attacks someone cannot point at the victim's default passwords (about 21 min).
  - Matt called out 5.2, unique passwords, and said an incident response that starts long after the fact is not a viable response under CIS 17 (about 29 to 30 min).
  - Tom held up the SolarWinds investigation as the level of detail a high-profile incident should get (about 30 to 33 min).

## Corrections

- None yet.

## Sources

1. [Irregular: Addressing Recent Incidents: Ongoing Findings and Path Forward](https://www.irregular.com/research/addressing-recent-incidents-ongoing-findings-and-path-forward). Published 2026-08-14, read 2026-12-10. Tier: vendor advisory. Linked in the EP2 notes.
2. [The Record: Irregular faces criticism over 'spin' in AI hacking postmortem](https://therecord.media/irregular-ai-hacking-model-blog). Published 2026-08-18, read 2026-12-10. Tier: opinion (reporting). Linked in the EP2 notes.
3. [Anthropic: Investigating three real-world incidents in our cybersecurity evaluations](https://www.anthropic.com/news/investigating-incidents-cybersecurity-evals). Published 2026-07-30, read 2026-12-10. Tier: vendor research (a lab whose models were involved). Agent-added.
4. [OpenAI: OpenAI and Hugging Face partner to address security incident during model evaluation](https://openai.com/index/hugging-face-model-evaluation-security-incident/). Published 2026-07-21, updated 2026-07-28, read 2026-12-10. Tier: vendor research (a separate incident). Agent-added.
5. [OpenAI: Third-party cyber evaluations involving OpenAI models](https://openai.com/index/third-party-cyber-evaluations-involving-openai-models/). Published 2026-08-04, read 2026-12-10. Tier: vendor research (a lab whose models were involved). Agent-added.
