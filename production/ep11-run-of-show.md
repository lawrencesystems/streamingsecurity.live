# Streaming Security, EP11: Production Run of Show

*Live stream Tue 2026-12-15 on the Lawrence Systems channel. Uploaded to the Streaming
Security channel after the show. Hosts Tom Lawrence and Matt Lee.*

Published so Matt and anyone watching can follow the prep. This is the production doc,
not the show notes: it carries the running order, the per-story hooks, the deep dive plan,
and the chosen packaging. Show notes for aired episodes are in `content/episodes/<n>.md`.

| Field | Value |
|---|---|
| Episode | 11 |
| Live stream | Tue 2026-12-15, Lawrence Systems channel |
| Upload | Streaming Security channel, after the show |
| Hosts | Tom Lawrence, Matt Lee |
| Title | The Vendor Reached Into Your Router |
| Thumb text | Shells in the clear |
| Cold open hook | A router vendor reached into customer devices as root, in the clear, to an address it had itself called malicious, and its own notice still calls one of those shells unauthorized. |

### Story sheet (stories in order, then the deep dive)

Order rationale: story 1 is the GL.iNet GoodCloud incident, on Tom's call, and it earns the
slot on three counts. It is the only story on the board where the vendor's own documents
contradict each other, which is the accountability beat this show exists for. It is the story
the audience can act on that evening, since the check is a couple of shell commands and the
decision behind it is whether a router needs a cloud management account at all. And it is
already part of a run the show has been on: the management plane and the vendor's own
pipeline, after RMM in October and the cloud control plane in November. Story 2 is the
OpenEMR exploitation wave and story 3 is the NSA post-quantum acceleration. Both are links
dropped into the group after EP10 aired, which under the standing rule makes them picks rather
than shortlist entries, so there is no selection step left to take. The order is urgency:
OpenEMR is active exploitation with a patch and a hunt attached, and the post-quantum advisory
has a longer horizon and no new deadlines, so it reads better as the forward-looking story
near the close. Swapping 2 and 3 is a one-line change if you would rather lead with the bigger
news.

Story 4 is the TeamViewer client chain, and it earns the slot twice over. It is the freshest
item on the sheet, a day old on air, and it is the closest fit to the thread this episode
already runs, because it is a remote-access client again after the RMM and the router. It is
also the counterweight to stories 1 and 2: the same week that a router vendor and a records
platform are being taken apart for what they did not say, a remote access vendor scored 10.0
by its own bug bounty, patched every platform including branches from a decade ago, added a
compensating control and said plainly that the control is not a substitute for the patch.

Story 5 is NemesIIS, dropped on Dec 10 after this order was set. By this sheet's own rule, urgency,
it belongs at 2: it is the only story where real customer servers rather than decoys are being
exploited this week, and the KEV due date is Dec 12. It sits at 5 so the numbering holds until
you decide; moving it to 2 renumbers the hooks and nothing else. With five stories the cut, if
the clock slips, is NSA: the longest horizon and no deadline.

### The laws, and which one lands on which story

Law 1, The Law of Successive Exploitation: once a vulnerability has been found and exploited
in a product, another will be found, and another after that, so treat a first exploited CVE
as the start of a campaign and plan for compensating controls or replacement rather than
assuming one patch closes the chapter. Law 2, The Law of Collapsing Complexity: that which is
complex will no longer be too complex for threat actors, so exploit complexity is not a
reason to deprioritize anything. Both live at streamingsecurity.live/laws.

Name the law when one applies, and say plainly when neither does, because "no law applies"
is itself a finding.

Story 1 is a call for you, and Law 1 is the reading I would take. Two separate compromises of
the same device population are on the record: the November 20 attack through GoodCloud, and an
older backdoor installed in batches from September 2025 to May 2026 whose entry point the
vendor still has not established. The device-side flaw that carried the November commands was
in firmware from December 2024, and the vendor's own remediation traffic ran through it after
the cloud side was fixed. That is the shape Law 1 describes, a first exploited flaw standing
at the start of a campaign rather than the end of one. The counter reading is narrow and
honest: no CVE has been assigned for either, so nothing here is a patch that failed to close a
chapter in the technical sense. Your call.

Story 2 is Law 1 as well, and it is the most literal case the show has had. More than 100
OpenEMR CVEs were published in a single month, eight of them were exploited in sequence by a
small number of actors, the same addresses came back with a different flaw, and one IP reused
a single SQL injection 594 times. A first exploited flaw standing at the start of a campaign
is exactly what that month looks like. Law 2 is the wrong reading here, because default
credentials and a reused injection are not complexity collapsing.

Story 3 is a call, and Law 2 is the reading I would take. AI-derived cryptanalysis aimed at
post-quantum candidates is the law's own claim, that which is complex will no longer be too
complex for threat actors, made concrete twice this year, HAWK in July and module lattices in
November. The honest counter is that nothing was exploited and every reviewer says the result
is impractical, so if you would rather not stretch a law over research, say plainly that
neither law applies and give the migration reason instead.

Story 4 is arguable, and Law 1 is the reading on offer: three bulletins in five days, two of
them in the same clients, and a hotfix stacked on a patch, so a first finding is standing at
the start of a run rather than the end of one. The weakness in that reading is the strict test,
because Law 1 asks for a flaw that has been found and exploited and nothing here has been
exploited. If the strict reading is the one you hold to, say neither law applies and give the
pattern instead. Law 2 is the wrong one here, since a low-complexity pre-auth chain is not
complex exploitation becoming reachable.

Story 5 is arguable under Law 2: the chain is intricate (a request path over 259 characters that skips a
safety check, and a compressed page under WinSxS compiled as VB.NET), and it still went from patch to
mass exploitation in about a day. If that reads as a stretch, it is neither law and the reason is
that speed of exploitation is not the same claim as complexity collapsing. Your call.

| # | Story | Source link | Why it matters | Control angle | Law |
|---|---|---|---|---|---|
| 1 | **GL.iNet's own root shells on customer routers.** On Nov 20 2026 an attacker used a permission configuration error in GoodCloud's device-messaging service to send management messages to other users' devices, plus a flaw in the router's AstroWarp/SD-WAN component that ran that input as root "even when AstroWarp was turned off". RemoteToHome Consulting, a GL.iNet business partner managing these devices, found the client passes a value from a cloud message into a command as root without validating it, present from GL-MT3000 4.7.0 in December 2024 through 4.11.0, and shipped as compiled code with no published source. Attack traffic: waves from about 20:00 UTC on Nov 20, an interactive root reverse shell on two dozen routers they manage (GL-AXT1800, GL-MT6000), one command that runs as root and reports whether the KVM implant's folders exist, and a KVM taken over on Nov 19 at 02:35 UTC. An older backdoor (`urandom_seed`, `monitord`, `ujaild`) was installed in batches on 51 of their routers between September 2025 and May 2026, reporting to look-alike domains registered July to December 2025. Then the part that makes it a show story: on Dec 4 GL.iNet confirmed that device-initiated connections to 170.39.226.219 between Nov 20 19:13 UTC and Nov 21 12:57 UTC, "including reverse-shell connections", on ports 5088, 30000 to 46005, 50000 and 50001, were its own investigation and remediation, with port 5088 for device repair. It apologised, said it should have communicated earlier, and added that the confirmation applies only to the activity matching those details. Its own notice, unchanged since Nov 26, still cites a community report of a root shell to that address starting 21:40:24 UTC on Nov 20 as documenting "unauthorized remote command access", and its own staff account called the address malicious on Nov 21. RemoteToHome showed in a lab on Dec 3 that those shells were unencrypted, readable by anyone on the path and redirectable, and that on routers not restarted they kept redialling for days after the window closed. GL.iNet's published check looks for one process, `crond -i /tmp/.log`, which RemoteToHome has never found on a single router, so the remote shell, the attacker's command and the older backdoor all read as healthy in it. Only a firmware reinstall with Keep Settings off left nothing behind in their testing. Firmware went out for 7 KVM models on Nov 22, 18 router models on Nov 23 and Nov 24, and 10 more on Dec 1; advisories carry `vdb-submit` identifiers rather than CVEs; US law enforcement and CISA were notified and an outside forensic firm is retained through outside counsel. Unresolved by the vendor: no affected-device count, no CVE, no entry point for the older backdoor, and no answer on whether computers attached to affected KVMs were accessed. | [GL.iNet timeline and update, Dec 4](https://www.gl-inet.com/blogs/blog/goodcloud-security-incident-timeline-and-update-2026-12-04), [GL.iNet security notice](https://www.gl-inet.com/en-us/blogs/blog/glinet-security-notice-2026-11-20), [forum notice topic](https://forum.gl-inet.com/t/2026-11-20-gl-inet-security-notice-goodcloud-kvm-routers/73056), [COO statement, Nov 27](https://forum.gl-inet.com/t/a-message-from-gl-inet-coo-about-the-secuirty-incident/73365), [security advisories page](https://www.gl-inet.com/blogs/security-updates/security-advisories-vulnerabilities-and-cves-nov-24-2026), [RemoteToHome coordinated findings](https://github.com/RemoteToHome-io/gl-security-incident-2026), [community advisory CSA-2026-01](https://gl-i.net/security/csa-2026-01/), [community triage script](https://github.com/admonstrator/glinet-csa-2026-01), [BleepingComputer, Dec 5](https://www.bleepingcomputer.com/news/security/glinet-admits-using-reverse-shells-on-routers-during-breach-response/), [CVE-issues repo](https://github.com/gl-inet/CVE-issues) | A vendor with root on your router, reaching in from an address it had itself called malicious, and no way for you to tell its remediation from an intrusion. The client that carries the flaw is compiled with no published source, so nobody outside the company could review it. For the audience the decision is upstream of the patch: whether a router needs a cloud management account at all. | No control stops a vendor doing this, so map what limits the blast radius and what detects it: CIS 4.8 for switching off cloud management the router does not need, 12.2 and 12.3 for the network architecture and how the router itself is managed, 12.6 because the vendor's shells ran in plain text, 13.6 and 13.3 for detection, since a router dialling out to a host you did not choose shows up in flow logs before it shows up anywhere else, 6.2 for the revocation that follows, including removing the device's keys server side, 15.4 and 15.6 for what the contract says the vendor must tell you and how you watch the provider, and 17.4 for the response side. 16.x is GL.iNet's own development control, not one a customer can apply (mapping revised 2026-12-10 against the v8.1 safeguard titles) | Law 1, flagged above for your call |
| 2 | **OpenEMR exploited within a day of disclosure.** VulnCheck's canaries, deliberately vulnerable OpenEMR instances in seven countries, recorded 1,053 attacks from 12 IPs between Nov 9 and Nov 27 against eight CVEs, the first about a day after the first batch of identifiers was assigned on Nov 8; more than 100 OpenEMR CVEs were published in November alone. The eight: CVE-2026-124469 Fee Sheet SQL injection 594, CVE-2026-124450 168, CVE-2026-124490 105 and CVE-2026-124446 87 arbitrary file read and write, CVE-2026-24849 arbitrary file read 56, CVE-2026-126443 Patient Finder authorization bypass 36 which NVD says exposes names, dates of birth, contact details and Social Security numbers, CVE-2026-32238 OS command injection 6, CVE-2026-124488 encounter form bypass 1. The chain: `disposeDocument` in the FaxSMS module takes a user-controlled `file_path` without validation, so an authenticated user reads and writes files, and the target was `sqlconf.php`, which holds the database password in plain text. Credential theft to webshell to verification in under four minutes, the shell hidden in the Smarty template cache as `acl_admin.tpl.php`, and one implant that adds an SSH key as root and therefore survives patching. The busiest IP used the Docker defaults `admin:pass`. Fixed in 8.5.0, five of the eight in 8.3.0, and none of it is in CISA KEV. | [VulnCheck](https://www.vulncheck.com/blog/openemr-under-siege), [BleepingComputer](https://www.bleepingcomputer.com/news/security/openemr-healthcare-software-bugs-exploited-for-credential-theft/), [CyberScoop](https://cyberscoop.com/openemr-exploitation-vulncheck-healthcare/) | The caveat is the story: all eight need a valid staff login, and the exploitation was against VulnCheck's own decoys where the default admin password had never been changed. Competent actors with purpose-built tooling spent 23 days walking into `admin:pass`. | CIS 4.7, 4.1, 7.4, 12.2, 8.9, 8.11, and 3.11 as the nearest fit for the plaintext database password; HIPAA and GDPR Article 32 for the patient data these flaws expose | Law 1 |
| 3 | **NSA tells National Security Systems to accelerate the post-quantum transition.** The Dec 2 press release and the advisory PP-26-4956, with a joint statement from NSA, CISA and ONCD under Executive Order 14412, cite new disclosures from "frontier SI companies" about "recent discoveries that impact the security of some cryptographic systems currently in use", and name nothing further. Six actions, from cryptographic inventory through firmware roots of trust, acquisition language, cryptographic agility and reporting. No new deadlines: CNSSP 15 stands, so CNSA 2.0 in new NSS products from Jan 1 2027, un-updatable equipment out by Dec 31 2030, all protocol use by Dec 31 2031, objective 2035. The apparent trigger is Anthropic's Nov 30 lattice papers, and CIRG, Cloudflare, IBM Research and the UK NCSC all say deployed ML-KEM and ML-DSA are not affected. | [NSA release](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/), [Cloudflare, still safe](https://blog.cloudflare.com/pq-is-still-safe), [i10x timeline](https://i10x.ai/news/analysis-post-quantum-migration-ai-cryptanalysis-nsa-ncsc-bsi) | Nothing deployed is broken and the migration clock moved anyway. Refuse both "RSA is broken" and "this is nothing". | No CIS safeguard is a crypto inventory; nearest are CIS 2.1, 3.10, 3.11, 4.1, 7.4, 15.4, and 16.11 for in-house code; NIS2 Article 21, DORA Articles 9 and 10, NIST SC-12 and SC-13, PCI DSS Requirement 4 | Law 2, arguable |
| 4 | **A 10.0 in TeamViewer's clients, with the details withheld.** CVE-2026-125690, bulletin TV-2026-1017, issued Dec 7: a chain of flaws in TeamViewer Remote, Tensor and ONE clients that "could allow an unauthenticated attacker to achieve remote code execution", CVSS 3.1 base 10.0 on the vector AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:H, so network reachable with no privileges and no user interaction. Found through the bug bounty program, fixed in 15.84.7 across desktop including the Windows ARM build, 15.84.325 to 15.84.419 across mobile and Assist AR, 15.84.316 for the Android SDK, and the 15.64, 14.7 and 13.2 legacy branches too. Technical details withheld to reduce exploitation risk with a promise to publish them later. Compensating control: unpatched devices only accept connections from partners that have connected before, and TeamViewer says outright that it is not a substitute for the patch. No exploitation reported. This is the third bulletin in five days, after TV-2026-1015 (five CVEs, up to 8.8) and TV-2026-1016 (7.5 local privilege escalation), so 15.84.7 is a hotfix on top of a patch. | [Bulletin](https://www.teamviewer.com/en/resources/trust-center/security-bulletins/tv-2026-1017/), [NVD](https://nvd.nist.gov/vuln/detail/CVE-2026-125690), [CNA record](https://cveawg.mitre.org/api/cve/CVE-2026-125690) | An unauthenticated RCE in a remote-access client that sits on support desks, kiosks and factory machines, and the fix is a version number you can act on before the show ends. | CIS 2.1, 2.5, 4.1, 4.8, 7.4, 8.11, 15.4; NIS2 Article 21(2)(d) and (e) | Law 1, arguable |
| 5 | **NemesIIS: one request, then the machine key.** CVE-2026-142748, pre-authentication code injection in the ASP.NET dynamic compilation pipeline on .NET Framework, reached through IIS, CVSS 9.8, fixed Dec 8 in the December .NET Framework updates. Exploitation began the next day, and CISA added it to KEV on Dec 9 with a due date of Dec 12 and forensic triage required, while Microsoft's own record still read exploited: No on Dec 10. Huntress, Recon InfoSec, GreyNoise, watchTowr, Unit 42 and Wiz are all named in reporting. Attackers went after the ASP.NET machine key, and holding it means forging ViewState to get back into a patched server. ASP.NET Core and .NET 5 or later are not affected. Page: `nemesiis-iis-aspnet`. | [MSRC](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748), [CISA KEV](https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-142748), [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet) | The only story this week where real customer servers, not decoys, are being exploited, and the patch is not the end of it: the machine key has to be rotated. Disclosure: Tom works at Huntress, which published the analysis cited here. | CIS 7.3, 7.4, 4.8, 3, 8, 12, 13.6, 17.4 | Law 2, arguable |

Story pages for this episode: [PR #27](https://github.com/lawrencesystems/streamingsecurity.live/pull/27), drafts until EP11 airs. GL.iNet's page is already on `main`.

Deep dive topic: options, your call. Either run the wider check live on a lab router and show what GL.iNet's check misses (`/etc/mp_ip_mapping_info`, `/tmp/f`, the `netstat` swap, the `SDWAN_IP_MAPPING` rule), or take one router to stock OpenWrt and walk through what that does and does not fix.

Framework(s) to map against: CIS Controls v8.1, NIS2 / ENISA Implementing Regulation 2024/2690.

### Story hooks and bullets

Per story: the hook sentence, three bullets, and the evidence tier to name out loud. Do not
script the rest.

**1. The vendor was holding the root shell**

Hook: "A router vendor reached into customer devices as root during its breach response, from an address it had already called malicious, in the clear, and said nothing for two weeks. Its own security notice still calls one of those shells unauthorized."

- Start with the admission, in the vendor's words, then the window and the ports. Then the two things it does not reconcile: its own notice, unchanged since November 26, still cites a community report of a root shell to that address at 21:40:24 UTC on November 20 as "unauthorized remote command access", and its own staff account called that address malicious on November 21. Ask the simple question on air: if the remediation traffic and the intrusion traffic went to the same rented server, in the same window, which of the two was the attacker using?
- Then the technical half, attributed properly. The flaw is a cloud client that runs a value from a cloud message as root without checking it, present since December 2024 in RemoteToHome's reading, running whether or not AstroWarp is switched on, in a compiled binary with no published source. Their lab on December 3 showed the shells were plaintext and redirectable, and that routers not restarted kept redialling for days after the window closed. GL.iNet has not confirmed the mechanism.
- Then the check that is not enough, because this is the part the audience will act on tonight. GL.iNet's official indicator is a running process containing `crond -i /tmp/.log`, and RemoteToHome has not found that process on a single router it manages, including routers with a live root shell and routers carrying the older backdoor. The remote shell leaves no file behind, so a router restarted since November 20 can pass every process check and still have been hit. The trace that survives a restart is `/etc/mp_ip_mapping_info`, an empty file dated November 20 or later on a router that does not use AstroWarp.
- The remediation order matters more than the list, and it is the beat: do not reboot first, check while it is running, save evidence, export the GoodCloud device log before changing the cloud password, reinstall firmware with Keep Settings off, and then take the keys back at the other end, which means revoking VPN profiles on the server, removing the router's SSH keys from every machine that trusts them, and re-keying WireGuard peers. A factory reset alone is second choice, because RemoteToHome found root can write to the stored firmware image on most models they tested.

Tier to name: the vendor's own statement and timeline for the admission, its notice and forum posts for the vendor position, and independent field findings from RemoteToHome, a named business partner publishing its method and per-model survey data. The community advisory and triage script are community work, not vendor tools, and the anonymous report counts are self-selected. No CVE has been assigned for either compromise, and the relationship between them is unresolved by the vendor.

*Disclosure: Tom confirmed on 2026-12-10 that he has no sponsorship or affiliate links with GL.iNet.*

Before air: pull the GL.iNet notice and the RemoteToHome repo one more time. Specifically: whether the notice has been revised to stop describing the 21:40:24 shell as unauthorized, whether the vendor has published a device count, whether CISA has published anything, whether the older backdoor's entry point has been established, and whether any comment into the KVMs' attached computers has been answered. Every one of those is still open as this sheet was written, and each is a loop for next week if it is not closed by air.

On-air line: "The patch closed the cloud side. The device side still ran the vendor's own commands as root, hours later, in the clear."

**2. Eight flaws, a thousand attacks, and the front door was admin:pass**

Hook: "An electronic health records platform used by an estimated 100,000 providers was attacked 1,053 times in 23 days, and the busiest attacker signed in with the default password the software ships with."

- Mount the caveat in the first breath, or the segment is dishonest. Every one of the eight requires a valid staff login, the targets were VulnCheck's own decoys, and the attacker got in with `admin:pass` that nobody had changed. Then the other half: these were not scanners. Purpose-built tooling, custom payload infrastructure, a multi-architecture implant, and the same actor coming back two and a half hours later on canaries in Spain and Japan.
- Walk the chain, because it is the most instructive thing on the show this week. `disposeDocument` in the FaxSMS module takes a user-controlled `file_path` and does not validate it, so an authenticated user reads and writes files. The first file read was `sqlconf.php`, the database config, which stores the host, database name, user and password in plain text. Credential theft, webshell write and verification in under four minutes, with the shell parked in the Smarty template cache as `acl_admin.tpl.php` because it blends in with legitimate compiled templates. One implant added an SSH key as root, which means it survives the upgrade.
- Then the number that should be a headline and is not: as of November 30, none of the eight is in CISA KEV, and neither is any of the more than 200 OpenEMR CVEs cataloged over the past decade. The list federal agencies patch against and private teams use to set priority contains nothing from this platform, while this platform's flaws were being reused 594 times.

Tier to name: one vendor's canary telemetry. The CVE list is corroborated across five outlets and the attack counts are not independently reproduced, there is no victim reporting, and nobody has named an actor. VulnCheck says it added all eight to its own KEV catalog while CISA's has none, and the two lists use different criteria, so that gap is a question rather than a finding.

Do not say 100,000 providers were breached. That number is the platform's reach, not an impact figure. The patient count, more than 200 million, is reach. Baines to CyberScoop is the line to read: "This wasn't background noise or unfocused scanning. We observed targeted exploitation by a small number of actors with purpose-built (or AI-built) tools."

On-air line: "Eight flaws, a thousand attacks, an SSH key that survives the patch, and the front door was the password that shipped in the Docker image."

Law check: Law 1, and it is the most literal case yet. Paste the reasoning from the laws section above and say it out loud.

**3. The crypto clock moved, and nothing is broken**

Hook: "The NSA told national security systems to accelerate their move off quantum-vulnerable cryptography, and its stated reason was not quantum computers. It was AI companies disclosing something about cryptography already in use, and the agency will not say what."

- Lead with the new reason, because it is the story. The December 2 release says frontier SI companies "engaged with the U.S. government to responsibly disclose recent discoveries that impact the security of some cryptographic systems currently in use". That is deployed cryptography, not a future machine, and the NSA names nothing. No one has confirmed what it refers to.
- Then the disagreement, which is the honest centre of the segment. Anthropic published four lattice papers on November 30, the lead one titled "Galactic quasi-polynomial quantum algorithms for integral and module lattices", and its own statement says the results have no practical real-world consequences. CIRG put the cost above 2^1000 quantum operations against even the smallest parameter sets. Cloudflare on December 1: purely theoretical, no impact on deployed cryptosystems, billions of logical qubits needed against today's thousands, and 73 percent of human traffic to its network is already post-quantum encrypted. IBM Research and the UK NCSC agree. So, in its own words, does the joint statement from ONCD, NSA and CISA: the SI advances "do not present an immediate and widespread threat to that cryptography". Both halves go on air, because a policy acceleration driven by an unexplained disclosure is a real finding and "your encryption is broken" is not.
- Then what changed in 48 hours, because that is the news: the joint statement from NSA, CISA and ONCD, the UK NCSC calling for urgent work on high-value and critical systems by January 1 2031, and a joint statement from Amazon, Apple, Google, Microsoft, OpenAI, Oracle, Cloudflare and Anthropic backing the US guidance, and Cloudflare moving its own fully post-quantum target from 2029 to 2027 on December 3.
- Close on the reframe your audience can use. The six actions are inventory, prioritise firmware roots of trust, write CNSA 2.0 into acquisitions, plan for hardware replacement, build in cryptographic agility, and report what is vulnerable. No new deadline came with them; CNSSP 15 stands at 2027, 2030, 2031 and 2035. Harvest now, decrypt later means the retention period is the exposure window, so a seven-year retention obligation against a 2031 or 2035 migration is already a risk decision rather than a plan.

Tier to name: official primary from NSA, CISA and ONCD, then independent technical assessment from CIRG, Cloudflare, IBM Research and the UK NCSC, then commentary. The link between the lattice papers and the advisory is an inference from timing, and the commentary source says outright that the Anthropic work is not confirmed to be what the NSA meant. Do not let the phrase about cryptography in use be read as the NIST standards being broken.

On-air line: "The NSA said cryptography you are using today is affected, and it would not say by what. The reviewers say nothing deployed is broken. Both of those are true and you should plan anyway."

Law check: Law 2 is arguable and it is your call. The reasoning is in the laws section. If it feels like a stretch over research rather than exploitation, say neither law applies and give the migration reason instead.


**4. The remote support tool with a 10.0 and no details**

Hook: "TeamViewer's clients carry an unauthenticated remote code execution chain scored 10.0 out of 10, and the company is not telling anyone how it works. That is a defensible choice here, and this is how to tell."

- Read the vector, because the 10.0 is earned rather than assigned: network reachable, no privileges required, no user interaction, scope changed, and high impact on confidentiality, integrity and availability. An unauthenticated RCE in a client deployed on support desks, kiosks, factory floor machines and home laptops.
- Then the handling, which is genuinely better than most of what this show has covered this autumn, and it is worth saying so on air because the contrast is the lesson. It came through the bug bounty program. Every supported platform is fixed, including branches from a decade ago, 13.2 and 14.7. TeamViewer added a server-side control that limits unpatched devices to partners that have connected before, and it says plainly that the control does not replace the update. Set that beside N-central, ConnectWise and the Azure notice.
- Then the operational trap, because your clients will hit it tonight and call you. That server-side measure means new connections to an unpatched device will fail. Do not diagnose it as an outage, a licence problem or a firewall change. Patch to 15.84.7 and it disappears.
- Then the timing, which is the sharpest detail on the sheet. This is the third TeamViewer bulletin in five days: TV-2026-1015 on December 3 fixed five CVEs in the same three products rated up to 8.8, and TV-2026-1016 the same day fixed a local privilege escalation in the backup add-on. So 15.84.7 is a hotfix stacked on a patch, and if you updated on December 3 you are still vulnerable today.
- Then the honest tension. A 10.0 with the details withheld cannot be triaged by a defender, and a pre-auth chain in a mass-deployed remote access tool is exactly the thing that gets exploited within days. TeamViewer says there is no indication of exploitation and that it was not publicly known before the bulletin, and that is vendor-attested. The commitment is to publish the technical details once users have had a chance to update, so the loop to carry into next week is whether they do, and how long that takes.

Tier to name: everything that matters here is the vendor's own, the bulletin, the CNA record and the change log, and they agree with each other; NVD republishes the same text rather than scoring it independently. The no-exploitation claim and the compensating control cannot be checked from outside, and the withheld details mean nobody outside can assess the chain yet, which is the stated purpose of withholding them.

On-air line: "The score is earned, the fix is a version number, and the vendor handled it better than most. None of that is a reason to leave it until Monday."

Re-checked 2026-12-10: technical details still withheld, and CVE-2026-125690 is not in CISA KEV (catalog 2026.12.09). The Dec 3 bulletins were fixed in 15.84 and 15.64.9, so the "updated on December 3 and still vulnerable" line is now sourced to TeamViewer's own bulletins. Re-read the bulletin on show morning.

Law check: Law 1 is arguable on the successive-findings reading, three bulletins in five days and two of them in the same clients. The strict reading asks for a flaw that has been found and exploited, and nothing here has been, so say whichever you hold to and give the pattern either way. Law 2 is the wrong one.

---

**5. One request, then the machine key**

Hook: "One unauthenticated request runs code on IIS servers running classic ASP.NET. It was patched on Tuesday and exploited on Wednesday, and the part that outlasts the patch is the key the attackers went looking for."

- Read the timeline, because it is the story: the fix on December 8, exploitation from December 9, and the KEV listing the same day with a due date of December 12 and forensic triage required. Microsoft's own record still read exploited: No on December 10. Say both out loud rather than picking one.
- Then the part a patch does not fix. Attackers searched for the ASP.NET machine key, including the keys Windows generates automatically, and a party holding that key can forge ViewState and get back into a fully patched server. Rotation is the remediation, and no source publishes how often the key was actually taken.
- Then the scope and the check. Classic ASP.NET on .NET Framework is affected; ASP.NET Core and .NET 5 or later are not. Reporting names Outlook on the web, RD Web Access, WSUS and Citrix portals among exposed products. The detection signal is the IIS worker starting `vbc.exe` twice for a request that reaches the compiler.

Tier to name: Microsoft and CISA primaries for the flaw and the KEV listing, and exploitation confirmed by several independent parties. The counts (532 servers, then 1,579, then 2,261 hosts) are one vendor's telemetry, revised in place, and not an industry total. Do not merge iis2bleed, CVE-2026-145705, into this story: it is a separate HTTP.sys flaw.

Disclosure: Tom works at Huntress, which published the analysis cited here. Say it on air.

Before air: re-read the Huntress post for its latest count and the MSRC record for its exploited flag on show morning.

On-air line: "The patch closes the door. It does not change the locks, and the attackers were after the keys."

Law check: Law 2 is arguable, and the reasoning is in the laws section above. Your call.

## Open loops carried from EP10

Answer these on air, or say "still no fix". Full detail and sources in `backlog.md`.

I do not have the EP10 transcript, so I cannot tell which of these were answered live on
December 1. Confirm before air and delete the ones that were closed.

| Loop | What to check before air | Control angle |
|---|---|---|
| Microsoft final post-incident report | Was due November 20. Check what it adds beyond the preliminary one, especially the bulkhead isolation that failed to contain the cascade and why Exchange Online could not fail out of the gateway. | CIS 4.1, 16.7, 17.x |
| Azure API Management Classic | Whether Microsoft has published a public advisory or a CVE, whether the NSM attribution has been corroborated, and whether the deprecated endpoint produced any log anyone can read. | CIS 8.2, 8.5, 8.9, 8.11 |
| 1Password | Whether any independent validator has checked the vault claim, whether a customer count has appeared, and whether the employee GitHub takeover has a root cause. | CIS 5.4, 6.8, 16.1, 16.11 |
| Cleverbridge | Whether the company has said where the CVV was stored and for how long, how many customers are affected, and which merchants are downstream. Two notice texts still disagree on the field. | CIS 3.1, 3.12, 15.1, 15.4 |
| RansomwareHelp prosecution | Whether Palacio has been arraigned, whether the co-defendant or the unnamed partner has been charged, and what the government recovers from the forfeiture list. | CIS 15.1, 15.3, 15.4 |
| ScreenConnect campaign counts | Whether Huntress's numbers moved, whether ConnectWise validated or dropped the extension assessment, and whether anyone tied it to CVE-2026-84869. | CIS 2.1, 2.5, 13.11 |
| wfx-loot aftermath | Whether the automated publishing triggers that made two packages look like a supply chain attack were fixed, and whether GitHub or the registries changed anything. | CIS 16.1, 16.11 |
| Infoblox | Whether customers have been notified, and whether the NIOS configuration snapshots contained credentials, TSIG keys or API tokens. Nobody has confirmed either way. | CIS 3.12, 15.3, 15.4 |
| ARTEX detection numbers | Whether an accurate count of exposed consoles has replaced the two scanner estimates, and whether Microsoft updated its tenant figures. | CIS 8.11, 12.4 |
| N-able and Able2Shell | Carried from EP8: whether the hotfix shipped, whether hosted N-central came back, and whether N-able still reports scanning only with no confirmed exploitation. | CIS 7.4, 15.1, 15.4 |
| FAA router root cause | Carried from EP9: the agency had not established one. Check for the post-incident finding and whether the disabled feature came back on. | CIS 4.2, 12.4, 16.7 |
| GoAhead Mbed TLS value | Still a verification item in `backlog.md`: the one-byte DH modulus value the X post calls "04". Confirm with FoxIO before citing it again. | CIS 16.4, 15.4 |

---

## Beats that never drop

- Which control would have caught this.
- Framework mapping with a specific control to go check.
- Open unknowns named on air and followed up next week.
- Chat questions answered live, in order.
- Evidence tier named for every claim.
- Name the law when one applies, and say plainly when neither does.
