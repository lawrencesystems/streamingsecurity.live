---
title: "NSA's post-quantum push: the clock moved, nothing deployed is broken"
slug: nsa-post-quantum-acceleration
draft: true
status: developing
summary: "NSA told National Security Systems to accelerate the move to post-quantum cryptography, citing undisclosed findings from AI companies about cryptography in use. The same agencies' joint statement says those advances are not an immediate and widespread threat, no deadline changed, and independent reviewers say deployed ML-KEM and ML-DSA are unaffected."
episodes: []
assigned: 11
cves: []
controls: ["2", "3", "4", "7", "15", "16"]
vendors: []
products: ["CNSA 2.0", "ML-KEM", "ML-DSA"]
actors: []
disclosure: []
law: ""
open_questions:
  - q: "What did the frontier SI companies disclose to the government about cryptography currently in use?"
    raised: 11
    check: "NSA's PQC resource hub and any follow-up statement [1] [2]."
    closed: null
    answer: ""
    note: "Unnamed in the release and the joint statement as of 2026-12-10 [1] [2]. The link to Anthropic's lattice papers is inferred from timing and is not confirmed [7]."
  - q: "Does any deadline change: CNSSP 15, CNSA 2.0, or the Executive Order 14412 dates?"
    raised: 11
    check: "CNSSP 15 and NSA's CNSA 2.0 pages; the advisory [1]."
    closed: null
    answer: ""
    note: "The release adds actions, not dates [1]. Cloudflare moved its own target to fully post-quantum from 2029 to 2027 [3]."
verify:
  - "Release date: the intake research and coverage give 2026-12-02. The release page shows no date in the text read on 2026-12-10, and its linked advisory and image files are filed under 2026-12-01 [1]."
  - "The advisory's number, PP-26-4956, its six-step sequence and the CNSA 2.0 dates come from the intake research and the sources it read [4] [8]. Read the advisory PDF, linked from [1], itself before quoting a number from it."
  - "The CIRG cost estimate (above 2^1000 quantum operations against the smallest parameter sets), the IBM Research and UK NCSC positions, the joint vendor statement and the ASD and BSI statements are all from secondary sources [4] [5]. Read the primaries before quoting them."
lastmod: 2026-12-10
---

## What happened

NSA advised National Security Systems owners, operators and vendors to immediately accelerate
the move to post-quantum cryptography, with an advisory titled "Immediate Actions to Push
Toward Post-Quantum". [1] Its stated new reason is that "frontier SI companies" disclosed
"recent discoveries that impact the security of some cryptographic systems currently in use",
and it names nothing further. [1] A joint statement from ONCD, NSA and CISA says the same
advances "do not present an immediate and widespread threat to that cryptography". [2] The
release adds actions, not deadlines. [1] Anthropic published four lattice papers on
2026-11-30, and Cloudflare and others say they do not affect deployed post-quantum schemes. [3]
[5] Whether those papers are what NSA meant has not been confirmed. [7]

## Timeline

- **2026-06:** Executive Order 14412, "Securing the Nation Against Advanced Cryptographic Attacks", signed to accelerate the post-quantum transition. [2]
- **2026-11-30:** Anthropic publishes four papers on lattice-based cryptography with Lean formalizations. [3]
- **2026-12-01:** Cloudflare: the research is purely theoretical and does not affect deployed cryptosystems. [3]
- **2026-12-02:** NSA release and advisory (date from the intake research; see verify). [1]
- **2026-12-03:** Cloudflare updates its post: citing its own risk analysis and the joint statement, it moves its target to be fully post-quantum from 2029 to 2027. [3]

## Confirmed

- NSA advises NSS owners, operators and vendors to "immediately accelerate the transition to post-quantum cryptography", and says delay "exposes sensitive information, increases costs, and disrupts critical mission systems". [1]
- The release's six actions: inventory cryptographic dependencies including public-key algorithms, digital signatures and firmware validation; prioritize quantum-resistant firmware signatures and hardware roots of trust; specify CNSA 2.0 in acquisitions; plan transitions for fielded equipment, including hardware replacement; ensure cryptographic agility; track and report quantum-vulnerable systems. [1]
- The release names no company and no finding beyond "recent discoveries that impact the security of some cryptographic systems currently in use". [1]
- The joint statement: "Our current assessment, in consultation with these technology companies, is that recent SI advances do not present an immediate and widespread threat to that cryptography." [2]
- The joint statement cites Executive Order 14412, signed in June 2026. [2]

## Vendor-attested

- Cloudflare says 73 percent of human traffic to its network was post-quantum encrypted as of 2026-12-01, and that it moved its own fully post-quantum target from 2029 to 2027 on 2026-12-03. [3]

## Assessed

- Cloudflare assesses Anthropic's results as "purely theoretical", with no impact on the security of deployed cryptosystems. [3]
- Anthropic says the results have no practical real-world consequences and that ML-KEM and ML-DSA remain among the strongest public-key algorithms available, as reported by mlq.ai. [5]
- The Cryptography Incident Review Group put the attack's cost against the smallest parameter sets above 2^1000 quantum operations, as reported by mlq.ai (unverified at the primary; see verify). [5]
- Secithub states that the Anthropic work "is not confirmed to be what the NSA was referring to". [7]

## Alleged

- None yet.

## Hype check

Both halves go on air. Nothing deployed is broken, and the sources making that case include the
same agencies that issued the advisory. [2] [3] The migration clock still moved: in policy
language, in at least one large provider's own plan, and in a 48-hour run of agency and vendor
statements. [1] [3] [4] Refuse "RSA is broken" and refuse "this is nothing".

The reframe practitioners can use: harvest now, decrypt later makes the data retention period
the exposure window, so a long retention obligation set against a 2030s migration is already a
risk decision. [1]

## Controls

Sub-control numbers checked against the CIS Controls v8.1 safeguard titles. No CIS safeguard is
a cryptographic inventory, which is the first thing NSA asks for. [1] These are the nearest.

- **CIS 2.1, Establish and Maintain a Software Inventory:** the cryptography lives in software and firmware, so this inventory is where a crypto inventory starts. [1]
- **CIS 3.10, Encrypt Sensitive Data in Transit, and 3.11, Encrypt Sensitive Data at Rest:** harvest now, decrypt later targets what is captured in transit today. [1]
- **CIS 4.1, Establish and Maintain a Secure Configuration Process:** protocol and algorithm choices belong in the configuration baseline, so they can be changed in one place.
- **CIS 7.4, Perform Automated Application Patch Management:** post-quantum support arrives as software and firmware updates. [1]
- **CIS 15.4, Ensure Service Provider Contracts Include Security Requirements:** NSA tells NSS buyers to write CNSA 2.0 into acquisitions; ask vendors for their post-quantum roadmap in writing. [1]
- **CIS 16.11, Leverage Vetted Modules or Services for Application Security Components:** for code you write, use vetted post-quantum implementations rather than your own.
- **Not mapped:** CIS 16.4, 16.5 and 16.6 cover third-party components and severity ratings in your own development process. They are not a deployer's crypto inventory.
- **Other frameworks:** NIS2 Article 21, DORA Articles 9 and 10, NIST SP 800-53 SC-12, SC-13 and IA-5, and PCI DSS Requirement 4 and 12.3.1, as mapped in the intake research. Not re-checked against the texts.

## On the show

- **EP11:** `TODO: transcript not yet pulled`

## Corrections

- None yet.

## Sources

1. [NSA: NSA Advises Immediate Transition to Post-Quantum Cryptography to Protect National Security Systems](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/). Date not shown on the page (see verify), read 2026-12-06 and 2026-12-10. Tier: vendor advisory (government).
2. [ONCD, NSA and CISA: Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/). Read 2026-12-10. Tier: vendor advisory (government).
3. [Cloudflare: Post-quantum cryptography is still safe](https://blog.cloudflare.com/pq-is-still-safe). JP Aumasson, Mari Galicer, Christopher Patton, Bas Westerbaan. Published 2026-12-01, updated 2026-12-03, read 2026-12-06 and 2026-12-10. Tier: independent testing (assessment by a party running post-quantum TLS at scale).
4. [i10x: Analysis of post-quantum migration, AI cryptanalysis, NSA, NCSC and BSI](https://i10x.ai/news/analysis-post-quantum-migration-ai-cryptanalysis-nsa-ncsc-bsi). Read 2026-12-06. Tier: opinion (aggregation).
5. [mlq.ai: Anthropic's quantum lattice attack is out, and it falls far short of ML-KEM](https://mlq.ai/news/anthropics-quantum-lattice-attack-is-out-and-it-falls-far-short-of-ml-kem/). Read 2026-12-06. Tier: opinion (reporting).
6. [Quantum Computing Report: NSA advises immediate acceleration of post-quantum cryptography transition](https://quantumcomputingreport.com/nsa-advises-immediate-acceleration-of-post-quantum-cryptography-transition-ahead-of-2027-cnsa-2-0-procurement-mandate/). Read 2026-12-06. Tier: opinion (reporting).
7. [Secithub: NSA post-quantum cryptography](https://secithub.com/nsa-post-quantum-cryptography/). Read 2026-12-06. Tier: opinion.
8. [Cipher: CNSA 2.0 requirements, timeline and compliance](https://www.cipher.law/research/cnsa-2-0-requirements-timeline-compliance). Read 2026-12-06. Tier: opinion (legal commentary).
