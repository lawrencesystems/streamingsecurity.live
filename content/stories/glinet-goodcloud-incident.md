---
title: "GL.iNet GoodCloud: the vendor's own root shells"
slug: glinet-goodcloud-incident
draft: false
status: developing
summary: "Attackers abused GL.iNet's GoodCloud cloud service in November 2026 to run commands as root on customer routers and KVMs. GL.iNet later confirmed that root shells to an address researchers had flagged as suspicious were its own remediation, sent in plain text."
episodes: [11]
assigned: null
cves: []
controls: ["4", "6", "12", "13", "15", "17"]
vendors: ["GL.iNet"]
products: ["GoodCloud", "AstroWarp / SD-WAN", "GL.iNet routers", "GL.iNet KVMs"]
actors: []
disclosure: []
law: ""
open_questions:
  - q: "Will GL.iNet revise its security notice, which still links a report of one of its own shells as documenting unauthorized remote command access?"
    raised: 11
    check: "The notice's Updated line and its link to forum post 73070/34 [2]."
    closed: null
    answer: ""
    note: "Read 2026-12-10: the notice still says Updated November 26, 2026, and still carries the link. Re-read 2026-12-15: the notice still reads Issued November 20, 2026, Updated November 26, 2026 (UTC), so there has been no revision in nineteen days."
  - q: "How many devices were compromised, and how many did GL.iNet's own connections reach?"
    raised: 11
    check: "The timeline page [1] and the notice [2]."
    closed: null
    answer: ""
    note: "Neither page gives a count as of 2026-12-10. Re-read 2026-12-15: the notice still says it is continuing to determine the number of affected devices, so the count is unanswered by the vendor's own statement."
  - q: "How did GL.iNet open the shells, what did it run through them, and did device owners authorize it?"
    raised: 11
    check: "The timeline page [1]; BleepingComputer lists these as unanswered [4]."
    closed: null
    answer: ""
    note: ""
  - q: "How did the older urandom_seed backdoor get onto routers, and is it connected to the November attack?"
    raised: 11
    check: "The timeline page [1], the notice [2], and RemoteToHome's findings [3]."
    closed: null
    answer: ""
    note: "GL.iNet says it is still investigating the entry point [1]. Re-read 2026-12-15: GL.iNet's timeline records firmware on 2026-11-24 18:01 adding removal of urandom_seed, and a further 10 router models on 2026-12-01 for a suspected infection path, while the notice still says the entry point is under investigation."
  - q: "Were the computers attached to affected KVMs accessed?"
    raised: 11
    check: "The timeline page [1] and the notice [2]."
    closed: null
    answer: ""
    note: "BleepingComputer reports GL.iNet has not yet determined this [4]. Re-read 2026-12-15: the notice lists whether computers connected to affected KVMs were accessed as still being determined."
  - q: "Has CISA published anything on the incident?"
    raised: 11
    check: "cisa.gov advisories and alerts; GL.iNet says it is engaging with CISA [1]."
    closed: null
    answer: ""
    note: " Checked 2026-12-15: no CISA advisory or alert on GL.iNet was located, and no GL.iNet product appears in KEV catalog version 2026.12.11, which has 1,826 entries. GL.iNet's 2026-12-04 timeline says it notified U.S. law enforcement and is engaging with CISA, so the agency's own publication is the outstanding piece. Answerable on air as nothing published. Re-read later the same day in catalog version 2026.12.15, 1,828 entries: still no GL.iNet or GoodCloud entry."
verify:
  - "RemoteToHome's counts change between reads: 216 routers reached and 175 affected as of the repo's 2026-12-09 review. Re-read before quoting a number on air. Re-read 2026-12-15: still 216 and 175, so the field survey has not moved since 2026-11-27 [3]."
  - "That a GL.iNet staff account called 170.39.226.219 malicious on 2026-11-21. This comes from the intake research and was not re-read for this page."
  - "Whether the forensic firm is now retained. The 2026-12-04 timeline says GL.iNet is in the process of retaining one; the EP11 sheet says it is retained. Re-read 2026-12-15: the timeline page still reads 'in the process of retaining a forensic firm through our legal counsel', so the vendor's own word is still the earlier state [1]."
  - "The repo's own last-reviewed line now reads 2026-12-15 09:25 UTC. Quote that line rather than the date of the finding you are citing [3]."
lastmod: 2026-12-17
---

## What happened

In November 2026 an unauthorized party used a flaw in GoodCloud, GL.iNet's cloud management
service, to send commands to connected routers and KVMs, and malware was found on some of
them. [1] [2] On December 4 GL.iNet confirmed that the root reverse shells to 170.39.226.219
between November 20 19:13 UTC and November 21 12:57 UTC were its own investigation and
remediation. [1] Researchers had flagged that address as suspicious, and GL.iNet's own
security notice still links a report of one of those shells as documenting unauthorized
access. [2] [3] [4] RemoteToHome Consulting, an independent GL.iNet business partner, reports
that the shells ran in plain text through the same router flaw the attacker used, and that
GL.iNet's published check would not have found them. [3] GL.iNet has published no device
count and no CVE identifiers, and it is still investigating a separate, older backdoor. [1]
[2] [5]

## Timeline

All times UTC.

- **2026-11-19 01:32:** The earliest unauthorized activity GL.iNet later found in its GoodCloud logs. [1]
- **2026-11-20 03:08:** GL.iNet's monitoring detects abnormal GoodCloud connection activity across routers and KVMs. [1]
- **2026-11-20 03:55:** GL.iNet identifies the routes commands took to devices, including the KVM remote terminal service and a router component used by AstroWarp / SD-WAN. [1]
- **2026-11-20 05:44:** GL.iNet corrects a permission configuration error in GoodCloud's messaging service, blocking the cloud-side attack path. [1]
- **2026-11-20 17:00:** GL.iNet begins additional response measures for routers affected through the AstroWarp / SD-WAN component. [1]
- **2026-11-20 18:06:** Initial security notice. [1]
- **2026-11-20 19:13 to 2026-11-21 12:57:** The window in which GL.iNet says connections to 170.39.226.219, reverse shells included, were its own investigation and remediation. [1]
- **2026-11-20 21:40:24:** A root shell to 170.39.226.219 starts on a router RemoteToHome manages, the one its forum report describes. [3]
- **2026-11-21:** RemoteToHome reports the server to its hosting provider, which says the same day that it has suspended it. [3]
- **2026-11-21 17:44:** Community members report older malware named `urandom_seed` on some routers. [1]
- **2026-11-22 16:52:** Security firmware for seven KVM models. [1]
- **2026-11-23 00:43:** Security firmware for 18 router models. [1]
- **2026-11-24 14:05:** Security advisories published, with vdb-submit identifiers rather than CVEs. [1] [5]
- **2026-11-24 18:01:** Updated firmware for 18 router models, adding removal of `urandom_seed`. [1]
- **2026-11-26:** The security notice's last update as of 2026-12-10. [2]
- **2026-11-27:** A statement from GL.iNet's COO. [3] [7]
- **2026-12-01 14:20:** Security firmware for 10 router models, aimed at a suspected infection path for the older malware. [1]
- **2026-12-03:** RemoteToHome shows in its lab that a redirected shell hands root to whoever answers. [3]
- **2026-12-04:** GL.iNet's timeline update admits the shells were its own. [1]
- **2026-12-05:** BleepingComputer reports the admission. [4]
- **2026-12-08:** A GL.iNet staff post that said "This command was executed by us" loses that paragraph, as recorded by RemoteToHome from its saved copies. [3]
- **2026-12-09:** RemoteToHome reads the GL-MT3000 4.11.3 cloud client against 4.11.2: the router still runs commands that arrive through GoodCloud without checking the sender, and three more AstroWarp commands now pass their input through a checker. GL.iNet staff confirm that an owner's remote-terminal and relay addresses are GL.iNet's. Four of the older backdoor's eight server names still resolve through Cloudflare. [3]
- **2026-12-10:** RemoteToHome reads 4.11.4 and 4.11.5 on the GL-MT3000 and the GL-MT6000: the `virtual_ip_info` fix is in, and the trust in GoodCloud is unchanged. GL.iNet staff posts a DPI signature database dated 2026-02-26. [3]
- **2026-12-11:** RemoteToHome finds that the management interface's own password change still checks the old password while the cloud's password setting does not. GL.iNet's advisories page is updated: 4.11.4 resolved, a remote-terminal fix line, and an RM4PE row added and then removed. [3]
- **2026-12-13:** RemoteToHome corrects the first affected release to the earliest one it found the flaw in, GL-MT3000 4.7.0 of 2024-12-05. [3]
- **2026-12-15:** GL.iNet staff say GoodCloud's main switch keeps its value on an upgrade with Keep Settings, and that the two remote-terminal settings at 1 do not enable remote SSH or web access while that switch is off. RemoteToHome's read of the 4.11.4 image is consistent with that. [3]

## Confirmed

Facts that stand on a primary record or on two independent parties.

- Routers connected to GoodCloud were compromised in November 2026: GL.iNet says so, and RemoteToHome found attack traces on routers it manages. [1] [2] [3]
- The root shells went to 170.39.226.219, an address both GL.iNet and RemoteToHome name. [1] [3]
- A router-side flaw ran a value from a cloud message as a root command. GL.iNet lists it as vdb-submit-1112997, "AstroWarp API Root Command Injection via the virtual_ip_info", and RemoteToHome verified it by reading the client's code. [3] [5]
- As read on 2026-12-10, the security notice reads "Issued November 20, 2026 · Updated November 26, 2026 (UTC)". [2]
- The notice links forum post 73070/34 as a community report that "documents unauthorized remote command access on a GoodCloud-connected router". [2]
- No CVE identifiers are published. The notice says they are pending, and the Nov 24 advisories list four vdb-submit identifiers instead: 1112985, 1112986, 1112997 and 1113491. [2] [5]
- Re-read 2026-12-15: the notice still reads "Issued November 20, 2026 · Updated November 26, 2026 (UTC)", its update history still ends at November 26, and it still links the community report as documenting unauthorized remote command access. It also now says official CVE identifiers "remain subject to assignment/publication confirmation" and that report titles and internal tracking references are not CVE numbers. [2]
- As of 2026-12-15 the CISA KEV catalog, version 2026.12.15 with 1,828 entries, carries no GL.iNet or GoodCloud entry, and no CISA advisory on the incident was found. [6]

## Vendor-attested

What GL.iNet has acknowledged about its own incident, in its own documents, and nobody else
has confirmed.

- The cloud-side cause was a configuration error in message authorization in GoodCloud's MQTT device-messaging service, which runs on EMQX. GL.iNet says it fixed this at 05:44 UTC on November 20. [1] [2]
- The router flaw could run management input as root "even when AstroWarp was turned off". [2]
- The reverse-shell connections to 170.39.226.219 between November 20 19:13 UTC and November 21 12:57 UTC, on ports 5088, 30000 to 46005, 50000 and 50001, were its own investigation and remediation. Port 5088 was used for device repair, and the confirmation "applies only to the activity identified by these details". [1]
- "We apologize for the confusion and concern this may have caused. We should have communicated this information earlier." [1]
- On some KVM models cloud services are enabled by default, even before the device is linked to a cloud account. [1]
- It has notified US law enforcement, is engaging with CISA, has engaged outside legal counsel and an independent firm to review its firmware, cloud services and source code, and is in the process of retaining a forensic firm through counsel. [1]
- It is still investigating the older `urandom_seed` malware, including its entry point and whether it is connected to the November incident. [1] [2]
- The COO's November 27 message says an outside legal and forensic team is engaged, including on "the questions raised about our earlier activity", and that a report with full findings will follow, with no date given. As recorded by RemoteToHome. [3] [7]

## Assessed

RemoteToHome Consulting describes itself as an independent GL.iNet business partner
supporting common customers. Where it labels a finding "Verified by us", that is noted.

- Of 216 routers it has reached, 175 show the November 20 attack, the older backdoor, or both. A root remote shell was found on 25 (GL-AXT1800 and GL-MT6000), the older backdoor was running on 51, and an attacker command ran as root on 99 more. These are second-sweep totals, updated November 27. [3] BleepingComputer quotes the first-sweep figures, 152 of 183. [4]
- The report GL.iNet's notice links is RemoteToHome's own report of the root shell that started at 21:40:24 UTC on November 20, inside GL.iNet's window and on one of its ports. [3]
- GL.iNet's commands ran through the same router flaw, so the 05:44 UTC cloud fix did not close it on the router. In RemoteToHome's words, the fixed firmware "closes the hole on the cloud. It has not closed the hole on the router". [3]
- The flaw is present in every version it has read from GL-MT3000 4.7.0, released December 5 2024, to 4.11.0, and not in the 4.6 images. It runs whether or not AstroWarp is enabled, and the client ships as compiled code. Verified by us. [3]
- The shells were plain text, readable by any network on the path. Its December 3 lab test showed that a redirected connection hands root to whoever answers, and routers that were not restarted kept redialling for days. It says it has no evidence anyone intercepted one. [3] [4]
- On its lab routers the router's own WireGuard kill switch did not cover the shell in policy mode or in Global mode with `route_policy.global.service_policy_en` off. [3]
- GL.iNet's published indicator, a `crond -i /tmp/.log` process, was not running on any router it checked. Verified by us. It records that the check has since been removed from GL.iNet's page. [3]
- After a reboot the shell leaves one trace: an empty `/etc/mp_ip_mapping_info` dated November 20 or later, on a router that does not use AstroWarp. Verified by us. [3]
- Reinstalling firmware with Keep Settings disabled is the only clean path after an indicator. Implants persisted across upgrades with Keep Settings on, and a factory reset alone left hidden folders behind. [3]
- KVM firmware 1.10.3 removes an implant called "gl-helper" at boot and keeps no copy, so upgrading an infected KVM removes the evidence. Verified by us from the official images. [3]
- The older backdoor fetched eight second-stage programs for four CPU types. Three of the names, `dropbeard`, `nftd` and `mwan3rtmon`, were in no clean-up it had read when it found them. [3] It reports backdoor files dated as early as September 2025. [2] [3]
- Read 2026-12-15, and this is the sharpest finding on the page: the fixed firmware closed the one command the attack used, and left the trust model alone. In the GL-MT3000 4.11.3 cloud client, read on 2026-12-09 and holding for 4.11.4 and 4.11.5 on the GL-MT3000 and GL-MT6000 read on 2026-12-10, the router still carries out any command that reaches it through GoodCloud without checking who sent it: no signature, no account check, and none of the router's own remote-access switches consulted. That channel can set the router's root password, call any function of the local management interface at `/rpc` without logging in, start the remote-terminal program toward a host named in the message, or replace the firewall rule list with rules that accept traffic from the internet side. Verified by reading the compiled program's instructions, not by testing. [3]
- Added 2026-12-11: the management interface's own password change, `system.set_password`, does still check the old password, but the cloud's password setting runs `passwd` directly with no old password, so that one function does not protect the first item above. Read in the compiled code of the GL-MT3000 and GL-MT6000 4.11.4 and 4.11.5; not tested. [3]
- Added 2026-12-15: GL.iNet staff say GoodCloud's main switch, the `enable` setting in the cloud section of `gl-cloud`, keeps its value on an upgrade with Keep Settings, and that the two remote-terminal settings reading 1 does not enable remote SSH or web access while that switch is off. RemoteToHome's read of the 4.11.4 image fits: the start-up script returns unless the switch is 1, the image's own GoodCloud settings do not set it, and a first-boot script sets both remote-terminal settings to 1. It has not tested whether an upgrade can turn the main switch back on, which one owner reported for 4.11.0. Its advice stands: check the main switch after every upgrade. [3]
- The living document now says GL.iNet has published its own reports on the command injection and on the remote terminal, so the weaknesses page no longer describes findings nobody at the vendor has confirmed. [3]

## Alleged

- None yet. Nobody has been named for the November attack or the older backdoor, and nobody has claimed either.

## Hype check

The story holds up, and the admission is the least interesting part of it. Two framings to
resist. This is not "GL.iNet backdoored its routers": the vendor says the shells were
remediation [1], and RemoteToHome has no evidence a third party used them [3]. Nor is it
nothing: a vendor reached into customer devices as root, in plain text, to an address
researchers had flagged as suspicious, and told customers two weeks later. [1] [3] [4]
BleepingComputer's framing, that the admission raises questions about how GL.iNet reached
the devices and whether owners authorized it, matches the primaries. [4] Its router counts
are RemoteToHome's first-sweep figures, and the current ones are higher. [3] [4]

Added 2026-12-15: the shells are no longer the most interesting part of this story, the trust
model is. Two weeks of reading the firmware found that the fixed builds still run any command
that reaches a router through GoodCloud without checking who sent it, which means the same
channel is one cloud-side mistake away from the same outcome. [3] That is the honest shape of
the story for an audience of network people: the vendor fixed the specific hole and left the
architecture that made it dangerous. It is still not proof of bad faith, and RemoteToHome has
published no evidence that anyone but GL.iNet used the channel. [1] [3]

## Controls

No control stops a vendor from doing this. What a control can do is limit the blast radius
and detect it.

- **CIS 4.8, uninstall or disable unnecessary services:** switch off cloud management the router does not need. On some KVM models cloud services are on by default, even before the device is linked to an account. [1]
- **CIS 12.2 and 12.3, secure network architecture and securely managed network infrastructure:** decide whether a router needs a cloud management account at all. If it does, treat that channel as tier zero.
- **CIS 12.6, secure network management protocols:** the vendor's own root shells ran in plain text. [3]
- **CIS 13.6 and 13.3, network flow logs and network intrusion detection:** a router dialling out to a host you did not choose is an egress event. Flow logs or Zeek will see it where a vulnerability scanner will not.
- **CIS 6.2, an access revoking process:** revoke VPN profiles on the server, remove the router's SSH keys from every machine that trusts them, re-key WireGuard peers, and replace the admin password.
- **CIS 15.4 and 15.6, security requirements in service provider contracts, and monitoring service providers:** what the vendor must tell you, and when. Here customers learned two weeks later that the vendor had been on their routers. [1]
- **CIS 17.4, an incident response process:** evidence before reboot, since only the empty state file survives a restart. [3]
- **Not a customer control:** CIS 16 covers the vendor's own development. A router client that runs a cloud value as root unchecked is a CIS 16 failure at GL.iNet, and no customer safeguard reaches inside it.
- **NIS2 / ENISA:** not mapped yet.

## On the show

- **EP11** (live stream 2026-12-15 on Lawrence Systems, upload 2026-12-17 on Streaming Security; times are from the upload, and who said what is inferred from the conversation, because the transcript does not mark speakers):
  - One host introduced GL.iNet as a popular vendor of KVMs and inexpensive travel routers moving into the business with GoodCloud, said the incident had been covered before and its short answer was that it got popped, and pointed to the vendor's debriefs and the community digging (about 10 to 11 min).
  - The hosts put themselves in the victim's place: the cloud service gets popped, then a different set of IP addresses is seen probing your systems, and you would assume a second threat actor. One host said he would have bet on another threat actor every time (about 11 to 13 min).
  - One host said the vendor's engineers were "just kind of probing around in people's things", and that it should not have taken days to say who the extra traffic was (about 12 to 15 min).
  - One host recommended RemoteToHome's write-up on GitHub for the detail, credited it with the notes and the community work, and closed the episode by naming RemoteToHome again (about 12 to 13 min and about 32 to 33 min).
  - The hosts framed the decision as upstream of the patch: whether a device should use the vendor's cloud service at all. Both talked about logging what a cloud or KVM service does, including the new UniFi remote access tool one host had been setting up and its session export option (about 14 to 15 min).
  - One host named CIS 8.9, centralizing logs, and the hosts talked about Secure by Design, Secure by Demand and what one called "secure by death" for cloud services that disappear (about 15 to 17 min).
  - On a comment that "you don't need a vulnerability when you have your own backdoor", one host said that is true (about 17 min).
  - A chat question said GoodCloud-connected routers receive DPI data and updates even if the owner was not using GoodCloud; one host said he had not researched that (about 18 to 19 min). The hosts closed the segment on understanding what a vendor actually does rather than what it says (about 19 min).

## Corrections

- None yet.

## Sources

1. [GL.iNet: GoodCloud Security Incident: Timeline and Update](https://www.gl-inet.com/en-us/blogs/blog/goodcloud-security-incident-timeline-and-update-2026-12-04). Published 2026-12-04, read 2026-12-10. Tier: vendor advisory.
2. [GL.iNet: Security Notice: GoodCloud Remote Management Incident](https://www.gl-inet.com/en-us/blogs/blog/glinet-security-notice-2026-11-20). Published 2026-11-20, updated 2026-11-26, read 2026-12-10. Tier: vendor advisory.
3. [RemoteToHome Consulting: coordinated findings on the GL.iNet cloud incident](https://github.com/RemoteToHome-io/gl-security-incident-2026). Living document, read 2026-12-10 at its 2026-12-09 11:06 UTC review and re-read 2026-12-15 at its 2026-12-15 09:25 UTC review, including `docs/open-weaknesses.md`, `docs/field-survey.md` and `docs/gl-statements.md`. Tier: independent testing.
4. [BleepingComputer: GL.iNet admits using reverse shells on routers during breach response](https://www.bleepingcomputer.com/news/security/glinet-admits-using-reverse-shells-on-routers-during-breach-response/). Published 2026-12-05, read 2026-12-10. Tier: reporting.
5. [GL.iNet: Security Advisories (Vulnerabilities and CVEs) Nov 24 2026](https://www.gl-inet.com/en-us/blogs/security-updates/security-advisories-vulnerabilities-and-cves-nov-24-2026). Published 2026-11-24, read 2026-12-10. Tier: vendor advisory.
6. [GL.iNet Community: security notice topic](https://forum.gl-inet.com/t/2026-11-20-gl-inet-security-notice-goodcloud-kvm-routers/73056). Published 2026-11-20, read by the intake session (backlog row dated 2026-12-06), not re-read for this page. Tier: vendor advisory.
7. [GL.iNet Community: a message from GL.iNet's COO](https://forum.gl-inet.com/t/a-message-from-gl-inet-coo-about-the-secuirty-incident/73365). Published 2026-11-27, read by the intake session (backlog row dated 2026-12-06), not re-read for this page. Tier: vendor advisory.
8. [GL.iNet: CVE-issues repository](https://github.com/gl-inet/CVE-issues). Read by the intake session (backlog row dated 2026-12-06), not re-read for this page. Tier: vendor advisory.
9. [Community advisory CSA-2026-01](https://gl-i.net/security/csa-2026-01/). Listed on the EP11 run of show; fetched and snapshotted, read 2026-12-10, but the claims citing it were not re-checked against that copy. Tier: opinion (community work, not a vendor tool).
10. [Community triage script for CSA-2026-01](https://github.com/admonstrator/glinet-csa-2026-01). Listed on the EP11 run of show; fetched and snapshotted, read 2026-12-10, but the claims citing it were not re-checked against that copy. Tier: opinion (community work, not a vendor tool).
11. [CISA: Known Exploited Vulnerabilities catalog, JSON feed](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json). Catalog version 2026.12.15, 1,828 entries, released 2026-12-15 17:48 UTC, read 2026-12-15. Tier: vendor advisory (US government).
