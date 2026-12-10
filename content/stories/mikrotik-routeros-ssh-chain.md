---
title: "MikroTrick: an unauthenticated RouterOS SSH takeover chain"
slug: mikrotik-routeros-ssh-chain
draft: false
status: stable
summary: "Two chained RouterOS SSH flaws gave unauthenticated attackers full control of MikroTik devices with SSH reachable from public networks, exploited from at least 2026-09-02 and fixed on 2026-09-03. CERT Polska, which found them, names the chain as CVE-2026-67279 plus CVE-2026-86060; early reports, and EP1, used CVE-2026-67276 instead."
episodes: [1]
assigned: null
cves: ["CVE-2026-67279", "CVE-2026-86060", "CVE-2026-67276", "CVE-2026-67278"]
controls: ["1", "4", "7", "8", "12"]
vendors: ["MikroTik"]
products: ["RouterOS"]
actors: []
disclosure: []
law: ""
open_questions: []
verify:
  - "Which CVEs form the chain: the EP1 notes, and the show, paired CVE-2026-67276 with CVE-2026-86060, as BleepingComputer did [10]. CERT Polska's 2026-09-22 analysis says CVE-2026-67276 is a separate flaw and that some publications associated it with the chain incorrectly [3]. MikroTik's updated advisory calls CVE-2026-67279 the issue seen exploited in the wild [4], and Bishop Fox's analysis starts from CVE-2026-67279 [1]. Use CERT's pairing."
  - "Interim guidance: the EP1 notes credit MikroTik with 'restrict or disable SSH, WWW/WWW-SSL and bandwidth-test'. That list is CERT Polska's [2]. MikroTik's updated advisory names SSH and WebFig only [4], and its first version gave no mitigation beyond upgrading [5]."
  - "6.49.21: CERT Polska and MikroTik list it among the fixed builds [2] [4], but the CVE-2026-67276 record says that flaw affects only the 7.x branch [6]. It fixes the chain on 6.x; it is not a 6.x fix for CVE-2026-67276."
  - "122,500 is BleepingComputer's figure, attributed to The ShadowServer Foundation, for MikroTik devices with an exposed SSH interface as of 2026-09-05 [10]. Shadowserver's own post was not read. It counts exposure, and the show rounded it to 122,000."
  - "Said on air: a proof of concept was on GitHub almost immediately. Not established. bahirul/cve-2026-86060 offers screenshots and says no working payload is published [11]; digiprosec/MicroTrick is a self-contained exploit [12]. Neither repo's first-commit date was verified."
  - "Said on air: no SwOS CVE is known from this chain. No source read mentions SwOS either way."
lastmod: 2026-12-10
---

## What happened

Two RouterOS SSH flaws chain into unauthenticated control of a MikroTik device whose SSH service
is reachable, and CERT Polska confirmed attackers were using the combination against devices with
SSH open to public networks from at least 2026-09-02. [2] MikroTik shipped fixes on 2026-09-03 in
7.25beta3, 7.24.2, 7.23.4 and 6.49.21, and held back details to give users time to update. [4] [5]
A CERT Polska researcher found the flaws with OpenAI's GPT-5.5-cyber and GPT-5.6-sol models. [2]
CERT's later analysis names the chain as CVE-2026-67279 plus CVE-2026-86060 and says
CVE-2026-67276, which early reports and EP1 used, is a separate flaw. [3] [10] Both chain CVEs are
in CISA's KEV catalog. [9] [13]

## Timeline

- **2026-09-02:** Exploitation observed from this date at the latest, per CERT Polska. [2]
- **2026-09-03:** MikroTik publishes its advisory and the fixed builds, without technical detail. [4] [5]
- **2026-09-05:** CERT Polska publishes its advisory, and the CVE records are published. [2] [6] [7] [8]
- **2026-09-07:** BleepingComputer reports 122,500 MikroTik devices with exposed SSH as of 2026-09-05, citing Shadowserver. [10]
- **2026-09-10:** CISA adds CVE-2026-86060 to KEV, due 2026-09-13. [9]
- **2026-09-17:** Bishop Fox publishes its analysis of the chain. [1]
- **2026-09-22:** CERT Polska publishes its technical analysis and names the chain as CVE-2026-67279 plus CVE-2026-86060. [3]
- **2026-09-25:** CISA adds CVE-2026-67279 to KEV, due 2026-09-28. [13]
- **2026-10-06:** MikroTik updates its advisory: the CVE-2026-67278 fix in 7.24.2 and 7.23.4 was incomplete. [4]

## Confirmed

- CVE-2026-67279: RouterOS SSH enters the connection protocol after a client-requested rekey even though user authentication was never attempted, so an unauthenticated client can open a session channel and send an exec request. [7]
- CVE-2026-86060: a crafted username lets an attacker elevate privileges, and exploitation needs only an unauthenticated SSH session that reaches the RouterOS login helper. [2] [8]
- CERT Polska confirmed attackers were exploiting the combination to take full control of devices whose SSH service is accessible from public networks. [2]
- CVE-2026-67276 is a separate flaw: RouterOS did not compare the entire RSA public key assigned to a user, so an attacker can impersonate that user and gets only that account's access. [2] [3]
- Indicators: log entries `login failure for user -2` and `user <name> added by ssh:-2@<ip>`, and a highly privileged user named `ops`. CERT Polska says the absence of these markers is not proof that a device is safe. [2]
- Fixed builds: 7.25beta3, 7.24.2, 7.23.4 and 6.49.21. [2] [4] The CVE-2026-67276 record says that flaw affects only the 7.x branch. [6]
- The flaws were found by Sławomir Rozbicki of CERT Polska using GPT-5.5-cyber and GPT-5.6-sol, and CERT confirmed that the released patches prevent the observed attacks. [2]
- CISA added CVE-2026-86060 to KEV on 2026-09-10 and CVE-2026-67279 on 2026-09-25. [9] [13]

## Vendor-attested

- MikroTik's first advisory said most configurations are not at risk and that it was not publishing detailed information, to give users time to update. [5]
- MikroTik's updated advisory lists six CVEs, calls CVE-2026-67279 the issue seen exploited in the wild, and tells users to make sure SSH and WebFig are not open to untrusted networks. [4]
- MikroTik says the CVE-2026-67278 fix in 7.24.2 and 7.23.4 was incomplete, and the complete fix is in 7.24.3 and 7.23.6. [4]

## Assessed

- CERT Polska believes MikroTrick was exploited before the patches were released, because the chain leaves the same failed `user -2` login entry seen in public logs. [3]
- CERT Polska says MikroTik shipped the patches sooner than CERT had expected. [3]

## Alleged

- None yet.

## Hype check

"Found by AI" holds up in the narrow form CERT Polska gives it: a named CERT researcher used
OpenAI models and then ran a coordinated disclosure with the vendor. [2] The early CVE pairing
did not hold up. Coverage, and EP1, built the story on CVE-2026-67276, and the finder later said
that CVE is a different and narrower bug. [3] [10] The exposure figure is the one to keep:
122,500 devices with SSH on the internet is the condition that turned a vendor bug into a
takeover. [10]

## Controls

- **CIS 12.1, Ensure Network Infrastructure is Up-to-Date:** the fixed builds, and 7.24.3 or 7.23.6 for the CVE-2026-67278 fix. [2] [4]
- **CIS 7.3, Perform Automated Operating System Patch Management:** RouterOS is the device's operating system, and the fix shipped before the details did. [4] [5]
- **CIS 4.8, Uninstall or Disable Unnecessary Services on Enterprise Assets and Software:** CERT Polska's interim advice is to disable or block exposed SSH, WWW/WWW-SSL and the bandwidth-test server. [2]
- **CIS 12.2 and 12.3, Establish and Maintain a Secure Network Architecture, and Securely Manage Network Infrastructure:** management never reachable from the internet or from user-facing interfaces.
- **CIS 12.7, Ensure Remote Devices Utilize a VPN and are Connecting to an Enterprise's AAA Infrastructure, and 12.8, Establish and Maintain Dedicated Computing Resources for All Administrative Work:** remote administration through a VPN or jump host, not a public port.
- **CIS 8.2, 8.5, 8.9 and 8.10, Collect Audit Logs, Collect Detailed Audit Logs, Centralize Audit Logs and Retain Audit Logs:** the indicators are log strings, so they exist only if logs leave the device and are kept. [2]
- **CIS 1.1, Establish and Maintain Detailed Enterprise Asset Inventory:** know which MikroTik devices you run and which expose management.
- **Not listed, though the EP1 notes map them:** CIS 6.5 (MFA for administrative access), 5.4 (dedicated administrator accounts) and 13.5 (access control for remote assets). The chain needs no credentials, so none of them stops it.
- **Not a customer control:** CIS 16.2 and 16.3 cover the vendor's vulnerability intake and root cause analysis.
- **NIS2 / ENISA:** not mapped yet.

## On the show

- **EP1** (live stream 2026-09-08 on Lawrence Systems, upload 2026-09-11 on Streaming Security; times are from the upload, and who said what is inferred from the conversation, because the captions do not name speakers):
  - The episode opened on this story. Matt walked the chain as CVE-2026-67276 for the authentication bypass and CVE-2026-86060 for the privilege escalation, and read out the fixed builds (about 2 to 3 min). CERT Polska later named a different first CVE; see verify.
  - Tom put the exposure at 122,000 devices and said SSH itself is not broken, MikroTik's implementation of it is (about 2 and 5 min).
  - Tom recommended overlay networks such as Tailscale and NetBird in front of management. Matt argued for another layer to authenticate to first, such as ZTNA or a reverse proxy (about 5 to 6 min).
  - Tom said the older MikroTik botnets came from 2016 and 2017-era models that exposed management by default, and that current devices ship with WAN management closed (about 7 min).
  - Tom said Poland's CERT found the bugs and had used AI. Matt asked the audience whether CERT found it by research or from exploitation in the wild (about 15 to 16 min). CERT's own account answers that it was found by research [2], though it also believes the chain was exploited before the patches [3].
  - Tom said a proof of concept was posted on GitHub almost immediately (about 26 min). See verify.
  - Asked about SwOS, Tom said he knew of no CVE outside RouterOS, and advised loading a SwOS patch if one ships (about 43 to 44 min).

## Corrections

- None yet.

## Sources

1. [Bishop Fox: MikroTrick: Inside the RouterOS Takeover Chain](https://bishopfox.com/blog/mikrotrick-inside-the-routeros-takeover-chain). Published 2026-09-17, read 2026-12-10. Tier: independent testing. Linked in the EP1 notes.
2. [CERT Polska: Critical vulnerabilities in MikroTik RouterOS are being actively exploited. Immediate update recommended](https://cert.pl/en/posts/2026/09/vulnerabilities-in-mikrotik-routeros-actively-exploited/). Published 2026-09-05, read 2026-12-10. Tier: vendor advisory (national CERT, the reporting party). Agent-added.
3. [CERT Polska: MikroTrick: technical analysis, disclosure process, and the use of LLM agents](https://cert.pl/en/posts/2026/09/mikrotrick-technical-analysis/). Published 2026-09-22, read 2026-12-10. Tier: vendor research (the reporting party). Agent-added.
4. [MikroTik: September 2026 vulnerability](https://mikrotik.com/supportsec/september-2026-vulnerability/). Published 2026-09-03, updated 2026-10-06, read 2026-12-10. Tier: vendor advisory. Agent-added.
5. [MikroTik: September 2026 vulnerability, as first published](http://web.archive.org/web/20260904153719/https://mikrotik.com/supportsec/september-2026-vulnerability). Published 2026-09-03, read from the Wayback snapshot of 20260904153719 on 2026-12-10. Tier: vendor advisory. Agent-added.
6. [CVE record: CVE-2026-67276](https://www.cve.org/CVERecord?id=CVE-2026-67276). Published 2026-09-05, read 2026-12-10. Tier: CVE record. Agent-added.
7. [CVE record: CVE-2026-67279](https://www.cve.org/CVERecord?id=CVE-2026-67279). Published 2026-09-05, read 2026-12-10. Tier: CVE record. Agent-added.
8. [CVE record: CVE-2026-86060](https://www.cve.org/CVERecord?id=CVE-2026-86060). Published 2026-09-05, read 2026-12-10. Tier: CVE record. Agent-added.
9. [CISA: Known Exploited Vulnerabilities Catalog, CVE-2026-86060](https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-86060). Added 2026-09-10, read 2026-12-10. Tier: vendor advisory (US government). Agent-added.
10. [BleepingComputer: Hackers exploit new MikroTik RouterOS flaws to hijack routers](https://www.bleepingcomputer.com/news/security/hackers-exploit-new-mikrotik-routeros-flaws-to-hijack-routers/). Published 2026-09-07, read 2026-12-10. Tier: opinion (reporting). Agent-added.
11. [GitHub: bahirul/cve-2026-86060](https://github.com/bahirul/cve-2026-86060). Publication date not established, read 2026-12-10. Tier: opinion (community work). Agent-added.
12. [GitHub: digiprosec/MicroTrick](https://github.com/digiprosec/MicroTrick). Publication date not established, read 2026-12-10. Tier: opinion (community work). Agent-added.
13. [CISA: Known Exploited Vulnerabilities Catalog, CVE-2026-67279](https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-67279). Added 2026-09-25, read 2026-12-10. Tier: vendor advisory (US government). Agent-added.
