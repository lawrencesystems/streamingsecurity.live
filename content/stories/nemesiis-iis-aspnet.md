---
title: "NemesIIS (CVE-2026-142748): mass exploitation of classic ASP.NET on IIS"
slug: nemesiis-iis-aspnet
draft: false
status: developing
summary: "A pre-authentication code injection flaw in classic ASP.NET on .NET Framework let an unauthenticated attacker run code on IIS servers with a single crafted request. Microsoft fixed it on 2026-12-08, exploitation began the next day, and by 2026-12-14 a self-spreading worm was automating the hunt. Stolen ASP.NET machine keys outlast the patch. By 2026-12-12 ransomware was being deployed through it, including on Windows Server 2012 R2 hosts that have no patch to apply, and CISA's KEV entry now flags known ransomware campaign use."
episodes: [11]
assigned: null
cves: ["CVE-2026-142748", "CVE-2026-145705", "CVE-2026-105519"]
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
    note: "Read 2026-12-10: MSRC shows publiclyDisclosed: No, exploited: No, latestSoftwareRelease: Exploitation More Likely, severity Critical, 9.8. Superseded the same day: a later read of the MSRC record on 2026-12-10 shows exploited: Yes, with latestRevisionDate still 2026-12-09, so the flag changed without a new revision date [1]. Re-read 2026-12-15 through the MSRC Security Update Guide API, because the web page renders only with JavaScript: exploited reads Yes, publiclyDisclosed reads No, latestRevisionDate is still 2026-12-09, latestSoftwareRelease is Exploitation More Likely, and nothing beyond the update guide was published. So the flag changed to Yes without a new revision date and Microsoft has said nothing further. Answerable on air."
  - q: "How many organizations were hit in total, against one vendor's telemetry?"
    raised: 11
    check: "Huntress's post revisions, and whether GreyNoise, watchTowr or CISA publish a count [3] [4] [5]."
    closed: null
    answer: ""
    note: "Huntress is the only party publishing counts so far, and it revises them: 532 servers on 2026-12-09 16:37 UTC, 1,579 on 2026-12-09 21:00 UTC, 2,261 hosts on 2026-12-10 02:30 UTC [4]. Updated 2026-12-15: Huntress's own figure has moved again, to at least 3,395 servers in about 3,066 organizations across 1,584 partners as of 2026-12-12 13:33 UTC, and still nobody else publishes a victim count. Previdian counts 289,100 exploitation attempts from 3,647 addresses in 76 countries, which is attacker-side rather than victim-side."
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
    note: "Unknown as of 2026-12-10. Checked 2026-12-15: CISA's KEV required action for CVE-2026-142748 says to apply mitigations in accordance with vendor instructions under BOD 26-04, and does not mention key rotation, so no guidance requires it and nobody has said how many have done it."
  - q: "Is NemesIIS a ransomware initial-access path, and which families?"
    raised: 11
    check: "Huntress's post updates, Unit 42, Sophos, and the KEV entry's ransomware field [3] [4] [17] [18] [19]."
    closed: null
    answer: ""
    note: "Partly answered by 2026-12-15: the KEV entry now reads known ransomware campaign use, Huntress reports ransomware after exploitation in a limited number of incidents, Unit 42 matched the Sorry family on an Exchange server, and Sophos documented two chains with counts. No actor is named by any of them [17] [18] [19]."
verify:
  - "The Huntress counts change with every revision of its post. Re-read before quoting a number on air, and never merge the 2026-12-09 and 2026-12-10 figures into one."
  - "Huntress's live post was blocked by bot protection to the research host on 2026-12-10 and was read from a Wayback snapshot of that date. Cite it as archived if the wording matters."
  - "nemesiis.org carries a dated snapshot line of 2026-12-08 21:10 UTC and still says the CVE is not in KEV and that no exploitation is reported. It is stale on both points [6]."
  - "The claim that a stolen machine key allows code execution on a fully patched server is documented ASP.NET behaviour and is reported by two independent parties, but it depends on the key having been taken, which is not measured publicly."
  - "The worm reporting was read from ESET's X thread and BleepingComputer, not from an ESET long-form publication, and the X thread was seen as a search-result snippet rather than fetched. If ESET publishes a fuller write-up, re-read it before quoting a mechanism detail."
  - "ESET has not named or described the next-stage payload, so nothing about what the worm ultimately installs is supported by any source read here."
  - "The counts from Previdian, Acronis, Unit 42, Sophos, ThreatDown, Arctic Wolf, SOCRadar and Infrawatch reached this page through one outlet relaying each vendor rather than from their own publications. Re-read each at source before quoting a figure on air."
  - "CVE-2026-105519, reported as an out-of-band IIS update on 2026-12-10 with a reboot warning, was seen only in secondary summaries, so its status, scope and Microsoft reference are unverified. Partly resolved 2026-12-15: the CISA KEV feed itself lists CVE-2026-105519, added 2026-12-10 with a due date of 2026-12-13 against Microsoft Windows and ransomware campaign use unknown, so the identifier and the dates now rest on a primary. Its scope and Microsoft's own reference still rest on secondary summaries [17]."
  - "The KEV ransomware field moved between reads. Catalog version 2026.12.09, read 2026-12-10, recorded unknown, and catalog version 2026.12.15, read 2026-12-15, records Known. Quote the catalog version with the flag, not the flag alone [17]."
  - "Huntress's partner count went down between updates: 1,656 as of 2026-12-10 per Belgium's CCB, 1,591 on 2026-12-11 and 1,584 on 2026-12-12. Do not read the series as growth [4] [21]."
  - "The Huntress post was read live on 2026-12-15 with no bot block, so the 2026-12-10 archived-read caveat applies only to the earlier version. The live post still reads as update #8 of 2026-12-12 [4]."
  - "Said on air (EP11, about 5 min): the Huntress count as 'three thousand one hundred and seventy something' servers. The post's 2026-12-12 update reads at least 3,395 servers, and the 2026-12-10 read recorded 2,261 hosts. The transcript may have misheard the number; re-check the audio before quoting either figure."
lastmod: 2026-12-17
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
vendor's telemetry. [4] [5] By 2026-12-14 the wave had a self-spreading worm attached to it,
named NemesIIS Autohunt by its authors, which discovers and exploits internet-facing IIS and
ASP.NET servers on its own and reports each infection back to a command-and-control server.
The next-stage payload it fetches is not named or described by anyone who has published on it.
[12] [13]

Updated 2026-12-15: exploitation slowed sharply and then turned into ransomware. Huntress's
count reached at least 3,395 servers in about 3,066 organizations by 2026-12-12, with new
compromises down about 98 percent from the peak on the evening of December 9, and it reports
ransomware deployed shortly after exploitation in a limited number of incidents, including on
Windows Server 2012 R2 hosts that no longer receive patches. [4] Unit 42 matched the Sorry
family on an Exchange server and Sophos documented two exploitation-to-ransomware chains.
[14] [15] CISA's KEV entry now carries known ransomware campaign use. [3] The earlier counts
and the earlier KEV reading stay below with their dates.

## Timeline

All times UTC.

- **2026-12-02:** Adam Kues of Searchlight Cyber reports the flaw to Microsoft. [4]
- **2026-12-08:** Microsoft releases the December .NET Framework security updates, including the fix for CVE-2026-142748. [1] VulnCheck publishes a root-cause analysis with a basic proof of concept. [4]
- **2026-12-09:** CISA adds CVE-2026-142748 to KEV, due 2026-12-12, forensic triage required, ransomware use unknown. [3] Huntress reports exploitation against multiple IIS servers, 532 servers in about 465 organizations as of 16:37 UTC. [4] Recon InfoSec confirms successful exploitation against several internet-facing servers it monitors, including command execution and machine key theft. [7]
- **2026-12-09 21:00:** Huntress reports more than 1,579 servers in about 1,437 organizations across 950 partners, at a sustained rate of 20 to 40 hosts every 15 minutes. [4]
- **2026-12-09 17:16 to 19:15:** A parallel wave against Remote Desktop gateways and servers running IIS-based RD Web Access affects 29 hosts. [4]
- **2026-12-10 02:30:** Huntress reports 2,261 hosts. [4]
- **2026-12-10:** CISA publishes an alert, "Critical Vulnerability Impacting ASP.NET and .NET Framework Requires Immediate Patching", revised 2026-12-14. [16] Microsoft ships an out-of-band IIS security update for CVE-2026-105519, an unauthenticated access restriction bypass that can facilitate remote code execution, and CISA adds it to KEV the same day with a due date of 2026-12-13. [16] [17]
- **2026-12-11:** Huntress update #7: 3,374 servers in about 3,051 organizations under 1,591 partners as of 22:31 UTC. New compromises peaked at about 145 servers per hour on the evening of December 9 and were down to about three per hour by the afternoon of December 11, a drop of roughly 98 percent. [4]
- **2026-12-12:** Unit 42 reports an attacker using the flaw to deploy ransomware to a vulnerable Exchange server, the `.sorry` extension and the ransom note matching the Sorry ransomware family, and says it found no weakness that allows decryption. [18]
- **2026-12-12 13:33:** Huntress's count reaches at least 3,395 servers in about 3,066 organizations across 1,584 partners, and it reports ransomware deployed shortly after exploitation in a limited number of incidents, on hosts running Windows Server 2012 R2. [4]
- **2026-12-12:** CISA's KEV remediation due date passes. [3]
- **2026-12-14 17:40:** ESET discloses a self-spreading worm that it says is named NemesIIS Autohunt by its authors, built to discover, exploit and report internet-facing IIS and ASP.NET servers. [12] [13]
- **2026-12-14:** AhnLab researcher Minseok Cha reports a second variant found in South Korea with a slightly different payload URL. [13]
- **2026-12-14:** Sophos documents two exploitation-to-ransomware chains, detailed below. [19]
- **2026-12-15:** Reporting notes that ESET has not named the next-stage payload, and that BleepingComputer has asked the company for it. [13]
- **2026-12-15:** CISA KEV catalog version 2026.12.15 (1,828 entries) carries CVE-2026-142748 with known ransomware campaign use, and CVE-2026-105519 separately. [17] MSRC still reads exploited: Yes, publiclyDisclosed: No, latestRevisionDate 2026-12-09. [1]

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
- Superseded on 2026-12-15: the KEV entry's `knownRansomwareCampaignUse` now reads Known, in catalog version 2026.12.15 read 2026-12-15. The earlier read recorded on this page, catalog 2026.12.09 on 2026-12-10, said unknown, so the field moved between those two catalogs. [3]
- CVE-2026-105519 is a separate entry in KEV, added 2026-12-10 with a due date of 2026-12-13, ransomware campaign use unknown, against Microsoft Windows. It is the out-of-band IIS update, not this flaw, and the two must not be merged. [13]
- Unit 42 observed ransomware deployed through this flaw to a vulnerable Exchange server on 2026-12-12, matching the Sorry family by file extension and ransom note. [14]

## Vendor-attested

What Microsoft has said about its own product, and what Huntress has said about its own
telemetry. Nobody else has confirmed either, and the disclosure line applies to the Huntress
items.

- Microsoft's guidance is to install the latest .NET Framework security update on servers hosting ASP.NET applications and restart them, or to update third-party ASP.NET applications to a version that includes the fix. [1] [4]
- Microsoft's record carries no count of affected customers, and the company declined to answer The Register's questions, including how many organizations were compromised. [1] [5]
- Huntress's counts, which it revises in place: 532 servers in about 465 organizations (under 352 partners) at 2026-12-09 16:37 UTC, 1,579 servers in about 1,437 organizations across 950 partners at 21:00 UTC, and 2,261 hosts at 2026-12-10 02:30 UTC. [4]
- The same count, revised again: at least 3,395 servers in about 3,066 organizations across 1,584 partners as of 2026-12-12 13:33 UTC. [4]
- Huntress says most compromised servers were probed and nothing more: attackers confirmed execution with commands such as `whoami`, `echo RCE:&set /a` and `whoami > C:\Windows\Temp\KB<digits>.tmp`, then moved on. [4]
- In the incidents it investigated, Huntress reports no lateral movement, no credential access and no data theft. [4]
- Huntress's detection note: each request that reaches the compiler makes the IIS worker start `vbc.exe` twice. [4]
- Huntress publishes its indicators in the post and in a GitHub repository, and its SOC is doing outreach to customers running unpatched IIS servers. [4]
- Huntress's later counts, same post, revised in place: 3,374 servers in about 3,051 organizations under 1,591 partners at 2026-12-11 22:31 UTC, and at least 3,395 servers in about 3,066 organizations under 1,584 partners at 2026-12-12 13:33 UTC. [4]
- Huntress on 2026-12-11: on nearly a third of impacted servers the attackers went beyond the initial exploit, with payloads, persistence or commands run by hand. It says patching does not remove what was already left behind, that it expects actors to return to now-patched servers that were never fully cleaned up, and that its SOC is already observing that. [4]
- Huntress on 2026-12-12: ransomware was deployed shortly after exploitation in a limited number of incidents, on hosts running Windows Server 2012 R2, whose final Extended Security Update shipped in October 2026 and which receive no new patches. In some cases customers released servers from quarantine after cleaning, and the hosts were compromised again; Huntress says the only solution for those systems is to upgrade. [4]
- Huntress's account of the ransomware chain: a scheduled task dressed as a Microsoft DeviceHealth component runs signed `MSBuild.exe` as SYSTEM from `C:\ProgramData\DeviceHealth_<id>\project.xml`, which compiles a C# fragment in memory and loads a 53,248-byte DLL, encrypting with a custom AES-GCM implementation and appending `.sorry`. It stops SQL Server and MySQL services first, writes a qTox ransom note as `README.md`, and beacons to `198.211.104[.]54`. Huntress's Ransomware Canaries fired on the MSBuild execution. [4]

## Assessed

Named parties and their stated findings.

- Huntress assesses that a Rust-based third-stage dropper, fetched from a Cloudflare R2 URL over WebSockets, delivers an XMRig miner and mines to a pool at `td-pool-01.f1push-eino.workers[.]dev`. [4]
- Huntress assessed an 8 KB .NET DLL, `m15.dll`, delivered as base64 chunks across many sessions, that injects itself into IIS request handling in memory so nothing persists on disk, and steals the ASP.NET machine key including keys Windows generates automatically. [4]
- Huntress and Recon InfoSec both report that holding the machine key means forging ViewState, which is a route back to code execution after patching. Recon confirmed machine key theft on at least one server and notes the NemesIIS patch does not close that route. [4] [7]
- Huntress observed three attacker goals: credentials that extend access beyond IIS (machine keys, connection strings, AWS keys, and probes of the AWS, Azure and GCP metadata endpoints), continued execution with fewer interruptions (a Defender exclusion for `C:\ProgramData\netsvc`, killing competing miners, scheduled tasks, ASPX web shells), and internal discovery and archiving of web root content. [4]
- Huntress observed tooling including GodPotato fetched with `certutil` for privilege escalation to SYSTEM, the Cygwin toolkit, Invoke-ConPtyShell, NukeRAT, and one PowerShell reverse shell on a domain controller that checked a SentinelOne rollback snapshot setting. [4]
- Reporting attributes the discovery to Adam Kues of Searchlight Cyber, working with OpenAI, who reported it to Microsoft on 2026-12-02. Reports also name Exchange (Outlook on the web), RD Web Access, WSUS and Citrix portals among exposed products, and say the exploit needs legacy path handling, which is on by default and for applications targeting a framework older than 4.6.2. [4] [5]
- Huntress's technical account of the chain: ASP.NET writes a page's file name into generated code as a comment, the name comes from the request path unescaped, a path longer than 259 characters skips the framework's suspicious-path check, and a compressed `.aspx` file under WinSxS has no language declaration so it is compiled as VB.NET. [4]
- ESET assesses that NemesIIS Autohunt supports both attacker-specified targets and automatic victim selection, and that in automatic mode it chooses a country with roughly a 70 percent probability from a preferred list of 34, including the United States, China, Russia, the United Kingdom, France, Germany, the Netherlands, Canada, Australia and Japan, and roughly 30 percent from a further 74 countries. [12] [13]
- ESET assesses the automatic path as downloading the chosen country's IP zone list from the legitimate ipdeny.com service, selecting a random /16 block, scanning it on ports 80 and 443 with 512 concurrent threads, fingerprinting the hosts for IIS and ASP.NET, exploiting CVE-2026-142748, dropping a downloader and reporting success to `x.trustx[.]cc/iispost.php`. [12] [13]
- ESET says the worm's progress and status messages are all in Simplified Chinese and that this suggests a Chinese-speaking author. That is a claim about the language in the binary, not an attribution of the campaign. [12] [13]
- ESET published indicators: `sihosts.exe` (SHA-1 DC7354F29D4C16DD1311F0FE6CCA734D297C321B) and `iis.exe` (SHA-1 9F958B7BC46E3F8CBF64A56523D261524F4F1D6E), download servers `i.jiancai008[.]com`, `i.zhzy999[.]net` and `x.trustx[.]cc`, and the reporting endpoint `x.trustx[.]cc/iispost.php`. [12] [14]
- Beazley's advisory carries SHA-256 hashes for the same two files, 02c28d2dc4913434607a15947b93dc7c6185f7009f190bac8fc648e2d681fd41 for `sihosts.exe` and 3915ffe2f8f9bf922b3c2932bc36567d3502eb3d4ea39c6227ebb178715e5647 for `iis.exe`, credited to ESET. Keep the two hash sets apart, since one is SHA-1 and the other SHA-256. [14]
- BleepingComputer reports that ESET did not name or describe the next-stage payload, that it asked ESET for it, and that Blackfish Security's separate fileless malware and miner report has no established connection to Autohunt. [13]
- As reported by The Hacker News, relaying each party: Acronis counts at least eight operations using the exploit within 48 hours of the Microsoft fix, delivering Cobalt Strike, a cloud credential harvester, an infostealer with remote access capability, two competing cryptominers, a downloader that removes rival miners, a DDoS botnet recruiter and WinWatchdog, a tool that terminates security software. [15]
- As reported by The Hacker News: Palo Alto Networks Unit 42, Sophos and ThreatDown describe attacks deploying the Mallox and Weaxor ransomware families and Sorry, delivered through an in-memory loader, with one cluster creating a hidden local administrator account named `nmsadm` and enabling RDP and a WinRM listener. [15]
- As reported by The Hacker News: SOCRadar says exploitation began within hours of the first public proof of concept on 2026-12-09, targeted nearly 78 US government agencies to plant persistent web shells on 92 hosts, and that code execution is confirmed at 96 organizations. One web shell read the auto-generated ASP.NET MachineKey, which allows code execution regardless of whether NemesIIS itself has been patched. [15]
- As reported by The Hacker News: SOCRadar says the markers in one cluster's working directory are consistent with an agentic offensive framework rather than manual work, and states its own limit in the same breath, that the language of the notes may reflect how the operator instructed the agent and is not an attribution on its own. [15]
- As reported by The Hacker News: SOCRadar also describes an AI-assisted actor running from a server in Singapore that planted in-memory loaders on 532 internet-facing IIS servers across 56 countries, moved into the internal networks of 23 organizations, and harvested domain credentials, mailboxes, cloud keys and databases, with a mass run against 25,405 IIS endpoints on 2026-12-10, and says the same server ran ARTEX. [15]
- As reported by The Hacker News: Previdian counts more than 289,100 exploitation attempts from 3,647 unique attacker IP addresses across 76 countries, and Arctic Wolf Labs reports 34,794 HTTP events across 124 payload families. [15]
- Read at source on 2026-12-15, and this is the specific victim set behind the ransomware line above: Unit 42 reports one vulnerable Exchange server hit on 2026-12-12, with the `.sorry` extension and ransom note matching the Sorry family, and says it found no weakness that allows decryption. It adds that on Exchange the application pools run as LocalSystem, so every stage runs as SYSTEM inside Microsoft-signed processes and no ransomware executable is written to disk. [18]
- Sophos's own post, read through Help Net Security on 2026-12-14, gives the two chains and their counts. In the first, attackers dropped a cryptominer loader and then used an injected `notepad.exe` to drop and run Weaxor, a revised Mallox variant, as SYSTEM, which also encrypted `C:\bootmgr` and disabled some backup agents, with about 22 hours from exploitation to encryption. In the second, a SYSTEM scheduled task launched a signed `MSBuild.exe` with embedded C# that decrypted and loaded the `.sorry` ransomware in memory after stopping SQL Server and MySQL. Sophos saw Weaxor on 22 servers at 21 organizations and the `.sorry` chain on 27 servers at 25 organizations, and advises treating miner-only NemesIIS hits as possible ransomware precursors. Huntress adds that `.sorry` was deployed on Windows Server 2012 R2 hosts, and that servers released from isolation before IIS was patched were compromised again within 5 to 15 minutes. [19]
- Kevin Beaumont's estimate, from Shodan data, is that around 3.7 million internet-facing IIS servers are potentially vulnerable. That is one researcher's estimate of exposure, not a count of affected hosts, and the show has no independent figure. [20]
- Field Effect reports a self-spreading worm that scans for and exploits vulnerable servers, alongside two ransomware families. That is a second vendor reporting the worm independently of ESET, and it is an assessment rather than a measurement. [22]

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
can leak `web.config` including machine keys, and patching it is good advice, but it is not part of this exploitation and should not be merged with it. [9]
New on 2026-12-14 and 2026-12-15: the story has stopped being only a wave and acquired a worm.
What that changes is the supply of new victims, because the worm does not need a human to start
the next one. What it does not change is the remedy, which is still patch, reboot and rotate the
machine key. Four things to keep precise. First, the worm's existence and its mechanics rest on
ESET alone, and the outlets that carry it relay ESET rather than reproduce it, so it is an
assessment by one party and should be named as ESET's. [12] [13] Second, nobody has named or
described the next-stage payload, so no claim about what the worm ultimately installs is
supported. [13] Third, the Simplified Chinese strings support the narrow claim that the author
writes in that language, which is not an attribution, and no source read here attributes the
campaign to anyone. [12] [13] Fourth, the AI-assisted framing is several separate claims wearing
one coat: SOCRadar's markers for an agentic offensive framework, an ARTEX deployment on the same
server as one IIS cluster, and a count of 81 US government servers breached in under 13 hours.
SOCRadar states its own limit, that the note language is not an attribution, and the show should
repeat that limit rather than the framing. [15] Separately, secondary sources describe an
out-of-band IIS update, CVE-2026-105519, on 2026-12-10 with a warning that restarting IIS or
recycling application pools is not enough without a full server reboot. That was seen only in
secondary summaries, so it stays on the verify list rather than in the body as a fact. [15]

Added 2026-12-15: the story has moved from mass exploitation to ransomware, and that changes
the priority, not the mechanism. The KEV entry now carries known ransomware campaign use, so
the federal deadline that passed on 2026-12-12 is a deadline for a flaw that is already a
ransomware entry point. [3] [4] [12] Three things to keep separate on air. The ransomware
reports are three parties describing three sets of victims: Huntress on Windows Server 2012 R2
hosts returned to service, Unit 42 on one Exchange server, and Sophos on two chains across
dozens of servers. [4] [14] [15] None of them names an actor, and none of them is a count of
the campaign. The machine key is still the part that outlasts the patch, and the persistence
Huntress found on nearly a third of impacted servers is the reason a patched server is not a
clean server. [4] And CVE-2026-105519 is a second flaw with its own KEV entry, not a detail of
this one. [13]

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

- **EP11** (live stream 2026-12-15 on Lawrence Systems, upload 2026-12-17 on Streaming Security; times are from the upload, and who said what is inferred from the conversation, because the transcript does not mark speakers):
  - The episode opened on what matters when everything is hyped, and put this story first for that reason (about 0 to 3 min). One host called it probably the biggest one of the year unless something happens in the final two weeks, and said a new worm report had come out that morning (about 3 min).
  - One host said the Law of Collapsing Complexity "has really come to roost here", and relayed Jason Slagle's point that flaws once filed as three separate CVEs are now bundled into one chain CVE (about 2 to 4 min).
  - One host said Windows patches are hard, with several reboots possible, against Linux patching, and that customers bound by SLA terms say they cannot take a system down while it is being exploited (about 1 to 3 min).
  - Tom said he works at Huntress, which published the exploitation research, and gave the count he last shared as "three thousand one hundred and seventy something" servers (about 5 min). See verify.
  - On the aftermath, one host said a patched server is not a clean one, the hosts talked about knowing what is exposed, and one described an RMM inventory check that port scanned clients' RMM addresses and found services that were not documented (about 9 min).
  - The hosts mentioned a sysadmin who scanned and left a "hello" message on vulnerable IIS servers to tell their owners they were exposed (about 9 to 10 min).
  - Later, asking who launches these attacks, one host said a non-zero number likely come from other machines that were already popped, and that a compromised host becomes a trusted IP to launch from (about 23 min).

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
12. [ESET Research: NemesIIS Autohunt thread](https://x.com/ESETresearch/status/2132531269439197588). Posted 2026-12-14 17:40 UTC, read 2026-12-15 through search-result snippets and a secondary reproduction of the indicators rather than a fetch. Tier: vendor research.
13. [BleepingComputer: Hackers automate NemesIIS exploitation with self-spreading malware](https://www.bleepingcomputer.com/news/security/hackers-automate-nemesiis-exploitation-with-self-spreading-malware/). Published 2026-12-15, read 2026-12-15. Tier: reporting.
14. [Beazley Security: NemesIIS advisory BSL-A1259](https://labs.beazley.security/advisories/BSL-A1259). Published 2026-12-08, updated 2026-12-14, read 2026-12-15 via a search-result snippet only, not fetched in full. Tier: vendor advisory (insurer).
15. [The Hacker News: Self-Spreading Worm Exploits Critical ASP.NET RCE Flaw to Infect Microsoft IIS Servers](https://thehackernews.com/2026/12/self-spreading-worm-exploits-critical.html). Published 2026-12-15, read 2026-12-15. Tier: reporting. Relays the vendor findings from ESET, Previdian, Huntress, Acronis, Unit 42, Sophos, ThreatDown, Arctic Wolf and SOCRadar.
16. [CISA: Critical Vulnerability Impacting ASP.NET and .NET Framework Requires Immediate Patching](https://www.cisa.gov/news-events/alerts/2026/12/10/critical-vulnerability-impacting-aspnet-and-net-framework-requires-immediate-patching). Published 2026-12-10, revised 2026-12-14, read 2026-12-15. Tier: vendor advisory (US government).
17. [CISA: Known Exploited Vulnerabilities catalog, JSON feed](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json). Catalog version 2026.12.15, 1,828 entries, released 2026-12-15 17:48 UTC, read 2026-12-15. Tier: vendor advisory (US government).
18. [Palo Alto Networks Unit 42: NemesIIS, critical unauthenticated vulnerabilities in Microsoft IIS and ASP.NET actively exploited](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/). Updated 2026-12-12, read 2026-12-15. Tier: vendor research.
19. [Help Net Security: NemesIIS attacks escalate to ransomware, AI-driven intrusions at US government servers](https://www.helpnetsecurity.com/2026/12/14/nemesiis-attacks-escalate-to-ransomware/). Published 2026-12-14, read 2026-12-15. Carries Sophos's two chains, the 5 to 15 minute re-compromise detail and Microsoft's ARTEX line. Tier: reporting.
20. [Tenable: CVE-2026-142748 (NemesIIS) FAQ](https://www.tenable.com/blog/cve-2026-142748-nemesiis-faq-remote-code-execution-in-microsoft-iis-asp-net-framework). Published 2026-12-09, updated 2026-12-10, read 2026-12-15. Carries the Beaumont estimate and the CVE-2026-105519 changelog entry. Tier: vendor research.
21. [Centre for Cybersecurity Belgium: Warning, critical vulnerabilities in Microsoft IIS, ASP.NET and HTTP.sys](https://ccb.belgium.be/advisories/warning-critical-vulnerabilities-microsoft-iis-aspnet-and-httpsys-patch-immediately). Published 2026-12-09, read 2026-12-15 via search result summary, not fetched in full (HTTP 403). Carries Huntress's 2026-12-10 21:16 UTC count. Tier: vendor advisory (government).
22. [Field Effect: Mass exploitation of NemesIIS (CVE-2026-142748) against IIS servers](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748). Published 2026-12-09, read 2026-12-15 via search result summary, not fetched in full. Tier: vendor research.
