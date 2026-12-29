---
title: "1Password backend intrusion: a stolen GitHub token, a poisoned pipeline, and an AI-assisted operator"
slug: 1password-backend-intrusion
draft: false
status: developing
summary: "A fraudulent job interview led to a stolen GitHub token, and with it a threat actor pushed code that deployed to a 1Password production backend and downloaded customer account records. Vault data was not taken, and the vendor has now published the root cause, the pipeline gaps and the fixes."
episodes: [10]
assigned: 12
cves: []
controls: ["5", "6", "8", "16"]
vendors: ["1Password"]
products: ["1Password.com (US environment)", "GitHub Actions", "GitHub CLI OAuth tokens", "1Password CLI on Linux", "SRP"]
actors: []
disclosure: []
law: ""
open_questions:
  - q: "What was the root cause of the GitHub compromise?"
    raised: 11
    check: "Closed by the 2026-12-17 posts [1] [2]."
    closed: 12
    answer: "A fraudulent LinkedIn recruiter and a live coding challenge on a personal computer delivered malicious code, and the threat actor used an established SSH connection to pivot from that personal device to the developer's Linux work device, which ran only partial security tooling, and took the GitHub CLI OAuth token [1] [2]."
    note: ""
  - q: "Has an independent party checked the claim that vault data was not taken?"
    raised: 11
    check: "Any CrowdStrike statement, and whether 1Password publishes the validation outcome [1] [2]."
    closed: null
    answer: ""
    note: "CrowdStrike was engaged to validate the investigation, containment and remediation, and 1Password says the work is ongoing and that nothing found so far contradicts the report. No CrowdStrike statement has been published as of 2026-12-17."
  - q: "How many customers were affected, and who was notified?"
    raised: 11
    check: "The posts, the Trust Center, and any state breach notification [1] [2] [4]."
    closed: null
    answer: ""
    note: "Still no count. 1Password says not all user records were downloaded and that notices went to every customer whose data was included [1]."
  - q: "Does the AI-assistance assessment hold up, and has anyone attributed the actor?"
    raised: 12
    check: "The threat profile section and any later attribution [2]."
    closed: null
    answer: ""
    note: "1Password lists descriptive per-task user agents, OpenCode user agents, seconds-fast credential use and verbose commit messages as signs of AI assistance, and calls it an assessment rather than attribution. Nobody is named [2]."
  - q: "Secret scanning detected the first AWS key and it was not rotated. What changed so scan findings become actions?"
    raised: 12
    check: "The remediation list and any process change the vendor publishes [2]."
    closed: null
    answer: ""
    note: "The vendor states the key was detected but not rotated, and that it had very limited permissions. The posts do not describe a change to how scan findings are triaged [2]."
verify:
  - "The vault-safety claim rests on 1Password's architecture plus its own log review. The architecture is documented and the log review is the vendor's. Say both parts."
  - "The AI-assistance findings are an assessment, not attribution. Descriptive user agents are also what a careful human operator would choose for evasion, and 1Password says so itself."
  - "Do not merge this with the Hunt.io report of 2026-11-18, where endpoint malware cracked master passwords on two victims. Different incident, different cause."
  - "Data-taken wording matters: profile and contact details, internal identifiers, user metadata, SRP verifiers and parameters, public keys, the non-secret format and identifier at the start of a Secret Key, some invitation and recovery tokens, file-reference metadata, and private source code [1]."
lastmod: 2026-12-17
---

## What happened

In November 2026 a threat actor stole a developer's GitHub CLI OAuth token, used it to clone
1Password's private repositories, and then pushed a commit and tagged it as a release, which
the deployment pipeline built and shipped to a production backend service. The malicious
version ran for 24 minutes before responders rolled it back and suspended the continuous
delivery system. [1] [2] The code used the service's own database credentials to dump rows
from two tables, staged them into the customer file-attachments bucket under made-up account
IDs, and served them through an existing API route as signed download links, which the
attacker polled from a single IP. [2] 1Password's assessment is that vault data, the items in
it and the keys that protect it were not taken, because the server never holds the account
password or the Secret Key. [1] [2] The last evidence of an access attempt was 2026-11-26. [2]
The vendor published the root cause and remediation and a technical analysis on 2026-12-17,
and engaged CrowdStrike to validate its investigation, containment and remediation. [1] [2]

## Timeline

All times UTC, from the vendor's technical analysis. [2]

- **Early November:** a recruiter approaches a 1Password developer on LinkedIn about a backend role at a large European fintech. [2]
- **2026-11-14:** the developer downloads a repository onto a personal computer and completes a live coding challenge. The download includes the threat actor's code. [2]
- **2026-11-14 to 2026-11-17:** the threat actor pivots over an established SSH connection from the personal computer to the developer's Linux work device, which runs only partial security tooling, and steals the GitHub CLI OAuth token. [2]
- **2026-11-17 20:35:39:** first use of the stolen token, from 45.155.39.82, with the user agent `credential-audit/1.0`. [2]
- **2026-11-17 20:43:32:** first repositories cloned, less than nine minutes after initial access. A second round follows on 2026-11-19 09:55:40. [2]
- **2026-11-19 04:23:14:** a hard-coded AWS service account key found in a cloned repository is tested. It could list file names in one non-production bucket and nothing else. [2]
- **2026-11-19 12:31:33:** broad REST API survey under `repository-audit-readonly`, then secret names and rulesets under `dump-assessment`, building a target list and reading protections first to avoid failures in the logs. [2]
- **2026-11-19 13:40:28:** first workflow overwritten on a new unprotected branch and run, with secrets printed into the job log in an encoded form that masking did not catch. [2]
- **2026-11-19 13:40:41:** first malicious tag pushed, `release/2026.11.19.dump-git`, authored by `dump-bot <dump-bot@localhost>`. Security note in the commit: the workflow had been rewritten to strip tests. [2]
- **2026-11-19 13:46:49:** the third build deploys to production, five pushes and three successful deployments in 21 minutes. [2]
- **2026-11-19 13:46:50 to 13:53:** export files written to storage and the first ones downloaded through the CDN. [2]
- **2026-11-19 14:11:** service rolled back, 24 minutes after the malicious version went live, 4 of those minutes being CDN propagation. [2]
- **2026-11-19 14:17 to 15:43:** failed re-deploy attempts in three repositories, a pivot to GitHub App private keys taken from workflow logs, and 11 attempts in under two minutes to unsuspend one of the apps. [2]
- **2026-11-20 to 2026-11-26:** credential replay against rotated and blocked credentials, probes of the removed route including `%256c` encoded variants, and polling with user agents such as `offline-dump-downloader`. [2]
- **2026-11-26 13:58:41:** last evidence of an access attempt, with the user agent `OpenCode-User/1.0`. [2]

## Confirmed

- Private repositories were cloned, a commit was tagged as a release, and the pipeline deployed it to a production backend service. The vendor publishes the tag name, the author string and the workflow rewrite. [2]
- The malicious code exported rows from two tables and served them as signed links through an existing API route, and the attacker downloaded them through the CDN rather than from storage directly. [2]
- The rollback took 24 minutes, and the continuous delivery system was suspended afterwards, which is why the later re-release attempts did not reach production. [2]
- Vault data was not taken, per the vendor's review of access logs, threat actor activity and the malicious code. [1] [2]
- The stolen token was usable on its own from any network once copied, and the deployment gap was in tag protection: write permission to contribute also allows tag creation, and the attacker's tag matched the repository's release pattern. [2]
- Repository-level secrets were available to workflows running on any branch, and branch protection covered only `main` and release branches. [2]
- The GitHub CLI OAuth token was replaced by a revoked token and the compromised GitHub account was disabled; the last unauthorised access attempt was 2026-11-26. [1] [2]

## Vendor-attested

- The data taken: profile and contact details, internal identifiers and account metadata, user metadata, SRP verifiers and parameters, public keys, the non-secret format and identifier at the start of a Secret Key, verification tokens used in some invitation and recovery emails, file-reference metadata, and private source code. [1]
- Not all user records were downloaded, notices were sent to every customer whose data was included, and the incident was confined to the US environment because regions run on separate infrastructure. [1]
- The architectural argument: vault contents are encrypted with a key derived from the Account Password and a device-generated Secret Key, servers never hold either, and the SRP verifier is non-reversible, so possessing it does not allow sign-in or vault access. [1]
- On verification tokens: the token alone cannot complete recovery or provisioning, a confirmation code sent to the email address is also required, and there is no evidence of attempts to guess or abuse those flows. [1]
- Remediation as published: inbound remote access to corporate devices blocked with a technical control, Linux devices restricted to those running the full security stack with internal Linux corporate devices being deprecated, all credentials rotated or revoked, release tags restricted to approved release automation, pull-request approval required before merge and tag, publishing credentials issued per job and scoped to reviewed code, old broad CI roles deleted, long-lived release tokens moved into protected environments, new detections for changes to rules and environments and for secrets in repositories, and confirmation codes moved from six numeric digits to 10 alphanumeric characters. [1] [2]
- Two process admissions worth quoting: the first AWS key was detected by secret scanning but not rotated, and the deployment workflows were adapted when the organisation migrated from a self-hosted GitLab instance to GitHub, a migration finished in mid-2026, which is where the tag-protection variation came from. [2]

## Assessed

- 1Password assesses the activity as AI-assisted, based on descriptive per-task user agents (`credential-audit/1.0`, `repo-inventory/1.0`, `dump-assessment`, `offline-dump-downloader`), OpenCode user agents on sign-in attempts and web fetches, seconds-fast credential use and failure recovery, verbose commit messages, and almost all activity from one IP. It presents this as an assessment, not attribution, and names nobody. [2]
- The same assessment notes the counter-reading implicitly: descriptive user agents are also what a human operator choosing to evade would use. Treat the AI claim as a plausible reading of behaviour, not a finding. [2]
- CrowdStrike was engaged to validate the investigation, containment and remediation, and the vendor says nothing found so far contradicts the report and that it will update if that changes. No CrowdStrike statement has been published. [1]

## Alleged

- Nobody is named. No group, individual or state is attributed, and nobody has claimed the activity. The fraudulent-recruiter pattern is well documented across the industry but this incident has no public attribution. [1] [2]

## Hype check

The strong version of this story holds and the vendor published enough to support it: a live
production service ran attacker code, it exported customer records, and the whole chain is
documented with timestamps, user agents and API calls. [1] [2] Four things to keep precise.
First, the vault claim is two claims: the architecture is documented and checkable, and
"vaults were not taken" is the vendor's log review, which a third party has not yet validated.
[1] [2] Second, the AI-assistance finding is an assessment and the vendor says so. [2] Third,
this is not the same incident as the Hunt.io report of 2026-11-18 about endpoint malware that
cracked master passwords on two victims, and merging them produces a false claim about the
product. Fourth, the loot is a phishing list plus tokens and metadata, which is the part the
audience will act on: the vendor says no customer action is required, so anyone telling staff
to rotate their 1Password password or re-enter a Secret Key is a phisher. [1]

## Controls

CIS Controls v8.1 barely reaches build pipelines, so the honest mapping names documents rather
than only numbers.

- **CIS Software Supply Chain Security Guide (CIS, with Aqua Security):** least privilege per pipeline phase, restricted build-environment access, single-responsibility pipelines and pipeline integrity. Every failure here lands in that document: a token that worked from anywhere, a tag that could point at an unreviewed commit, and repository secrets readable by any branch's workflow. [2]
- **NSA and CISA, Defending CI/CD Environments:** secrets handling inside the pipeline, runner hardening and isolation, and log review. The secrets reached the job log in an encoded form that masking did not catch, which is the pipeline-specific version of "your detection has to include your build system". [2]
- **OWASP CI/CD Security Cheat Sheet:** per-pipeline credential scoping and short-lived credentials over static ones, which is what the fix (per-job publishing credentials limited to reviewed code) implements. [2]
- **CIS 5 (Account Management) and 6 (Access Control Management):** the severs here are credential scope and revocation at speed, including the finding that disabling classic personal access tokens in favour of fine-grained tokens in 2026 is what made one tested token useless. Control 6.8, role-based access control, is the one to go check against your own CI roles. [2]
- **CIS 8 (Audit Log Management):** the detection question. The intrusion was visible in GitHub audit logs and API calls with distinctive user agents, and the tag was pushed by `dump-bot <dump-bot@localhost>`, which is the kind of thing an alert should catch. Read 8.11 with your own build logs in mind. [2]
- **CIS 16 (Application Software Security), including 16.1 and 16.11:** 16.1 applies to the change-approval discipline that the tag gap bypassed, and 16.11 to the components you pull in. The honest limit is that Control 16 is scoped to your own software life cycle and would not have caught a trust boundary drawn at merge time while deployment workflows pointed somewhere else. [1] [2]
- **NIS2 / ENISA:** Article 21(2)(d) and (e) for supply chain and acquisition, and Article 23 for the reporting clock. Not fully mapped yet.

## On the show

- **EP10:** the first disclosure on 2026-11-25, framed as the guest list rather than the vaults.
- **EP12:** the root cause and remediation, closing the open loop on how the GitHub account was taken and what the pipeline gaps were.

## Corrections

- None yet.

## Sources

1. [1Password: November 2026 security incident: Root cause and remediation](https://1password.com/blog/security-incident-root-cause-remediation-nov-2026). Published 2026-12-17, read 2026-12-17. Tier: vendor advisory.
2. [1Password: Technical analysis of the November 2026 security incident](https://1password.com/blog/security-incident-technical-analysis-nov-2026). Published 2026-12-17, read 2026-12-17. Tier: vendor research, first-hand.
3. [1Password: Update on a security incident involving 1Password's backend systems](https://1password.com/blog/update-on-nov-2026-security-incident). Published 2026-11-25, read 2026-12-17. Tier: vendor advisory.
4. [1Password Trust Center](https://trust.1password.io/). Read 2026-12-17. Tier: vendor advisory.
5. [1Password support: how the Secret Key protects your data](https://support.1password.com/secret-key-security/). Read 2026-12-17. Tier: vendor documentation, cited for the architectural claim.
