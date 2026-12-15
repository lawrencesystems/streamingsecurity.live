---
title: "Marquis v. SonicWall: a lawsuit as the root cause process"
slug: sonicwall-marquis-lawsuit
draft: false
status: developing
summary: "Fintech Marquis sued SonicWall on 2026-02-23 in the Eastern District of Texas, alleging its 2025 ransomware attack used firewall data and MFA scratch codes stolen in SonicWall's cloud backup breach. SonicWall first put the backup incident at under 5% of firewalls, then said every cloud backup customer's files were accessed. The case is pending."
episodes: [1]
assigned: null
cves: []
controls: ["3", "11", "15", "17"]
vendors: ["SonicWall"]
products: ["MySonicWall cloud backup"]
actors: []
disclosure: []
law: ""
open_questions:
  - q: "What does the litigation show about the root cause of SonicWall's cloud backup breach?"
    raised: 1
    check: "The CourtListener docket [2]."
    closed: null
    answer: ""
    note: "Read 2026-12-10: the court denied SonicWall's motion to transfer venue on 2026-09-28 (Dkt. 24). Dkt. 29, filed 2026-11-23, is labelled 'Dismiss', and Dkt. 30, entered 2026-12-08, is an 'Order Governing Proceedings'. Neither has public text, so what they ask for or order is not known [2]. Updated 2026-12-15: the publicly readable docket shows the venue fight and a settlement track in the related case, not root cause. SonicWall's motion to transfer to the Northern District of California, Dkt. 8, was denied on 2026-09-28 with the opinion published (Dkt. 24), and the docket's last entry date is 2026-11-03. In the related In Re Marquis Software Solutions Data Breach Litigation, 4:25-cv-01277, the court granted a stay as to Marquis on 2026-11-29 and ordered plaintiffs to move for preliminary approval of a class action settlement by 2026-12-28, so the substance is heading to a settlement rather than into the record."
verify:
  - "Affected count: the EP1 notes say at least 400,000 people per the Texas AG listing, and the show said 400,000 in Texas. Both follow TechCrunch's 2026-02-24 article, which credits 400,000 across the U.S. to a Texas attorney general listing [1]. TechCrunch's own 2025-12-03 article gives 400,000 as a total across Iowa, Maine, Texas, Massachusetts and New Hampshire filings [7]. The Texas figure is 354,289 Texans, per a breach tracker citing the Texas AG [8]. The AG's own listing could not be read on 2026-12-10."
  - "'Fewer than 5%': SonicWall's change log says <5% of firewalls [4], and The Register quotes SonicWall as fewer than 5 percent of its firewall installed base [6]. 'Fewer than 5% of backup files', as in the EP1 notes, is TechCrunch's wording [1]."
  - "'Every customer's backup files were stolen': SonicWall says an unauthorized party accessed backup files for all customers who have used its cloud backup service [4]. That is every cloud backup customer, not every customer, and SonicWall says accessed."
  - "The serial-number method: on air it was told as established. It is Marquis's allegation [1] [3]. SonicWall's public findings say the access used an API call and give no mechanism [5]."
  - "CIS 11.2 in the EP1 notes reads 'protecting backups', but 11.2 is Perform Automated Backups. Protecting backup data is 11.3, Protect Recovery Data, which this page uses."
lastmod: 2026-12-15
---

## What happened

Marquis Software Solutions sued SonicWall on 2026-02-23 in the U.S. District Court for the
Eastern District of Texas, case 4:26-cv-00195. [2] [3] It alleges that the ransomware attack on
its network on 2025-08-14 used credentials and MFA scratch codes taken in SonicWall's cloud backup
breach. [3] SonicWall first described that breach in September 2025 as affecting under 5% of
firewalls, and in October 2025 said backup files for every customer who had used its cloud backup
service were accessed. [4] SonicWall says a state-sponsored actor did it and names Mandiant as its
investigator, but has not published a mechanism beyond "an API call". [5] Marquis's CEO says
SonicWall gave it no non-public root cause information and that he hopes to learn more through
the litigation. [1] The case is pending: the court kept it in Texas on 2026-09-28. [2]

## Timeline

- **2025-02:** Marquis alleges SonicWall made an API code change this month that created the vulnerability. [3]
- **2025-08-14:** Ransomware attack on Marquis, per its complaint. [3]
- **2025-09-17:** SonicWall publishes its cloud backup incident notice; its change log records the scope as under 5% of firewalls. [4]
- **2025-10-08:** SonicWall says backup files for all customers who have used its cloud backup service were accessed, after its investigation with Mandiant. [4]
- **2025-11-04:** SonicWall says its investigation is complete and attributes the activity to a state-sponsored threat actor. [3] [5]
- **2025-12-03:** TechCrunch reports at least 400,000 people affected by Marquis's breach, from filings in five states. [7]
- **2026-02-23:** Marquis files suit. [2] [3]
- **2026-02-24:** TechCrunch reports the lawsuit. [1]
- **2026-09-28:** The court denies SonicWall's motion to transfer venue. [2]
- **2026-11-23:** A filing labelled "Dismiss" is docketed, Dkt. 29; its text is not public. [2]
- **2026-12-08:** The court enters an Order Governing Proceedings, Dkt. 30; its text is not public. [2]

## Confirmed

- Marquis Software Solutions, Inc. v. SonicWall Inc., No. 4:26-cv-00195-ALM, was filed in the Eastern District of Texas on 2026-02-23 and assigned to Chief Judge Amos L. Mazzant. [2] [3]
- The court denied SonicWall's motion to transfer venue on 2026-09-28. [2]
- Marquis notified banks and credit unions of a data breach after a ransomware attack, and state filings reviewed by TechCrunch put the affected count at 400,000 or more as of 2025-12-03. [7]
- Marquis says it faces more than three dozen consumer class actions, and lists 33 consolidated complaints in In re Marquis Software Solutions, Inc. Data Breach Litigation, No. 4:25-cv-01277. [3]

## Vendor-attested

- SonicWall's change log for 2025-09-17 revised its notice to give the scope as under 5% of firewalls and to describe a brute-force attack, not ransomware. [4] SonicWall's Michael Crean told The Register that "fewer than 5 percent" of its firewall installed base had preference files accessed. [6]
- SonicWall later said its investigation confirmed that an unauthorized party accessed firewall configuration backup files for all customers who have used its cloud backup service. [4]
- SonicWall says the activity was carried out by a state-sponsored threat actor, using an API call against a specific cloud environment, and is unrelated to the Akira ransomware attacks on firewalls. [5]

## Assessed

- None yet.

## Alleged

- Marquis alleges the attackers used credentials and MFA scratch codes taken from SonicWall's cloud backup breach to get past its firewall. [1] [3]
- Marquis alleges SonicWall admitted to it in November 2025 that the breach had run since a February 2025 API code change, and that a threat actor had access from at least February 2025 through September 2025. [3]
- Marquis alleges the flaw let attackers pull backup files without proper authentication by guessing predictable firewall serial numbers. [1]
- Marquis alleges SonicWall assured it in 2025 that it was not among the affected 5%. [3]
- Marquis's CEO, Satin Mirchandani, says SonicWall has not provided non-public root cause information. [1]

## Hype check

The coverage's numbers drifted. TechCrunch put 400,000 people "across the U.S." on a Texas
attorney general listing [1], when its own earlier tally was a five-state total and the Texas
figure is about 354,000. [7] [8] SonicWall's "5%" counted firewalls [4] [6], and the later scope
was every cloud backup customer. [4] What stands is that SonicWall's own estimate grew from a
small fraction to everyone who used the service, and the only detailed mechanism on the record
is in Marquis's complaint. [3] [4]

## Controls

- **CIS 15.1, 15.2, 15.4 and 15.5, Establish and Maintain an Inventory of Service Providers, a Service Provider Management Policy, Ensure Service Provider Contracts Include Security Requirements, and Assess Service Providers:** a vendor cloud that holds your firewall configuration is a service provider, and the contract is where you set what it must tell you, and when.
- **CIS 11.3, Protect Recovery Data:** a configuration backup is recovery data, and here it carried credentials and MFA scratch codes. [3]
- **CIS 3.11, Encrypt Sensitive Data at Rest:** the provider's job for what it stores, and a question for 15.5 before you hand it backups.
- **CIS 17.4, Establish and Maintain an Incident Response Process:** when the vendor's scope changes, your response restarts. Marquis says SonicWall's lookup did not flag its devices and a support representative told it it "should be fine", and that it took SonicWall's remedial steps anyway. [3]
- **Not a customer control:** CIS 16.3, Perform Root Cause Analysis on Security Vulnerabilities, is SonicWall's. The complaint is what it looks like when the customer cannot get one.
- **NIS2 / ENISA:** not mapped yet.

## On the show

- **EP1** (live stream 2026-09-08 on Lawrence Systems, upload 2026-09-11 on Streaming Security; times are from the upload, and who said what is inferred from the conversation, because the captions do not name speakers):
  - Tom framed the vendor's problem: when many SonicWalls are getting compromised, the vendor first has to rule out customer credential loss and misconfiguration (about 17 min).
  - Tom described the backup exposure as known: with a device serial number you could pull its backup, and incrementing the number got the next one (about 18 min). That is Marquis's allegation; see verify.
  - Matt mapped the unencrypted backups to CIS 3.11, and the vendor's investigation to 16.3 (about 18 to 20 min).
  - Matt summarized the complaint: Marquis, the Eastern District of Texas, February 2026, scratch codes as an MFA bypass, and the move from under 5% to everyone (about 21 min).
  - Matt cited the attorney general's 400,000 as people in the state of Texas, and Tom called litigation the only discovery process left when a vendor cannot produce a root cause (about 22 min). See verify on the count.
  - Matt put 17.4 on SonicWall's incident response, and both hosts said they are not lawyers and will watch the case (about 16, 20 and 23 to 24 min).

## Corrections

- None yet.

## Sources

1. [TechCrunch: Marquis sues firewall provider SonicWall, alleges security failings with its firewall backup led to ransomware attack](https://techcrunch.com/2026/02/24/marquis-sonicwall-lawsuit-ransomware-firewall-breach/). Published 2026-02-24, read 2026-12-10. Tier: opinion (reporting). Linked in the EP1 notes.
2. [CourtListener: Marquis Software Solutions, Inc. v. SonicWall Inc., 4:26-cv-00195](https://www.courtlistener.com/docket/72318761/marquis-software-solutions-inc-v-sonicwall-inc/). Docket read 2026-12-10. Tier: court record. Agent-added.
3. [DocumentCloud: Marquis v. SonicWall complaint, Dkt. 1](https://www.documentcloud.org/documents/27359376-marquis-sonicwall-lawsuit/). Filed 2026-02-23, read 2026-12-10. Tier: court record (allegations). Agent-added.
4. [SonicWall: MySonicWall Cloud Backup File Incident](https://www.sonicwall.com/support/notices/mysonicwall-cloud-backup-file-incident/kA1VN0000000RoD0AU). Published 2025-09-17, updated through 2025-10-28, read 2026-12-10. Tier: vendor advisory. Agent-added.
5. [SonicWall: Cloud Backup Security Incident Investigation Complete and Strengthened Cyber Resilience](https://www.sonicwall.com/blog/cloud-backup-security-incident-investigation-complete-and-strengthened-cyber-resilience). Published 2025-11-04 (date from the complaint's footnote 17; the page shows none), read 2026-12-10. Tier: vendor advisory. Agent-added.
6. [The Register: Crims bust through SonicWall to grab sensitive config data](https://www.theregister.com/2025/09/18/sonicwall_breach/). Published 2025-09-18, read 2026-12-10. Tier: opinion (reporting). Agent-added.
7. [TechCrunch: Fintech firm Marquis alerts dozens of US banks and credit unions of a data breach after ransomware attack](https://techcrunch.com/2025/12/03/fintech-firm-marquis-alerts-dozens-of-us-banks-and-credit-unions-of-a-data-breach-after-ransomware-attack/). Published 2025-12-03, read 2026-12-10. Tier: opinion (reporting). Agent-added.
8. [SecureResearch: Marquis Software Solutions data breach (November 26, 2025)](https://secureresearch.com/breaches/i/6862.html). Read 2026-12-10. Tier: opinion (aggregation of state filings). Agent-added.
