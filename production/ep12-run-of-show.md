# Streaming Security, EP12: Production Run of Show

*Live stream Tue 2026-12-29 on the Lawrence Systems channel. Uploaded to the Streaming
Security channel after the show. Hosts Tom Lawrence and Matt Lee.*

Published so Matt and anyone watching can follow the prep. This is the production doc,
not the show notes: it carries the running order, the per-story hooks, the deep dive plan,
and the chosen packaging. Show notes for aired episodes are in `content/episodes/<n>.md`.

| Field | Value |
|---|---|
| Episode | 12 |
| Live stream | Tue 2026-12-29, Lawrence Systems channel |
| Upload | Streaming Security channel, after the show |
| Hosts | Tom Lawrence, Matt Lee |
| Title | Nine MSP Vendors, One Bad Week |
| Thumb text | Who tests this? |
| Cold open hook | In one week in December the companies that sell software to managed service providers were breached or had to revoke keys, and one of them credited an AI team for finding bugs in its product in the same week attackers were chaining its flaws for remote code execution. |

### Story sheet (stories in order, then the deep dive)

Order rationale: this episode is shaped by Tom's brief for 2026-12-29, fewer story links
and a wider argument, so it runs three segments instead of the usual four or five.

Story 1 is NemesIIS, and it leads because Tom named it as the one that had a lot of
impact, and because it is the only story on the board where real customer servers rather
than decoys are being exploited at scale. It ran on EP11, so the angle here is the
year-in-review reading: what changed since that sheet was written, and why it is the
clearest example of the argument the rest of the episode makes. The KEV entry now flags
known ransomware campaign use, and the hosts that got hit hardest are the ones with no
patch to install.

Story 2 is the December roll call, and it is one segment, not nine stories, on Tom's
instruction not to go into details on those companies. The reason it works as a single
segment is that the failure mode is identical across all of them: a vendor holding
credentials, integration keys or delegated access into customer environments, and an
attacker using the vendor's own channel or its own trust to get in. Nine names, one
argument. The order inside the segment is the one that reads best on air, worst first:
MSPbots and Zomentum are the two with the most complete vendor postmortems, Thread and
Rewst are the two where the vendor's own containment is the story, PaperCut and HaloPSA
are the two with exploits in the wild, and TD Synnex and ConnectWise are the two where
the vendor has not said everything.

Story 3 is the discussion, and it closes the show because it is the point. It is also
the designated cut if the clock slips, since the roll call in story 2 already carries
the receipts and the discussion can be shortened without losing a fact.

The three stories already tagged EP12 in `backlog.md` are dropped on Tom's call of
2026-12-29: orjson and the Home Assistant dependency swap (story 1), the Lowe's Magecart
skimmer (story 2) and the fake Qwen models on ModelScope (story 3). None of them is an
MSP-space story, and this episode's shape is the MSP stack. Their backlog rows are marked
deferred with the date and who said it. Draft pages for all three exist on the unmerged
[PR #33](https://github.com/lawrencesystems/streamingsecurity.live/pull/33) branch, which
also carries the 1Password loop-closure page, so that pull request needs trimming or
closing before it merges. The 1Password loop closure tagged EP12 is answered, see the
loops table.

### The laws, and which one lands on which story

Law 1, The Law of Successive Exploitation: once a vulnerability has been found and
exploited in a product, another will be found, and another after that, so treat a first
exploited CVE as the start of a campaign and plan for compensating controls or
replacement rather than assuming one patch closes the chapter. Law 2, The Law of
Collapsing Complexity: that which is complex will no longer be too complex for threat
actors, so exploit complexity is not a reason to deprioritize anything. Both live at
streamingsecurity.live/laws.

Name the law when one applies, and say plainly when neither does, because "no law
applies" is itself a finding.

Story 1 is Law 1, and it is the cleanest case on the board. Patched 2026-12-08,
exploited from 2026-12-09, in KEV on 2026-12-09 with a due date of 2026-12-12, a worm
by 2026-12-14, and ransomware deployed through it by 2026-12-12. A first exploited flaw
standing at the start of a campaign rather than the end of one.

Story 2 is Law 2, and it is the argument the whole episode rests on. None of these nine
incidents needed a complex exploit. A stored integration key, a GitHub personal access
token, a CI runner, a delegated partner relationship, a database backup holding
encrypted keys. The complexity that used to be a reason to deprioritize is gone, and
what is left is exposure and impact. Law 1 also lands on two of them: PaperCut had two
flaws in CISA KEV on 2026-08-31 and a chain of up to four in December, and HaloPSA had
Able2Shell on N-able in November and Halo2Shell in December from the same researcher.

Story 3 is neither law, and saying so is the finding. It is not a story about a flaw, it
is the implication of both laws: if the tooling that finds bugs is cheap and the attack
surface is everyone's integration keys, then the vendor's own testing is the control,
and no customer control reaches inside a vendor's build.

| # | Story | Source link | Why it matters | Control angle | Law |
|---|---|---|---|---|---|
| 1 | **NemesIIS: the year's most impactful MSP-space attack.** CVE-2026-142748, pre-authentication code injection in the ASP.NET dynamic compilation pipeline on .NET Framework, reached through IIS, CVSS 9.8, fixed 2026-12-08. Exploitation began the next day, CISA added it to KEV on 2026-12-09 with a due date of 2026-12-12 and forensic triage required, and the KEV entry now flags known ransomware campaign use. Counts reached at least 3,395 servers in about 3,066 organizations under 1,584 partners by 2026-12-12, with new compromises down about 98 percent from the peak. A self-spreading worm, NemesIIS Autohunt by its authors, was reported by ESET on 2026-12-14. The part that outlasts the patch is the ASP.NET machine key: holding it means forging ViewState to get back into a fully patched server. ASP.NET Core and .NET 5 or later are not affected, and Windows Server 2012 R2 has no patch to install. Page: `nemesiis-iis-aspnet`, published on EP11. | [MSRC](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748), [CISA KEV](https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-142748), [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet) | It is the only story this year where real customer servers rather than decoys are being exploited at scale, and the remediation outlasts the patch. Disclosure: Tom works at Huntress, which published the analysis cited here. | CIS 7 and 8 (patch management and audit logs), 3 (the machine key and the secrets in `web.config`), 17 (incident response, evidence before a reboot) | Law 1 |
| 2 | **The December roll call: nine MSP-stack vendors, one week.** MSPbots told current and former customers to revoke every API key, token and Microsoft 365 application permission on 2026-12-25 after a platform breach, disclosed by its chief executive on Reddit, and Huntress says attackers pushed SQL through its cloud-to-agent channel into a provider's PSA server and revealed more than 450 IT Glue passwords in about 12 minutes from an MSPbots address. Zomentum's postmortem, published 2026-12-29, says an unauthorized party used a stolen GitHub personal access token to run code on a self-hosted CI runner, escaped to the host, took the runner's AWS role credentials and read Secrets Manager from 88 rotating addresses; an engineer found it by noticing unfamiliar manual workflow runs and there was no automated detection. Thread took its platform offline on 2026-12-20 after unauthorized activity in production, and ConnectWise deactivated every Thread API member. Rewst blocked unauthorized access to its Rewst Classic US instance on 2026-12-26 and told customers to rotate every integration password and API key. HaloPSA was hit by Halo2Shell, a public unauthenticated chain published 2026-12-27 by the same researcher who published Able2Shell, with Huntress seeing exploitation against one organization the next day. PaperCut shipped 26.0.8 and 25.0.15 on 2026-12-28 for seven CVEs after confirming attacks that chained up to four vulnerabilities for remote code execution. CloudRadial reset 28 API keys set up for SimpleSat after SimpleSat said an attacker read stored connection details. Huntress says a Synnex Australia technician login obtained Azure tokens in at least 426 Microsoft 365 tenants it protects through delegated partner access, and Synnex has not publicly confirmed an incident. ConnectWise took its Australian Portal offline on 2026-12-26 over suspicious activity on database servers supporting ConnectWise Command, then reset PSA Classic integration keys. No page yet, these are mentions rather than segments. | [MSPbots via emailexpert](https://emailexpert.com/mspbots-breach-revoke-api-keys-microsoft-365/), [Kaseya status](https://status.kaseya.com/), [Zomentum postmortem](https://status.zomentum.com/incidents/hcbr8481qblb), [Thread trust center](https://trust.getthread.com/), [Rewst via Field Effect](https://fieldeffect.com/blog/rewst-classic-us-security-incident), [Halo2Shell via Huntress](https://www.huntress.com/blog/halo2shell-halopsa), [PaperCut bulletin](https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/), [CloudRadial status](https://status.cloudradial.com/incident/1168584), [Huntress on Synnex](https://support.huntress.io/hc/en-us/articles/59012511408787-2026-December-Synnex-Vulnerability), [ConnectWise advisories](https://www.connectwise.com/company/trust/advisories) | One week, nine vendors, one failure mode: the vendor holding credentials or delegated access into customer environments. The customer cannot patch any of it. Disclosure: Tom works at Huntress, which published the Halo2Shell analysis and the Synnex advisory cited here. | CIS 15 (service provider management), 6 (access control and revocation), 8 (audit logs), 16 and 18 (the vendor's own software security and testing, which no customer control reaches) | Law 2 |
| 3 | **The discussion: vendors should test their software the way attackers now do.** The receipts are the vendors' own. PaperCut's bulletin of 2026-12-28 says the release addresses issues "identified through analysis of a small number of public facing PaperCut server attacks, vulnerabilities found through Anthropic Threats team's assistance and Attack Delta's analysis", and attributes CVE-2026-160620 and CVE-2026-160617 to "Anthropic Threats team, assisted by Claude". Zomentum's postmortem says the entry was a command injection flaw in an internal CI workflow on a self-hosted runner, and that detection was an engineer noticing unfamiliar manual runs with no automated detection. Thread says it is "expanding ongoing automated security testing and defense, including AI-assisted testing and defense". Set that beside the tools attackers are using, which are cheap and good at finding bugs, and the argument is that the same capability pointed at the vendor's own build is the control. | [PaperCut bulletin](https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/), [Zomentum postmortem](https://status.zomentum.com/incidents/hcbr8481qblb), [Thread trust center](https://trust.getthread.com/) | This is the point of the episode, and it is the only segment where the answer is a change in vendor behaviour rather than a patch number. | CIS 16 (application software security) and 18 (penetration testing) are the vendor-side controls; 15.4 and 15.6 are the customer-side lever, since a customer cannot score a vendor's 16 or 18 | Neither law |

Story pages for this episode: NemesIIS is published at `nemesiis-iis-aspnet` from EP11.
The December roll call has no story pages, because Tom's instruction for this episode is
mentions rather than segments. Say the word and pages get built for the ones that carry
airtime, PaperCut and Halo2Shell first.

Show-day re-check, 2026-12-29: every primary for the roll call was read between 07:40 and
08:10 EST. The two that moved since the week started are the PaperCut bulletin, published
2026-12-29 10:00 AEDT with the seven CVEs and the attribution lines, and the Zomentum
postmortem, published 2026-12-29 08:15 UTC. Re-read both before air.

Deep dive topic: options, your call. Either read the PaperCut bulletin's acknowledgement
line on air and walk all seven CVEs with who found each one, which is the thesis in a
vendor's own words, or walk the Zomentum postmortem's detection section, since a human
noticed the manual workflow runs and there was no automated detection at all. I would
pick the PaperCut one, because it is the only place a vendor has written down that an AI
team found bugs in its product and shipped the fix.

Framework(s) to map against: CIS Controls v8.1, NIS2 / ENISA Implementing Regulation 2024/2690.

### Story hooks and bullets

Per story: the hook sentence, three bullets, and the evidence tier to name out loud. Do
not script the rest.

**1. NemesIIS and the keys that outlasted the patch**

Hook: "Microsoft patched an IIS flaw on a Tuesday, attackers were running code on servers
by Wednesday, and the part that outlasts the patch is the key the attackers went looking
for. That is the most impactful attack in the MSP space this year, and it is still open."

- Read the timeline, because it is the story: the fix on December 8, exploitation from
  December 9, and the KEV listing the same day with a due date of December 12 and forensic
  triage required. The KEV entry now flags known ransomware campaign use, where the read on
  December 10 recorded unknown.
- Then the part a patch does not fix. Attackers searched for the ASP.NET machine key,
  including the keys Windows generates automatically, and a party holding that key can
  forge ViewState and get back into a fully patched server. Rotation is the remediation,
  and no source publishes how often the key was actually taken.
- Then the hosts that cannot be patched at all. Windows Server 2012 R2's final Extended
  Security Update shipped in October 2026, so there is no update to apply and the fix is a
  migration. Huntress reports ransomware deployed shortly after exploitation on those hosts.

Tier to name: Microsoft and CISA primaries for the flaw and the KEV listing, and
exploitation confirmed by several independent parties. The counts are one vendor's
telemetry, revised in place, and not an industry total. Disclosure: Tom works at Huntress,
which published the analysis cited here. Say it on air.

Re-checked 2026-12-29: the story page `nemesiis-iis-aspnet` is published and carries the
2026-12-15 read. Re-read the MSRC record and the KEV entry before air, since both have
moved since EP11.

On-air line: "The patch closes the door. It does not change the locks, and the attackers
were after the keys."

Law check: Law 1, and say the reasoning out loud.

**2. Nine vendors, one week, and the keys they stored**

Hook: "In one week in December, nine companies that sell software to managed service
providers were breached or had to revoke keys. Not one of them was a customer mistake,
and not one of them could be patched by the people it happened to."

- Open with the pattern, not the names: every one of these is a vendor holding
  credentials, integration keys or delegated access into customer environments, and the
  attacker used the vendor's own channel or its own trust. MSPbots is the clearest, since
  Huntress says attackers pushed SQL through its cloud-to-agent channel into a provider's
  PSA server and revealed more than 450 IT Glue passwords in about 12 minutes.
- Then the two with the most complete vendor postmortems, because they are the ones the
  audience can learn from. Zomentum says a stolen GitHub personal access token ran code on
  a self-hosted CI runner, escaped to the host, took the runner's AWS role credentials and
  read Secrets Manager from 88 rotating addresses, and that an engineer found it by
  noticing unfamiliar manual workflow runs with no automated detection. Thread says it
  found unauthorized activity in production on December 20 and took the platform offline,
  and ConnectWise deactivated every Thread API member as a precaution.
- Then the ones with exploits in the wild, and the one where the vendor has not said
  everything. Halo2Shell is a public unauthenticated chain to SYSTEM published December 27
  by the same researcher who published Able2Shell on N-able in November, and Huntress saw
  exploitation against one organization the next day. PaperCut confirmed attacks chaining
  up to four vulnerabilities for remote code execution and shipped fixes on December 28.
  And Huntress says a Synnex Australia technician login obtained Azure tokens in at least
  426 Microsoft 365 tenants through delegated partner access, with no public Synnex
  confirmation, so say plainly what that number is: monitored tenants, not confirmed
  breaches.

Tier to name: vendor primaries for every name on the list, and independent telemetry from
Huntress and CloudRadial where they have it. Two of these are Huntress's own publications,
so the disclosure line is required: Tom works at Huntress. The Synnex figure is
Huntress-observed and not vendor-confirmed, and the 426 is a count of monitored tenants,
not confirmed breaches.

Say plainly where the list is not a list of victims. CloudRadial appears here as the
responding vendor, not the breached one: it deleted the MSPbots API keys it could identify
across its US, UK, AU and CA clusters on 2026-12-25, and separately reset 28 keys set up
for SimpleSat on 2026-12-28 after SimpleSat told its customers an attacker read stored
connection details. SimpleSat is the vendor that was hit in that second chain, and it is
not on the list. If the segment counts nine, count what happened to each, not breaches.

Re-checked 2026-12-29 08:10 EST: the Zomentum postmortem and the PaperCut bulletin were
both published this morning and have not been re-read since. Re-read both before air.

On-air line: "None of this needed a zero-day. It needed a vendor that stored your keys and
a CI runner nobody was watching."

Law check: Law 2, and name Law 1 on PaperCut and HaloPSA where a first exploited flaw
stood at the start of a run rather than the end of one.

**3. The vendors that test their own software**

Hook: "PaperCut wrote down that an AI team found bugs in its product and shipped the fix.
That is the control this whole episode is arguing for, and no customer control reaches
inside a vendor's build."

- Read the attribution, in the vendor's own words. PaperCut's bulletin says the release
  addresses issues found through analysis of public-facing server attacks and "vulnerabilities
  found through Anthropic Threats team's assistance and Attack Delta's analysis", and
  attributes two of the seven CVEs to "Anthropic Threats team, assisted by Claude". That is
  a vendor crediting an AI team for finding bugs in its product, in the same week attackers
  were chaining up to four of them for remote code execution.
- Then the counter-case, from Zomentum's own postmortem: the entry was a command injection
  flaw in an internal CI workflow on a self-hosted runner, and detection was an engineer
  noticing unfamiliar manual runs. There was no automated detection. The vendor's pipeline
  was the attack surface, and nothing in it was watching.
- Then the argument, which is Tom's: the tools threat actors are using take low skill and
  are good at finding bugs, so the vendors who ship into MSP stacks should be pointing the
  same capability at their own builds before someone else does. Thread says it is expanding
  automated security testing including AI-assisted testing and defense. Ask on air which
  vendors have a bug bounty, which have published an acknowledgement line like PaperCut's,
  and which have none, because that is the only signal a customer can actually read.

Tier to name: vendor primaries for the attribution lines, and the vendors' own postmortems
for the detection gaps. This segment is opinion on top of those receipts, and saying so is
what keeps it honest. The claim that AI-found bugs are cheaper than human-found bugs is not
sourced anywhere and should not be stated as a fact.

On-air line: "The attackers found four bugs in a chain. The vendor found seven and credited
an AI team for two of them. That is the difference between a vendor and a target."

Law check: neither law, and say why. This is not a story about a flaw, it is the implication
of both laws.

---

## Open loops carried from EP11

Answer these on air, or say "still no fix". Full detail and sources in `backlog.md`.

EP11's transcript exists now, pulled 2026-12-17 by a local whisper pass, and it does not
settle these on its own. It has no speaker marks, and a grep for every loop subject below
returns nothing in it, so no loop is marked closed on the strength of it. Tom was on that
call: name which of these closed and I will record each with its date. Every loop stays
open until then.

1Password is only half closed, and this sheet said otherwise until 2026-12-29. The root
cause and remediation were published on 2026-12-17, which closes the "what was the root
cause" question. Three questions on the story page are still open: whether an independent
party has checked the claim that vault data was not taken, since CrowdStrike was engaged
and has published nothing; how many customers were affected and who was notified, since
there is still no count; and whether the AI-assistance assessment holds up, since
1Password calls it an assessment and names nobody. Tom's Lawrence Systems video of
2026-12-20, "1Password's Incident Was Preventable", is the on-air reference for this
segment: https://youtu.be/TIRGkauQsJE

| Loop | What to check before air | Control angle |
|---|---|---|
| 1Password | Three questions still open on the page. Whether an independent party has checked the vault-data claim, since CrowdStrike was engaged to validate and has published nothing as of 2026-12-17. How many customers were affected and who was notified, since there is still no count and 1Password says not all user records were downloaded. And whether the AI-assistance assessment holds up, since 1Password calls it an assessment and names nobody. The root-cause half is closed by the 2026-12-17 posts. On-air reference, Tom's video of 2026-12-20: https://youtu.be/TIRGkauQsJE | CIS 5.4, 6.8, 16.1, 16.11 |
| Microsoft final post-incident report | Was due November 20. Check what it adds beyond the preliminary one, especially the bulkhead isolation that failed to contain the cascade and why Exchange Online could not fail out of the gateway. | CIS 4.1, 16.7, 17.x |
| Azure API Management Classic | Whether Microsoft has published a public advisory or a CVE, whether the NSM attribution has been corroborated, and whether the deprecated endpoint produced any log anyone can read. | CIS 8.2, 8.5, 8.9, 8.11 |
| Cleverbridge | Whether the company has said where the CVV was stored and for how long, how many customers are affected, and which merchants are downstream. Two notice texts still disagree on the field. | CIS 3.1, 3.12, 15.1, 15.4 |
| RansomwareHelp prosecution | Whether Palacio has been arraigned, whether the co-defendant or the unnamed partner has been charged, and what the government recovers from the forfeiture list. | CIS 15.1, 15.3, 15.4 |
| ScreenConnect campaign counts | Whether Huntress's numbers moved, whether ConnectWise validated or dropped the extension assessment, and whether anyone tied it to CVE-2026-84869. | CIS 2.1, 2.5, 13.11 |
| wfx-loot aftermath | Whether the automated publishing triggers that made two packages look like a supply chain attack were fixed, and whether GitHub or the registries changed anything. | CIS 16.1, 16.11 |
| Infoblox | Whether customers have been notified, and whether the NIOS configuration snapshots contained credentials, TSIG keys or API tokens. Nobody has confirmed either way. | CIS 3.12, 15.3, 15.4 |
| ARTEX detection numbers | Whether an accurate count of exposed consoles has replaced the two scanner estimates, and whether Microsoft updated its tenant figures. | CIS 8.11, 12.4 |
| N-able and Able2Shell | Carried from EP8: whether the hotfix shipped, whether hosted N-central came back, and whether N-able still reports scanning only with no confirmed exploitation. Now also carries the Halo2Shell connection, same researcher, two months apart. | CIS 7.4, 15.1, 15.4 |
| FAA router root cause | Carried from EP9: the agency had not established one. Check for the post-incident finding and whether the disabled feature came back on. | CIS 4.2, 12.4, 16.7 |
| GoAhead Mbed TLS value | Still a verification item in `backlog.md`: the one-byte DH modulus value the X post calls "04". Confirm with FoxIO before citing it again. | CIS 16.4, 15.4 |
| `*sshole` aftermath | Carried from EP10's sheet, put back 2026-12-15. Answered in part: CISA did add CVE-2026-123158, on 2026-11-09 with a due date of 2026-11-12 and ransomware use unknown. Still open: whether anything beyond recon was observed. | CIS 4.1, 4.8, 7.4 |

---

## Beats that never drop

- Which control would have caught this.
- Framework mapping with a specific control to go check.
- Open unknowns named on air and followed up next week.
- Chat questions answered live, in order.
- Evidence tier named for every claim.
- Name the law when one applies, and say plainly when neither does.
