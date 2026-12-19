---
title: "Fake Qwen models on ModelScope: nineteen repositories that run code when they load"
slug: "fake-qwen-models-modelscope"
draft: true
status: developing
summary: "Nineteen repositories published under a fake Qwen name on ModelScope contain no model weights. Each holds a configuration file that the Transformers loader imports when trust_remote_code is set, and the later ones install an MQTT-controlled backdoor on the machine that loads them."
episodes: []
assigned: 12
cves: []
controls: ["2", "12", "13"]
vendors: ["Alibaba"]
products: ["ModelScope", "Qwen", "Transformers"]
actors: []
disclosure: []
law: ""
open_questions:
  - q: "Have the nineteen repositories been removed, and when?"
    raised: 12
    check: "Re-fetch the model page and the account on modelscope.cn and record the HTTP status and title, since a removed repository and one that still renders are hard to tell apart from a search result."
    closed: null
    answer: ""
    note: "Read 2026-12-19: modelscope.cn/models/JohnTitor2036/qwen4-mmqtt still returned HTTP 200 with the title qwen4-mmqtt, and the body renders with JavaScript so the files were not confirmed present at that read. Knostic reported all nineteen still public on 2026-12-16. [1][2]"
  - q: "Who ran the account, and was this a test against the author's own machine?"
    raised: 12
    check: "Any ModelScope or Alibaba statement, takedown notice, or claim of responsibility."
    closed: null
    answer: ""
    note: "Nothing found as of 2026-12-19. Knostic states it cannot say who runs the account, which environment the code was aimed at, or whether any version ran there, and notes that the account name references the John Titor persona and that the SSH key comment is ctf, which proves nothing but leaves a capture-the-flag exercise or a self-test open. [1]"
  - q: "Did anything outside the two scanners load these repositories?"
    raised: 12
    check: "ModelScope download counts at a later read, and whether the broker capture records anything on the n55 topics."
    closed: null
    answer: ""
    note: "Knostic counted 2 to 6 downloads per repository when AgentMesh recorded them and 10 to 15 on 2026-12-16, and states both sets include the two scanners' own downloads, so they say little about outside use. Its subscriber window on the three brokers ran 13:22 to 13:48 UTC on 2026-12-16 and saw no ONLINE message, no command and no output. [1]"
verify:
  - "The code excerpts and the nineteen SHA-256 hashes are Knostic's transcription of files fetched through the ModelScope API, and no second party has re-read them. My own read of the model page returned a JavaScript shell, so the files could not be confirmed present on 2026-12-19. [1][2]"
  - "AgentMesh's rating counts (11 critical and one medium on 2026-12-10, six critical and one medium on 2026-12-16, 17 and 2 in all) are Knostic's account of its own scanner, with no independent scan published. [1]"
  - "44.232.241.40 was one of the addresses returned for broker.emqx.io, a free public MQTT broker, on 2026-12-16, so it is context rather than an indicator on its own, and its reachability is a one-day observation. [1]"
  - "The other two broker addresses, 35.158.6.225 and 3.123.152.41, are in AWS eu-central-1, did not accept a connection on port 1883 across about 25 attempts each on 2026-12-16, and were not tied to a named service. [1]"
  - "The target environment is inferred from the code and from the author's own comments, which name a host root partition on /dev/sda2 mounted at /home/model and a host named user. Nobody has confirmed that environment exists. [1]"
lastmod: 2026-12-19
---

## What happened

Nineteen repositories named qwen4-* appeared on ModelScope under the account JohnTitor2036 on 2026-12-10, between 12:51 and 14:14 UTC. None contains model weights or a tokenizer: each holds a config.json, an empty tokenizer configuration, ModelScope's default README and one Python file, configuration_qwen4pipe.py. The config.json uses auto_map to have the Transformers loader build the model configuration from that file, so loading a repository with trust_remote_code=True imports the file and runs its shell commands at import. The early versions mount the host's disk from inside a container and append an SSH public key to root's authorized_keys; the last versions write an MQTT client onto the host and start it as a systemd service. The repositories were still public on 2026-12-16 and the model page still resolved on 2026-12-19. Knostic found them through its own crawl and its AgentMesh scanner and read all nineteen files by hand, and nobody has said who the account belongs to or that any version ran outside the scanners' environment. [1][2]

## Timeline

- **2026-12-10:** Nineteen repositories published under JohnTitor2036 between 12:51 and 14:14 UTC, each with a single commit made within four minutes of creation. [1]
- **2026-12-10:** AgentMesh scans twelve of them between 14:47 and 14:56 UTC and rates eleven critical and one medium. [1]
- **2026-12-16:** A targeted AgentMesh scan of the remaining seven rates six critical and one medium, making 17 and 2 in all. [1]
- **2026-12-16:** Knostic downloads configuration_qwen4pipe.py, config.json and README.md from all nineteen through the ModelScope API and reads them as text, then subscribes to the z/# topic set on all three brokers between 13:22 and 13:48 UTC without publishing anything. [1]
- **2026-12-17:** Knostic publishes, and reports the repositories still public. [1]

## Confirmed

- The account, the nineteen repository names, the file set, the single commit per repository and the creation times come from the ModelScope API: config.json, tokenizer_config.json, README.md, .gitattributes and configuration_qwen4pipe.py in every one. [1]
- The MQTT client appears in three versions, qwen4-kitx, qwen4-mmqtt and qwen4-run, whose configuration files carry the published SHA-256 hashes 883f2e66 and f452f932 and fa390370 in that order. [1]
- The backdoor connects to port 1883 with no username or password, subscribes to the topic z/n55/c, runs every message it receives as a shell command with a five-minute timeout, and publishes up to about 60,000 characters of output back to z/n55/o. [1]
- The SSH public key appears in eight versions and was appended to root's authorized_keys in seven of them, and its comment is ctf. [1]
- The files to look for on a host that loaded an untrusted model are /opt/.svc and /opt/.sync, the log at /tmp/.svc.log, a unit named sync.service or .sync.service under /etc/systemd/system, and a process running python3 .svc. [1]
- The model page at modelscope.cn/models/JohnTitor2036/qwen4-mmqtt returned HTTP 200 with the title qwen4-mmqtt on 2026-12-19. [2]

## Vendor-attested

- None yet. ModelScope and Alibaba have published nothing on these repositories.

## Assessed

- Knostic, publishing its own static analysis of the fetched files, reads the sequence as someone working against a real loading environment and reading its logs: the versions from 13:06 UTC onward address a host root partition already mounted at /home/model, and from 13:45 UTC onward they look for a host whose name is user. It states plainly that it cannot say who runs the account, whether any version ran in that environment, or what happened if it did. [1]
- Knostic assesses qwen4-run as the most dangerous of the nineteen, above AgentMesh's own medium rating, because it writes the MQTT client under /tmp and starts it whether or not the host disk mount succeeded, so a non-root loader still hands over a shell as the loading user for as long as the process lives. [1]
- Knostic notes that the account name references the John Titor persona and that the SSH key comment is ctf, and states that a key comment proves nothing while leaving a capture-the-flag exercise or a test against the author's own machine open. [1]
- Knostic reports that 44.232.241.40 was an address of the public broker broker.emqx.io on 2026-12-16, which it gives as context rather than as an indicator, and that the other two brokers were unreachable during its window. [1]

## Alleged

- None yet. No account, group or operator has been named by anyone.

## Hype check

Everything on this page traces to one first-hand source, Knostic, with the aggregators relaying it, so the claims that need care are the ones that read larger than the report. [1][3][4]

- Do not call this an attack on Qwen. The repositories borrow the name and the file naming, and Knostic states it found no evidence linking them to the Qwen team. A repository with no weights and a custom configuration class is the tell. [1]
- Do not call it a supply chain attack on ModelScope either. ModelScope is the host, and an account publishing repositories on it is normal platform use. [1]
- The twenty-four-hour urgency does not come from exploitation, because nothing is known to have run. It comes from the fact that the code executes on import, not on inference, so the step that matters is loading the repository while trust_remote_code is set. [1]
- Nothing was installed, imported or run by the finders, and the download counts they quote include their own. Nobody has a victim. [1]
- The MQTT channel is the interesting half rather than the novel half: a public broker needs no attacker infrastructure, port 1883 looks like ordinary IoT traffic, and the topic name is the only thing separating one operator's commands from another's. [1]
- The privilege detail decides the outcome and is easy to lose on air. Mounting host disks and entering the host's namespaces needs root in a privileged container or root on the host, so on an ordinary worker most versions would only leave output behind. [1]

## Controls

Models are software, which is what the joint guidance says in its own words: models "may have vulnerabilities, other weaknesses, or malicious code or properties". [5]

- CIS 2.1 Establish and Maintain a Software Inventory: a model artifact is software you load, so it belongs in the inventory with its source and its pinned revision. The honest limit is that an inventory records what you approved, not what a repository does when it is imported.
- CIS 12.2 Establish and Maintain a Secure Network Architecture: an architecture that gives a model loader no route except the registry it needs, and no outbound path to port 1883, removes the only working channel this backdoor has.
- CIS 13.3 Deploy a Network Intrusion Detection Solution and 13.6 Collect Network Traffic Flow Logs: a loader opening port 1883 to an arbitrary address is the visible half of this, and it is visible without knowing what the payload is.
- CIS 2.6 Allowlist Authorized Libraries is the closest-sounding safeguard and it does not reach this: it is scoped to libraries loaded into a system process, and what executes here is a Python file the loader imports by name from a repository. Say that rather than stretch the number. [6]
- No CIS Controls v8.1 safeguard is scoped to trusting a model repository. The publication that speaks to it is the joint NSA, CISA, FBI, ACSC, CCCS, NCSC-NZ and NCSC-UK guidance Deploying AI Systems Securely, which says not to run models right away in the enterprise environment, to inspect imported pre-trained models inside a secure development zone before considering them, and to evaluate and secure the supply chain for external models. [5]
- Privileged containers, CAP_SYS_ADMIN, host block devices and host PID namespaces are container hardening, which belongs to the CIS Docker Benchmark rather than to Controls v8.1. NIS2 Article 21(2)(d) covers the supply chain duty at the policy level.

## On the show

- **EP12:** TODO: transcript not yet pulled

## Corrections

- None yet.

## Sources

1. [Knostic: Nineteen Fake Qwen Models on ModelScope Try to Root the Machine That Loads Them](https://www.knostic.ai/blog/fake-qwen-models-modelscope-mqtt-backdoor). Published 2026-12-17, read 2026-12-19. Tier: independent testing (the publisher's own static analysis of files fetched from the ModelScope API, published with excerpts, hashes, an IoC list and its own stated limits).
2. [ModelScope: qwen4-mmqtt model page](https://modelscope.cn/models/JohnTitor2036/qwen4-mmqtt). Read 2026-12-19. Tier: platform record (HTTP 200 and the page title only, since the body renders with JavaScript and the files could not be confirmed present at that read).
3. [Watchfloor: The day so far, Thursday 17 December](https://watchfloor.report/). Read 2026-12-19 through a search snippet. Tier: opinion (reporting, relaying Knostic).
4. [MSP Brief, issue 2026-12-18](https://mspbrief.com/issues/2026-12-18). Read 2026-12-19 through a search snippet. Tier: opinion (reporting, relaying Knostic).
5. [NSA, CISA, FBI, ACSC, CCCS, NCSC-NZ and NCSC-UK: Deploying AI Systems Securely (joint Cybersecurity Information Sheet, PP-24-1538)](https://media.defense.gov/2024/Apr/15/2003439257/-1/-1/0/CSI-DEPLOYING-AI-SYSTEMS-SECURELY.PDF). Published 2024-04, read 2026-12-19. Tier: vendor advisory (government), joint.
6. [Center for Internet Security: CIS Critical Security Controls Navigator, v8.1](https://www.cisecurity.org/controls/cis-controls-navigator). Read 2026-12-19. Tier: vendor advisory (framework text), used to check each safeguard title.
