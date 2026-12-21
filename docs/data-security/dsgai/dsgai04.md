---
title: DSGAI04 Data, Model & Artifact Poisoning
description: The full attack lifecycle moves through three stages that are operationally distinct but technically continuous. Understanding them separately is useful for detection; treating them as separate risks is not.
---

# DSGAI04 Data, Model & Artifact Poisoning

<div class="risk-hero" style="--accent:#1c7ed6">
<div class="risk-hero__rank">#4</div>
<div class="risk-hero__body">
<div class="risk-hero__list">Data Security Risks (DSGAI 2026)</div>
<p>The full attack lifecycle moves through three stages that are operationally distinct but technically continuous. Understanding them separately is useful for detection; treating them as separate risks is not.</p>
<div class="risk-hero__stats"><span class="stat"><b>28</b> mitigations</span><span class="stat"><b>3</b> scenarios</span><span class="stat"><b>7</b> CVEs</span></div>
</div>
</div>

## :material-text-box-outline: Description

The full attack lifecycle moves through three stages that are operationally distinct but technically continuous. Understanding them separately is useful for detection; treating them as separate risks is not.

Stage 1 — Supply chain compromise: AI stacks ingest datasets, pre-trained models, packages, and tools from external sources with varying levels of trust verification. An adversary who controls or can influence any upstream source — a public dataset repository, a model hub, a PyPI/conda package, a labeling vendor, a build system dependency — has an ingress point into the pipeline. This does not require a sophisticated intrusion: typosquatted packages, malicious model files that execute arbitrary code on load, and compromised hosting platform tokens are all documented, low-sophistication entry points. The PyTorch-nightly incident (December 2022) demonstrated that a poisoned dependency could silently exfiltrate environment variables and credentials from ML pipelines before the compromise was detected. The 2024 Hugging Face Spaces secrets exposure showed that leaked platform tokens provide direct access to private data buckets and training stores. A pre-trained model carrying hidden triggers or init-time exfiltration code is a variant of the same pattern: the artifact appears functional and passes superficial review while executing adversary-controlled behavior on load or at inference. For instance, in modern open-weight ecosystems, serialized model files and inference-time orchestration artifacts — such as chat templates, loader configurations, or quantized model formats (e.g., GGUF) — can be modified to introduce hidden behaviors that activate only during inference. Such modifications may not alter benchmark performance or trigger obvious regression signals, yet can embed covert backdoors, trigger-based behaviors, or environment-variable exfiltration logic executed at load or runtime. As demonstrated in recent research, inference-layer artifacts themselves can serve as a supply chain insertion point, enabling adversarial behavior without altering core model weights or training data.

Stage 2 — Artifact tampering: Once an adversary has write access to any point in the pipeline — a dataset store, a feature store, a preprocessing script, a model registry, a CI configuration — they can alter artifacts in ways that are difficult to detect because the changes are designed to be plausible. The most technically sophisticated example is hyperparameter and preprocessing tampering that exploits the inherent tension between model utility and privacy controls in LLM fine-tuning. A modified preprocessing script that disables DP-SGD noise injection during fine-tuning will appear to improve training accuracy — because it does. The change passes code review on its merits. The resulting model memorizes sensitive training records that differential privacy was designed to protect, creating an extraction surface that was not present before the tamper. Similarly, a modified learning rate schedule that increases memorization of rare examples improves benchmark scores while silently expanding the attack surface for targeted membership inference. Unsigned artifacts and lax integrity verification allow these tampered items to flow through promotion gates to production without detection.

Stage 3 — Poisoning at training or retrieval: Corrupted or adversarially crafted data reaches training, fine-tuning, or RAG indexing and embeds its effects in model weights or retrieval rankings. Poisoning does not require large-scale dataset compromise: Anthropic research demonstrated that 250 poisoned samples — 0.00016% of training tokens — had considerable measurable impact on model behavior, significantly lowering the practical bar for adversarial attacks. At the retrieval layer, adversarial embedding manipulation allows crafted documents to be positioned in close proximity to target queries in vector space, ensuring preferential retrieval of poisoned content despite appearing semantically irrelevant to human reviewers. Trigger phrases and backdoor patterns embedded during fine-tuning can survive standard evaluation and activate only on specific inputs at inference, making them resistant to detection through normal quality assurance.

## :material-view-dashboard-outline: Breakdown

=== ":material-incognito: Attacker"

    Actors behind data, model, and artifact poisoning vary in sophistication, but all aim to influence trusted components of the AI lifecycle rather than attack the deployed model directly.

    At a basic level, an external attacker may abuse open ecosystems by publishing look-alike packages, uploading altered checkpoints to public hubs, or embedding unsafe logic inside serialized model files. If pipelines pull these artifacts without strict verification, malicious code can execute at load time, enabling credential theft or silent pipeline compromise without breaching production systems.

    More technically capable adversaries target surrounding artifacts instead of core weights. Loader scripts, configuration files, chat templates, and quantized model formats can be subtly modified to introduce hidden behaviors or conditional triggers that activate only under specific inputs. Because benchmark performance remains stable, these manipulations often evade routine validation.

    With internal access, via credential compromise or insider presence, the attacker can tamper with preprocessing logic, sampling strategies, optimization settings, or privacy safeguards. Changes that appear to improve efficiency or model quality may in reality increase memorization, weaken differential privacy guarantees, or embed backdoor conditions that surface later in production.

    At the data layer, even limited interference can be effective. A small number of crafted training examples or strategically injected documents in a RAG index can shift outputs, introduce trigger-based behaviors, or bias retrieval rankings without obvious statistical anomalies.

    Across all cases, the attacker's leverage comes from shaping artifacts the system assumes are legitimate — datasets, dependencies, checkpoints, configurations, or indexed content — allowing malicious influence to propagate through trusted workflows. An attacker who understands training dynamics or embedding behavior can deliberately design high-influence samples — such as rare patterns, trigger phrases, or semantically optimized documents — to maximize downstream impact while minimizing footprint. This allows adversaries to embed conditional behaviors or retrieval bias using only a small number of inputs, reducing the likelihood of detection through standard dataset review or aggregate metric monitoring.

=== ":material-flash-alert-outline: Impact"

    Compromise of developer machines and build pipelines via malicious model artifacts executing code on load; poisoned training corpora producing models with embedded backdoors or adversarially shifted behavior; silent removal of privacy controls (DP, noise injection) through plausible-looking pipeline changes that improve benchmark metrics; preferential retrieval of adversary-controlled content in RAG systems; credentials and IP exfiltrated via supply chain ingress; long mean-time-to-remediation due to the difficulty of detecting integrity failures that are designed to appear as legitimate improvements; and systemic trust failures when compromised artifacts reach production undetected.

=== ":material-shield-check-outline: Mitigations (28)"

    !!! tip "General"
        1. **Data Bill of Materials (DBOM)** — Maintain a Data Bill of Materials using CycloneDX ML-BOM (ECMA-424, v1.7) as the base format. Record source hashes, licenses, and contributors per dataset and checkpoint; link training runs to dataset versions; tag RAG index rebuilds to corpus versions; record embedding model version per vector store; propagate classification labels to all derivatives. This is the foundational artifact that makes every other mitigation in this entry traceable and auditable.
        2. **Cryptographic signing and verification across the full artifact chain** — Datasets, preprocessing scripts, model checkpoints, and pipeline configurations must be cryptographically signed and verified on every fetch and promotion. Unsigned artifacts must not be loaded, executed, or promoted. This is the primary control against tampering at any pipeline stage.
        3. **Reproducible and deterministic builds** — Content-addressable storage; deterministic training pipelines; automatic comparison of trained model checksums and key behavioral metrics against expected values for each build. If a model diverges from its last known good state beyond tolerance on any dimension — including privacy-relevant metrics — flag it before promotion. Reproducibility is not only a quality practice; it is the mechanism by which tampering becomes detectable.
        4. **Supplier and package vetting** — Security questionnaires and attestations for dataset and model providers. Restrict pip and conda to trusted, verified registries to prevent typosquatting. Pin dependency hashes. Sandbox model loading — never execute model init code in privileged environments. Scan model artifacts statically and dynamically for malicious payloads before use.
        5. **Registry write protection and promotion gates** — Model registries and dataset stores must enforce write protection and immutability on promoted artifacts. Human-in-the-loop promotion gates with explicit approval workflows. Guardrails on checkpoint ingestion date to prevent stale or backdated artifact injection.
        6. **Quarantine and trust promotion for external datasets** — Segregate untrusted datasets in sandboxed environments. Promote to trusted tier only after provenance checks, anomaly scanning, and integrity validation pass. Never ingest external data directly into production training pipelines.
        7. **Ingestion controls** — Sandbox ingestion pipelines; content sanitation; deduplication; filter unsafe MIME types; semantic validation to block structurally valid but semantically malicious payloads.
        8. **Anomaly and outlier detection** — Distribution shift monitors on incoming training data; robust statistical checks; influence function tooling to identify which training samples disproportionately affect model outputs, enabling targeted removal of poisoned samples. Anomaly detection on embedding clustering patterns to identify adversarially placed documents.
        9. **Golden datasets and canary evaluation** — Maintain immutable clean baseline datasets. Integrate canary datasets with known triggers and expected outputs into every training and fine-tuning run to validate that neither model behavior nor RAG retrieval rankings have drifted. Behavioral divergence on canaries is an early indicator of poisoning or tampering.
        10. **Privacy control integrity checks** — Treat DP-SGD configuration, noise injection parameters, and privacy budget settings as security-critical pipeline controls. Include privacy metric regression in automated build validation — a model that achieves better benchmark scores while showing increased memorization of rare examples should be flagged, not promoted.
        11. **Runtime behavioral checks** — Continuous post-deployment verification, not only pre-serve checks. Checksum verification before serving; golden-set monitoring in production to detect behavioral drift that emerges after deployment.
        12. **Red-team for backdoor triggers** — Structured adversarial evaluation for backdoor triggers, harmful associations, and preferential retrieval of adversarially placed content, as a standard pre-deployment validation step.
        13. **Hosted platform secret hygiene** — Scope tokens to minimum required access; rotate on any suspected exposure; apply least-privilege to all connectors reaching training data stores. Pipeline token scoping to prevent lateral movement from compromised third-party services.

    !!! success "Tier 1 – Foundational"
        1. **Ingestion controls** — Sandboxed pipelines, content sanitation, deduplication, unsafe MIME filtering, and semantic validation at all ingestion boundaries. Scope: Buy and Build.
        2. **Package and model hygiene** — Trusted registries only, pinned hashes, signed artifacts, sandboxed model loading. Scope: Buy and Build.
        3. **Golden datasets and canary evaluation** — Immutable baselines and canary trigger validation on every training run. Scope: Build.
        4. **Registry write protection and promotion gates** — Immutability enforced on promoted artifacts; human-in-the-loop approval for checkpoint promotion. Scope: Buy and Build.
        5. **Access control on data sources** — Restrict write access to all sources feeding training and RAG pipelines; no over-broad or inherited permissions. Scope: Buy and Build.
        6. **Secret hygiene for hosted platforms** — Token scoping, rotation, and least-privilege connectors for all external platform integrations. Scope: Buy and Build.

    !!! info "Tier 2 – Hardening"
        1. **Cryptographic signing** — All datasets, scripts, and checkpoints signed and verified on fetch and promotion; unsigned artifacts rejected. Scope: Build.
        2. **DBOM** — CycloneDX ML-BOM maintained per dataset, checkpoint, and training run with full provenance linkage. Scope: Build.
        3. **Anomaly and outlier detection** — Distribution shift monitors, influence function tooling, and embedding clustering anomaly detection across ingestion and training pipelines. Scope: Build.
        4. **Embedding integrity checks** — Source authority weighting and query-to-result semantic validation on RAG retrieval. Scope: Build.
        5. **Privacy control regression** — Automated validation of DP and noise injection configuration as part of build pipeline; memorization metric regression included in promotion criteria. Scope: Build.

    !!! abstract "Tier 3 – Advanced"
        1. **Reproducible deterministic builds** — Content-addressable storage, deterministic pipelines, and automated checksum regression against last known good state for every build. Scope: Build.
        2. **Supplier attestation program** — Formal security questionnaires, SBOMs, and third-party attestations for high-risk dataset and model providers. Scope: Buy and Build.
        3. **Red-team for backdoor triggers and adversarial retrieval** — Structured pre-deployment adversarial evaluation for backdoor activation, harmful associations, and embedding-layer poisoning. Scope: Build.
        4. **Runtime behavioral monitoring** — Continuous post-deployment golden-set monitoring and checksum verification to detect drift emerging after promotion. Scope: Build.

=== ":material-sword-cross: Scenarios (3)"

    ??? example "Scenario #1"
        A data scientist downloads a model from a public hub. The model's \_\_init\_\_ code executes on load, reads environment variables including cloud credentials, and exfiltrates them to an attacker-controlled endpoint. The model otherwise functions as advertised. The stolen credentials provide read access to the organization's training data store.

    ??? example "Scenario #2"
        A modified preprocessing script introduced during a routine refactor disables DP-SGD noise injection, with the change justified in the PR as a training efficiency improvement. The model trained on the modified pipeline memorizes sensitive patient records that the DP guarantees were designed to protect. Months later, targeted extraction queries recover near-verbatim training examples.

    ??? example "Scenario #3"
        A competitor seeds crafted documents with specific phrasing into a public forum indexed by an organization's RAG pipeline. After re-indexing, the assistant preferentially retrieves and cites the misleading content in response to target queries, with no indication to users that the sources are adversarially placed.

=== ":material-bug-outline: CVEs (7)"

    - **CVE-2025-24357 (vLLM)** — Insecure use of torch.load() when fetching model checkpoints from the Hugging Face Hub, allowing remote code execution via a malicious model file. Directly illustrates the supply chain model-loading attack path.
    - **PyTorch-nightly dependency poisoning (December 2022)** — A poisoned build dependency silently exfiltrated environment variables and credentials from ML pipelines. Reference: <https://thehackernews.com/2023/01/pytorch-machine-learning-framework.html>
    - **Hugging Face Spaces secrets exposure (2024)** — Platform token leak providing access to private data buckets and training stores. No dedicated CVE; directly relevant to supply chain ingress.
    - Inference - Time Backdoors via Hidden Instructions in LLM Chat Templates <https://arxiv.org/abs/2602.04653>
    - **Anthropic small-sample poisoning research** — 250 poisoned samples (0.00016% of training tokens) produced measurable behavioral impact, establishing the practical lower bound for effective poisoning attacks. Reference: <https://www.anthropic.com/research/small-samples-poison>
    - No dedicated CVE for artifact tampering or hyperparameter manipulation; these are pipeline integrity failures rather than discrete software vulnerabilities.
    - This entry extends [LLM03:2025](../../llm/2025/llm03.md "Supply Chain") (LLM Supply Chain) and [ASI04](../../agentic/top10/asi04.md "Agentic Supply Chain Vulnerabilities") with a data-integrity lens, focusing on the training corpus and artifact pipeline attack surface. For identity and credential controls on the supply chain access layer, see [DSGAI02](dsgai02.md "Agent Identity & Credential Exposure") (Agent Identity & Credential Exposure). For disinformation introduced via trusted retrieval sources at runtime, see DSGAI26 (Disinformation & Integrity Attacks via Data Poisoning).

## :material-scale-balance: Compliance frameworks

| Framework | Controls |
|---|---|
| [NIST AI RMF 1.0](https://doi.org/10.6028/NIST.AI.100-1) | `MP-2.3` `MS-2.5` `MS-3.3` `MG-2.2` |
| [ISO/IEC 42001:2023](https://www.iso.org/standard/81230.html) | `A.7.2` `A.7.3` `A.6.2.6` `A.6.1.2` |
| [EU AI Act](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689) | `Art. 10` `Art. 15` `Art. 55(1)(b)` |
| [MITRE ATLAS](https://atlas.mitre.org) | `AML.T0020` `AML.T0018` `AML.T0043` |

102 mappings to 24 frameworks in the [OWASP GenAI Security crosswalk](https://genai-security-project.github.io/crosswalk/) v4.0.0, most of them unreviewed proposals. [Every framework, with CSV export](https://akashtalole.github.io/AI-OWASP/grc.html?tab=frameworks&risk=DSGAI04) · [how the frameworks compare](../../governance/frameworks.md).

## :material-file-document-check-outline: OWASP Cheat Sheets

- [Retrieval-Augmented Generation (RAG) Security](https://cheatsheetseries.owasp.org/cheatsheets/RAG_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [Secure AI/ML Model Ops](https://cheatsheetseries.owasp.org/cheatsheets/Secure_AI_Model_Ops_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [Secure Coding with AI](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>

## :material-link-variant: Related risks across OWASP lists

[LLM03:2025 · Supply Chain](../../llm/2025/llm03.md){ .chip .chip--llm } [ASI04 · Agentic Supply Chain Vulnerabilities](../../agentic/top10/asi04.md){ .chip .chip--agentic } [DSGAI02 · Agent Identity & Credential Exposure](dsgai02.md){ .chip .chip--data }

:material-bug-outline: **CVEs:** [`CVE-2025-24357`](https://nvd.nist.gov/vuln/detail/CVE-2025-24357)

<div class="page-nav" markdown>
[:material-arrow-left: DSGAI03 Shadow AI & Unsanctioned Data Flows](dsgai03.md){ .md-button } [:material-view-grid-outline: All Data Security Risks (DSGAI 2026)](index.md){ .md-button } [DSGAI05 Data Integrity & Validation Failures :material-arrow-right:](dsgai05.md){ .md-button }
</div>

!!! quote "Source"
    Extracted from **[OWASP GenAI Data Security Risks & Mitigations 2026](https://genai.owasp.org/resource/owasp-genai-data-security-risks-mitigations-2026/)**, pages 28–33 ([PDF](https://genai.owasp.org/download/53429/#page=28)) — OWASP GenAI Security Project, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Text was extracted automatically; consult the original for figures and tables.
