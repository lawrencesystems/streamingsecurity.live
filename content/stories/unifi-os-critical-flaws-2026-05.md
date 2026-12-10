---
title: "UniFi OS: critical flaws disclosed through the bug bounty, with fixes"
slug: unifi-os-critical-flaws-2026-05
draft: false
status: stable
summary: "Ubiquiti disclosed five UniFi OS flaws on 2026-05-21, three at CVSS 10.0, all reported through its HackerOne program and fixed at disclosure; CISA added the three to KEV on 2026-06-23. Bulletin 066 followed on 2026-07-02 with 25 more, each with a fix. EP1 used them as the contrast to SonicWall."
episodes: [1]
assigned: null
cves: ["CVE-2026-34908", "CVE-2026-34909", "CVE-2026-34910", "CVE-2026-33000", "CVE-2026-34911", "CVE-2026-50746"]
controls: ["4", "7", "12"]
vendors: ["Ubiquiti"]
products: ["UniFi OS", "UniFi Connect", "UniFi Network Application"]
actors: []
disclosure: []
law: ""
open_questions: []
verify:
  - "Payouts: the EP1 notes say roughly $100 to $25,000, which is the typical range on Ubiquiti's own rewards page, and Ubiquiti says it may choose higher rewards [10]. On air, Tom said top CVSS 10 bugs pay $30,000. HackerOne's table for the program lists Critical at $30,000 and a top bounty range of $2,000 to $30,000 [11]. Both are right; quote the ceiling with its source."
  - "Said on air: Ubiquiti shipped a July fix labelled only 'security fix' and published the details in August, which angered some users. The July-fix, August-detail event is Bulletin 067, published 2026-08-26, which named UniFi Network 10.5.67, shipped 2026-07-23 [12]. It is not Bulletin 066, whose fixes shipped with it. Whether the July notes said 'security fix', and the reaction, were not verified."
  - "Exposure: 'nearly 100,000 internet-exposed UniFi OS endpoints' is Censys data as cited by BleepingComputer [2]. Censys's own dated count was not read."
lastmod: 2026-12-10
---

## What happened

Ubiquiti published Security Advisory Bulletin 064 on 2026-05-21 with five UniFi OS flaws, three
of them CVSS 10.0, and fixed builds for every affected device. [1] [4] [5] [6] All five were
reported through Ubiquiti's HackerOne bug bounty program. [2] CISA added the three 10.0 flaws to
its KEV catalog on 2026-06-23. [4] [5] [6] [13] Bulletin 066 followed on 2026-07-02 with 25
flaws across UniFi Connect, Talk, Access, Protect, Network and UniFi OS, the worst
CVE-2026-50746 at 10.0, each listed with a fixed version. [3] [9] EP1 set this against SonicWall:
the vendor with more published CVEs was the one whose process worked.

## Timeline

- **2026-05-21:** Ubiquiti publishes Bulletin 064, five UniFi OS flaws; updated 2026-05-22. [1]
- **2026-05-22:** The five CVE records are published, and BleepingComputer reports the bulletin. [2] [4] [5] [6] [7] [8]
- **2026-06-23:** CISA adds CVE-2026-34908, CVE-2026-34909 and CVE-2026-34910 to KEV. [4] [5] [6] [13]
- **2026-07-02:** Ubiquiti publishes Bulletin 066, 25 flaws; updated 2026-07-26. [3] [9]
- **2026-07-23:** UniFi Network 10.5.67 ships, a month before the bulletin that names it. [12]
- **2026-08-26:** Ubiquiti publishes Bulletin 067, 22 flaws. [12]

## Confirmed

- CVE-2026-34908, an improper access control flaw in UniFi OS devices, CVSS 10.0. [1] [4]
- CVE-2026-34909, a path traversal flaw in UniFi OS devices, CVSS 10.0. [1] [5]
- CVE-2026-34910, CVSS 10.0. [6]
- CVE-2026-33000, a command injection needing high privileges, in UniFi OS Server, CVSS 9.1. [1] [7]
- CVE-2026-34911, CVSS 7.7. [8]
- All five were reported through Ubiquiti's HackerOne bug bounty program. [2]
- CISA added CVE-2026-34908, CVE-2026-34909 and CVE-2026-34910 to KEV on 2026-06-23. [4] [5] [6] [13]
- Bulletin 066 lists 25 flaws, each with a mitigation version. Seven score 9.0 or higher, and CVE-2026-50746, an improper access control flaw in the UniFi Connect application leading to command injection, scores 10.0. [3] [9]
- Ubiquiti takes reports through HackerOne or security@ui.com. [10]

## Vendor-attested

- Ubiquiti's rewards page says rewards typically range from US$100 to $25,000, and that it may choose higher rewards for unusually major submissions. [10]
- HackerOne's rewards table for Ubiquiti's program lists Critical at $30,000. [11]

## Assessed

- Censys was tracking nearly 100,000 internet-exposed UniFi OS endpoints, according to BleepingComputer. [2]

## Alleged

- None yet.

## Hype check

A CVE count measures disclosure as much as quality. Ubiquiti published 30 flaws in two bulletins
six weeks apart, each with a fixed version. [1] [3] That is evidence the
intake process works, not that the product is worse, and
the show's question stands: the vendor with 25 published CVEs and fixes, or the one with a few
and a lawsuit? The 10.0 scores still went to KEV inside five weeks [13], so "the process works"
only pays off for customers who patch.

## Controls

- **CIS 7.1 and 7.2, Establish and Maintain a Vulnerability Management Process, and a Remediation Process:** 25 CVEs in one bulletin is good news only if your process picks them up. [3]
- **CIS 12.1, Ensure Network Infrastructure is Up-to-Date:** UniFi OS on gateways, controllers and recorders. [1]
- **CIS 7.4, Perform Automated Application Patch Management:** the UniFi applications, Network, Protect, Access, Talk and Connect, each with its own version. [3]
- **CIS 4.8 and 12.2, Uninstall or Disable Unnecessary Services, and Establish and Maintain a Secure Network Architecture:** no management interface on the internet; Censys's count is how many had one. [2]
- **Not a customer control:** CIS 16.2, Establish and Maintain a Process to Accept and Address Software Vulnerabilities, is Ubiquiti's, and this is what it looks like when it works.
- **NIS2 / ENISA:** not mapped yet.

## On the show

- **EP1** (live stream 2026-09-08 on Lawrence Systems, upload 2026-09-11 on Streaming Security; times are from the upload, and who said what is inferred from the conversation, because the captions do not name speakers):
  - Tom said Ubiquiti's vulnerabilities were a nothing burger because Ubiquiti followed the process, and that a disclosure program matters more than whether it pays (about 9 min).
  - Tom said Ubiquiti's bounties were all paid out, and that top CVSS 10 bugs pay $30,000 (about 14 min). See verify.
  - Tom described a July Ubiquiti release labelled only as a security fix, with details in August, and defended the gap as a normal cooling-down period that gives people time to patch (about 24 to 26 min). See verify.

## Corrections

- None yet.

## Sources

1. [Ubiquiti: Security Advisory Bulletin 064](https://community.ui.com/releases/Security-Advisory-Bulletin-064-064/84811c09-4cf4-42ab-bd61-cc994445963b). Published 2026-05-21, updated 2026-05-22, read 2026-12-10 through a rendering extractor (the page needs JavaScript). Tier: vendor advisory. Linked in the EP1 notes.
2. [BleepingComputer: Ubiquiti patches three max severity UniFi OS vulnerabilities](https://www.bleepingcomputer.com/news/security/ubiquiti-patches-three-max-severity-unifi-os-vulnerabilities/). Published 2026-05-22, read 2026-12-10. Tier: opinion (reporting). Agent-added.
3. [Ubiquiti: Security Advisory Bulletin 066](https://community.ui.com/releases/Security-Advisory-Bulletin-066-066/984eceb3-49c8-4227-942d-671c289b3afc). Published 2026-07-02, updated 2026-07-26, read 2026-12-10 through a rendering extractor (the page needs JavaScript). Tier: vendor advisory. Agent-added.
4. [CVE record: CVE-2026-34908](https://www.cve.org/CVERecord?id=CVE-2026-34908). Published 2026-05-22, read 2026-12-10. Tier: CVE record. Agent-added.
5. [CVE record: CVE-2026-34909](https://www.cve.org/CVERecord?id=CVE-2026-34909). Published 2026-05-22, read 2026-12-10. Tier: CVE record. Agent-added.
6. [CVE record: CVE-2026-34910](https://www.cve.org/CVERecord?id=CVE-2026-34910). Published 2026-05-22, read 2026-12-10. Tier: CVE record. Agent-added.
7. [CVE record: CVE-2026-33000](https://www.cve.org/CVERecord?id=CVE-2026-33000). Published 2026-05-22, read 2026-12-10. Tier: CVE record. Agent-added.
8. [CVE record: CVE-2026-34911](https://www.cve.org/CVERecord?id=CVE-2026-34911). Published 2026-05-22, read 2026-12-10. Tier: CVE record. Agent-added.
9. [CVE record: CVE-2026-50746](https://www.cve.org/CVERecord?id=CVE-2026-50746). Published 2026-07-02, read 2026-12-10. Tier: CVE record. Agent-added.
10. [Ubiquiti: Security Rewards Program](https://www.ui.com/support/security-rewards/about/). Undated, read 2026-12-10. Tier: vendor advisory. Agent-added.
11. [HackerOne: Ubiquiti Inc. rewards](https://hackerone.com/ui/bounty_table_versions). Live table, read 2026-12-10 through a rendering extractor (the page needs JavaScript). Tier: vendor advisory (program terms). Agent-added.
12. [Censys: Ubiquiti Security Advisory Bulletin Discloses 21 Critical Vulnerabilities](https://censys.com/advisory/cve-2026-77550-cve-2026-77549-cve-2026-77550/). Published 2026-08-28, read 2026-12-10 through a rendering extractor. Tier: independent testing. Agent-added.
13. [CISA: Known Exploited Vulnerabilities Catalog, CVE-2026-34908](https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-34908). Added 2026-06-23, read 2026-12-10. Tier: vendor advisory (US government). Agent-added.
