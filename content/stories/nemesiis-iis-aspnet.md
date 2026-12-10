---
title: "NemesIIS (CVE-2026-142748): mass exploitation of classic ASP.NET on IIS"
slug: nemesiis-iis-aspnet
draft: true
status: developing
summary: "A pre-authentication code injection flaw in classic ASP.NET on .NET Framework let an unauthenticated attacker run code on IIS servers with a single crafted request. Microsoft fixed it on 2026-12-08, exploitation began the next day, and stolen ASP.NET machine keys outlast the patch."
episodes: []
assigned: 11
cves: ["CVE-2026-142748", "CVE-2026-145705"]
controls: ["3", "4", "7", "8", "12", "13", "16", "17", "18"]
vendors: ["Microsoft"]
products: ["IIS", ".NET Framework", "classic ASP.NET", "RD Web Access", "Exchange (Outlook on the web)", "WSUS", "Citrix"]
actors: []
disclosure: ["huntress"]
law: ""
open_questions:
  - q: "Has Microsoft revised the MSRC record, which read exploited: No on 2026-12-10 while CISA added the CVE to KEV on 2026-12-09, and will it publish anything beyond the update guide?"
    raised: 11
    check: "The MSRC update guide record and the CISA KEV entry [1] [3]."
    closed: null
    answer: ""
    note: "Read 2026-12-10: MSRC shows publiclyDisclosed: No, exploited: No, latestSoftwareRelease: Exploitation More Likely, severity Critical, 9.8. Superseded the same day: a later read of the MSRC record on 2026-12-10 shows exploited: Yes, with latestRevisionDate still 2026-12-09, so the flag changed without a new revision date [1]."
  - q: "How many organizations were hit in total, against one vendor's telemetry?"
    raised: 11
    check: "Huntress's post revisions, and whether GreyNoise, watchTowr or CISA publish a count [3] [4] [5]."
    closed: null
    answer: ""
    note: "Huntress is the only party publishing counts so far, and it revises them: 532 servers on 2026-12-09 16:37 UTC, 1,579 on 2026-12-09 21:00 UTC, 2,261 hosts on 2026-12-10 02:30 UTC [4]."
  - q: "On how many servers was an ASP.NET machine key actually taken, as opposed to code execution being confirmed?"
    raised: 11
    check: "Huntress's post and its GitHub IOC repository; Recon InfoSec's write-up [4] [7]."
    closed: null
    answer: ""
    note: "Huntress says some incidents involve machineKey theft without giving a count, and Recon confirmed theft on at least one server it monitors [4] [7]."
  - q: "Did the public proof of concept and root-cause analysis drive the timing and the volume of the wave?"
    raised: 11
    check: "VulnCheck's root-cause post and the timing against the first exploitation [4] [5]."
    closed: null
    answer: ""
    note: "Huntress says the first request in one incident matched the public example payload apart from its marker value [4]."
  - q: "Is anyone rotating machine keys on hosts that were exposed but show no confirmed execution?"
    raised: 11
    check: "Vendor guidance and CISA's required action [1] [3] [7]."
    closed: null
    answer: ""
    note: "Unknown as of 2026-12-10."
verify:
  - "The Huntress counts change with every revision of its post. Re-read before quoting a number on air, and never merge the 2026-12-09 and 2026-12-10 figures into one."
  - "Huntress's live post was blocked by bot protection to the research host on 2026-12-10 and was read from a Wayback snapshot of that date. Cite it as archived if the wording matters."
  - "nemesiis.org carries a dated snapshot line of 2026-12-08 21:10 UTC and still says the CVE is not in KEV and that no exploitation is reported. It is stale on both points [6]."
  - "The claim that a stolen machine key allows code execution on a fully patched server is documented ASP.NET behaviour and is reported by two independent parties, but it depends on the key having been taken, which is not measured publicly."
lastmod: 2026-12-10
---

## What happened

NemesIIS (CVE-2026-142748) is a code injection flaw (CWE-94) in the ASP.NET dynamic
compilation pipeline on .NET Framework, reached through IIS, that lets an unauthenticated
attacker run code with one crafted HTTP request. [1] [2] Microsoft rated it Critical, 9.8,
impact remote code execution, and shipped the fix in its December 2026 .NET Framework
security updates on 2026-12-08. [1] [2] Exploitation began the next day. [4] [5] Several
independent parties reported it in the wild, and CISA added it to the Known Exploited
Vulnerabilities catalog on 2026-12-09 with a due date of 2026-12-12 and mandatory forensic
triage. [3] [5] [7] The follow-on activity is the part that outlasts a patch: attackers
searched for the ASP.NET machine key, and a party holding that key can forge ViewState and
return to a fully patched server. [4] [7] The only published counts so far come from one
vendor's telemetry. [4] [5]

## Timeline

All times UTC.

- **2026-12-02:** Adam Kues of Searchlight Cyber reports the flaw to Microsoft. [4]
- **2026-12-08:** Microsoft releases the December .NET Framework security updates, including the fix for CVE-2026-142748. [1] VulnCheck publishes a root-cause analysis with a basic proof of concept. [4]
- **2026-12-09:** CISA adds CVE-2026-142748 to KEV, due 2026-12-12, forensic triage required, ransomware use unknown. [3] Huntress reports exploitation against multiple IIS servers, 532 servers in about 465 organizations as of 16:37 UTC. [4] Recon InfoSec confirms successful exploitation against several internet-facing servers it monitors, including command execution and machine key theft. [7]
- **2026-12-09 21:00:** Huntress reports more than 1,579 servers in about 1,437 organizations across 950 partners, at a sustained rate of 20 to 40 hosts every 15 minutes. [4]
- **2026-12-09 17:16 to 19:15:** A parallel wave against Remote Desktop gateways and servers running IIS-based RD Web Access affects 29 hosts. [4]
- **2026-12-10 02:30:** Huntress reports 2,261 hosts. [4]

## Confirmed

Facts that stand on a primary record or on two independent parties.

- CVE-2026-142748 is a code injection flaw (CWE-94) in the ASP.NET dynamic compilation pipeline on .NET Framework, exploitable over the network without authentication, CVSS 3.1 base 9.8 scored by Microsoft. [1] [2]
- Microsoft published the fix on 2026-12-08 in the December 2026 .NET Framework updates, rated Critical, impact remote code execution. [1] [2]
- Microsoft's exploitation rating is "Exploitation More Likely". [1] As read on 2026-12-10 the same record shows `exploited: No` and `publiclyDisclosed: No`. [1]
- Superseded the same day: a later read of the MSRC record on 2026-12-10 shows `exploited: Yes`, while `latestRevisionDate` still reads 2026-12-09. Microsoft now agrees with CISA that it is exploited, and the record gives no date for the change. [1]
- CISA added it to KEV on 2026-12-09, due 2026-12-12, with forensic triage required and ransomware campaign use listed as unknown. [3]
- Exploitation in the wild is confirmed by more than one independent party: Huntress, Recon InfoSec, GreyNoise, watchTowr, Palo Alto Networks Unit 42 and Wiz are all named in reporting. [4] [5] [7] [8]
- The exploit needs no custom code on the target: it reaches a page that ships with Windows, so any IIS server running classic ASP.NET on .NET Framework is exposed until patched. [7]
- ASP.NET Core and .NET 5 or later are not affected. [4] [6]
- Code runs as the application pool account; in one public Exchange demonstration that was SYSTEM. [4] [9]

## Vendor-attested

What Microsoft has said about its own product, and what Huntress has said about its own
telemetry. Nobody else has confirmed either, and the disclosure line applies to the Huntress
items.

- Microsoft's guidance is to install the latest .NET Framework security update on servers hosting ASP.NET applications and restart them, or to update third-party ASP.NET applications to a version that includes the fix. [1] [4]
- Microsoft's record carries no count of affected customers, and the company declined to answer The Register's questions, including how many organizations were compromised. [1] [5]
- Huntress's counts, which it revises in place: 532 servers in about 465 organizations (under 352 partners) at 2026-12-09 16:37 UTC, 1,579 servers in about 1,437 organizations across 950 partners at 21:00 UTC, and 2,261 hosts at 2026-12-10 02:30 UTC. [4]
- Huntress says most compromised servers were probed and nothing more: attackers confirmed execution with commands such as `whoami`, `echo RCE:&set /a` and `whoami > C:\Windows\Temp\KB<digits>.tmp`, then moved on. [4]
- In the incidents it investigated, Huntress reports no lateral movement, no credential access and no data theft. [4]
- Huntress's detection note: each request that reaches the compiler makes the IIS worker start `vbc.exe` twice. [4]
- Huntress publishes its indicators in the post and in a GitHub repository, and its SOC is doing outreach to customers running unpatched IIS servers. [4]

## Assessed

Named parties and their stated findings.

- Huntress assesses that a Rust-based third-stage dropper, fetched from a Cloudflare R2 URL over WebSockets, delivers an XMRig miner and mines to a pool at `td-pool-01.f1push-eino.workers[.]dev`. [4]
- Huntress assessed an 8 KB .NET DLL, `m15.dll`, delivered as base64 chunks across many sessions, that injects itself into IIS request handling in memory so nothing persists on disk, and steals the ASP.NET machine key including keys Windows generates automatically. [4]
- Huntress and Recon InfoSec both report that holding the machine key means forging ViewState, which is a route back to code execution after patching. Recon confirmed machine key theft on at least one server and notes the NemesIIS patch does not close that route. [4] [7]
- Huntress observed three attacker goals: credentials that extend access beyond IIS (machine keys, connection strings, AWS keys, and probes of the AWS, Azure and GCP metadata endpoints), continued execution with fewer interruptions (a Defender exclusion for `C:\ProgramData\netsvc`, killing competing miners, scheduled tasks, ASPX web shells), and internal discovery and archiving of web root content. [4]
- Huntress observed tooling including GodPotato fetched with `certutil` for privilege escalation to SYSTEM, the Cygwin toolkit, Invoke-ConPtyShell, NukeRAT, and one PowerShell reverse shell on a domain controller that checked a SentinelOne rollback snapshot setting. [4]
- Reporting attributes the discovery to Adam Kues of Searchlight Cyber, working with OpenAI, who reported it to Microsoft on 2026-12-02. Reports also name Exchange (Outlook on the web), RD Web Access, WSUS and Citrix portals among exposed products, and say the exploit needs legacy path handling, which is on by default and for applications targeting a framework older than 4.6.2. [4] [5]
- Huntress's technical account of the chain: ASP.NET writes a page's file name into generated code as a comment, the name comes from the request path unescaped, a path longer than 259 characters skips the framework's suspicious-path check, and a compressed `.aspx` file under WinSxS has no language declaration so it is compiled as VB.NET. [4]

## Alleged

- Nothing is attributed. No actor, group or state has been named by any source read for this page, and nobody has claimed the activity. Treat it as unattributed mass exploitation. [4] [5] [7]

## Hype check

The headline holds: a critical pre-authentication RCE went from patch to mass exploitation in
about a day, and that is entirely consistent with the primaries. [1] [3] [4] [5] Four things
to keep precise. First, the only counts published are one vendor's telemetry, revised as it
goes, and "2,261 hosts" is not an industry total. [4] Second, Microsoft had not marked the
CVE as exploited while CISA had, which is worth saying out loud rather than smoothing over. (Superseded later on 2026-12-10: the MSRC record now reads exploited: Yes, with no new revision date. [1])
[1] [3] Third, the persistence claim is real but conditional: it depends on the machine key
having been taken, and no source publishes how often that happened. [4] [7] Fourth, the
community page at nemesiis.org is a snapshot dated 2026-12-08 that still says there is no
reported exploitation and that the CVE is not in KEV, so do not cite it for currency. [6]
Separately, CVE-2026-145705 ("iis2bleed") is a distinct HTTP.sys information disclosure that
can leak `web.config` including machine keys, and patching it is good advice, but it is not
part of this exploitation and should not be merged with it. [9]

## Controls

Sub-control numbers here were checked against the CIS Controls v8.1 safeguard titles. Control
names come from `data/cis_controls.yaml` in this repository.

- **CIS 7.4, Perform Automated Application Patch Management, and 7.3, Perform Automated Operating System Patch Management:** the fix is the December .NET Framework update plus a restart. Because .NET Framework ships with Windows on older builds, this is an operating system patch as much as an application patch, and it is the kind of asset most inventories miss. [1]
- **CIS 4.8, Uninstall or Disable Unnecessary Services on Enterprise Assets and Software:** the exploit needs legacy path handling, which is on by default and for applications targeting a framework older than 4.6.2, and it needs ASP.NET compiled output on disk. Remove what you do not need, and check what is still enabled on servers you inherited. [4]
- **CIS 3, Data Protection:** the loot is the ASP.NET machine key and the connection strings and API keys in `web.config`. Rotating the machine key is the remediation that closes the re-entry route, and it is also a data-handling question: what was in that file that should have been in a vault? [4] [7] [9]
- **CIS 8, Audit Log Management:** the compromise signal is an IIS worker spawning `vbc.exe` twice per request that reaches the compiler, plus the campaign's command markers. If nobody collects IIS and process-creation logs from these servers, the window is already closed. [4]
- **CIS 13, Network Monitoring and Defense, and 13.6, Collect Network Traffic Flow Logs:** the RD Web Access wave and the WebSocket-based miner traffic are network-visible failures of egress control. [4]
- **CIS 12, Network Infrastructure Management:** exposure is the control question. An IIS server running classic ASP.NET should not be reachable from the internet unless something requires it, and RD Web Access is the example that keeps proving the point. [4]
- **CIS 17.4, Establish and Maintain an Incident Response Process:** evidence before reboot, and a documented decision on key rotation, because the patch does not answer whether the key was taken. [4] [7]
- **CIS 16.11, Leverage Vetted Modules or Services for Application Security Components, and 16.1, Establish and Maintain a Secure Application Development Process:** worth naming as the honest limit. Control 16 is scoped to the security life cycle of software you develop, host or acquire, and the flaw was in the platform underneath every application on the box. A full-marks 16 score would not have stopped this, and saying so is more useful than a strained mapping. [4]
- **CIS 18, Penetration Testing:** the exposed-page question, unanswered. Nobody publishes how many internet-facing IIS servers still run classic ASP.NET, and that number is the risk. [4]
- **NIS2 / ENISA:** not mapped yet.

## On the show

- **EP11:** `TODO: transcript not yet pulled`. Live stream Tue 2026-12-15 on the Lawrence Systems channel.

## Corrections

- None yet.

## Sources

1. [Microsoft Security Update Guide: CVE-2026-142748](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748). Released 2026-12-08, revised 2026-12-09, read 2026-12-10. Tier: vendor advisory.
2. [NVD: CVE-2026-142748](https://nvd.nist.gov/vuln/detail/CVE-2026-142748). Published 2026-12-08, last modified 2026-12-10, read 2026-12-10. Tier: CVE record.
3. [CISA: Known Exploited Vulnerabilities catalog entry for CVE-2026-142748](https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-142748). Added 2026-12-09, due 2026-12-12, read 2026-12-10. Tier: vendor advisory (US government).
4. [Huntress: Exploitation of NemesIIS (CVE-2026-142748) Targets IIS Servers Running ASP.NET](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet). Published 2026-12-09, updated 2026-12-10, read 2026-12-10 from the Wayback snapshot of 2026-12-10 04:51:10 UTC because the live page blocked the research host. Tier: vendor research. Disclosure applies.
5. [The Register: Critical Microsoft NemesIIS bug under widespread attack just hours after disclosure](https://www.theregister.com/security/2026/12/09/critical-microsoft-nemesiis-bug-under-widespread-attack-just-hours-after-disclosure/5315704). Published 2026-12-09, read 2026-12-10. Tier: reporting.
6. [nemesiis.org: NemesIIS patch status and build checker](https://nemesiis.org). Maintained by OffSeq Cybersecurity, page carries a status line dated 2026-12-08 21:10 UTC, read 2026-12-10. Tier: opinion (community site, states it is not affiliated with Microsoft or Searchlight Cyber).
7. [Recon InfoSec: NemesIIS in the Wild, What We Saw Exploiting CVE-2026-142748](https://www.reconinfosec.com/articles/nemesiis-cve-2026-142748-exploited-in-the-wild/). Published 2026-12-09, read 2026-12-10. Tier: independent testing.
8. [Help Net Security: Attackers hit IIS servers via NemesIIS, steal keys that outlast the patch](https://www.helpnetsecurity.com/2026/12/10/nemesiis-cve-2026-142748-exploitation/). Published 2026-12-10, read 2026-12-10. Tier: reporting.
9. [Binary Defense: NemesIIS and iis2bleed, Remote Code Execution Risk on Microsoft IIS](https://binarydefense.com/resources/blog/nemesiis-cve-2026-142748-remote-code-execution-in-classic-asp-net-on-iis). Published 2026-12-09 or later, read 2026-12-10 via search result summary only, not fetched in full. Tier: vendor research, iis2bleed detail unverified.
10. [Searchlight Cyber: NemesIIS research](https://www.slcyber.io/research/nemesiis). Read 2026-12-10 via search result summary only, not fetched in full. Tier: vendor research (the reporting party).
11. [Prophet Security: NemesIIS, how to check IIS exposure and hunt exploitation](https://www.prophetsecurity.ai/blog/nemesiis). Read 2026-12-10 via search result summary only, not fetched in full. Tier: vendor research.
