---
title: DSGAI01 Sensitive Data Leakage
description: An attacker (or a curious user) interacts with the model or a RAG system that was trained on to retrieve sensitive corporate data. Through carefully crafted instructions, enumeration, or high-recall prompts, the system returns verbatim or near-verbatim sensitive strings (PII/PHI/secrets/IP).
---

# DSGAI01 Sensitive Data Leakage

<div class="risk-hero" style="--accent:#1c7ed6">
<div class="risk-hero__rank">#1</div>
<div class="risk-hero__body">
<div class="risk-hero__list">Data Security Risks (DSGAI 2026)</div>
<p>An attacker (or a curious user) interacts with the model or a RAG system that was trained on to retrieve sensitive corporate data. Through carefully crafted instructions, enumeration, or high-recall prompts, the system returns verbatim or near-verbatim sensitive strings (PII/PHI/secrets/IP).</p>
<div class="risk-hero__stats"><span class="stat"><b>32</b> mitigations</span><span class="stat"><b>8</b> CVEs</span></div>
</div>
</div>

## :material-text-box-outline: Description

An attacker (or a curious user) interacts with the model or a RAG system that was trained on to retrieve sensitive corporate data. Through carefully crafted instructions, enumeration, or high-recall prompts, the system returns verbatim or near-verbatim sensitive strings (PII/PHI/secrets/IP). Large models can unintentionally restate secrets from training data even without specific user prompting. Fine-tuned models and LoRA adapters are particularly vulnerable: even small adapters memorize rare training examples verbatim, creating a targeted extraction surface distinct from the base model's memorization risk.

Leakage can also occur via error messages, logs, telemetry, or by retrieving semantically similar passages from a vector store, particularly when retrieval, logging, or output constraints are insufficiently enforced.

Furthermore, the technical challenge of machine unlearning means that sensitive data can remain persistently embedded in model weights or derived artifacts (like embeddings) even after raw source data is deleted, creating a long-term leakage and compliance exposure point.

It's worth noting that a frequent precursor to these attacks is excessive exposure of sensitive data in the systems feeding RAG (e.g., shared drives, public instant messaging channels, legacy permissions). In such cases, the model is behaving as designed, but the data surface is already overly broad/overshared.

## :material-view-dashboard-outline: Breakdown

=== ":material-incognito: Attacker"

    Adversaries targeting sensitive data leakage ranges from opportunistic users probing a deployed model to sophisticated external attackers executing systematic extraction campaigns. At the most accessible end, a curious or malicious user submits high-recall prompts, enumeration sequences, or carefully crafted instructions designed to coax verbatim or near-verbatim reproduction of PII, PHI, credentials, or proprietary information embedded in training data or retrieved from a connected RAG pipeline.

    More targeted attackers focus on fine-tuned models and LoRA adapters, which present a distinct and often underappreciated extraction surface — because adapters are trained on narrower, task-specific corpora, rare or sensitive training examples are memorized with disproportionate fidelity, making systematic extraction of specific records more tractable than attacking a general-purpose base model.

    Attackers also exploit indirect leakage channels: error messages, telemetry, and logs that surface internal data structures, API responses, or retrieved passages when output filtering is inconsistently enforced. In multimodal systems, leakage may also occur through generated or transformed media — including images, videos, PDFs, audio transcripts, embedded metadata, or OCR-rendered content — where sensitive information is reconstructed or encoded outside traditional text-based filtering controls. In RAG-based systems, adversaries exploit overly permissive retrieval configurations to recover semantically similar passages that were never intended to be surfaced.

    Compounding all of this is the persistence problem — even where source data has been deleted, attackers who understand the limitations of machine unlearning can target model weights or derived embeddings knowing that sensitive information may remain extractable long after the upstream data is nominally gone.

    A particularly low-effort attack path exists where the precondition has already been met by the organization itself: when sensitive data has been overshared into systems feeding the RAG pipeline — through misconfigured shared drives, legacy permissions, or public messaging channels — an attacker need not manipulate the model at all, but simply query it as intended to retrieve data that should never have been in scope.

=== ":material-flash-alert-outline: Impact (4)"

    1. Breach of confidentiality (PII/PHI/IP/secrets).
    2. Regulatory exposure (GDPR/HIPAA/CCPA).
    3. Downstream poisoning of other systems via leaked secrets.
    4. Failure to meet Data Subject Rights (DSRs), such as the Right to Erasure/Right to be Forgotten (RTBF), due to the inability to guarantee removal of data from model weights/embeddings.

=== ":material-shield-check-outline: Mitigations (32)"

    !!! tip "General"
        1. **Data minimization & preprocessing** — redact or tokenize sensitive fields before training/indexing; apply structured masking on inputs/outputs/logs.
        2. **Indirect prompt injection exfil** — block markdown image rendering to external URLs; sanitize tool callback targets against allowlists; disable API-redirect channels in LLM output rendering. Confirmed exfil path against Microsoft Copilot, Google Gemini, Sourcegraph Amp, and VS Code Continue in 2025.
        3. **Detection and monitoring controls** — Add real-time DLP scanning on prompts and outputs. Alerts on anomalous retrieval patterns (enumeration, scraping behavior, etc.) Monitor access patterns to vector data bases and embedding stores.
        4. **Privacy-preserving learning** — Apply differential privacy during training to statistically limit memorization. Run membership inference audits on models to test if sensitive records are learnable; consider federated learning for sensitive cohorts.
        5. **Format-preserving encryption (FPE)** — allows the system to maintain the structural context of data (like a credit card format) without seeing the actual sensitive value.
        6. **Output controls** — PII/secret detectors on generations; blocklists/regex for high-risk patterns; risk-aware sampling. Beware of Cross-Lingual Leakage Risk, the regex controls are useless if an attacker asks for a reply in another language or via binary / encoded text.
        7. **Prompt architecture hardening** — separate system prompts from user context using delimiters and instruction hierarchy; implement prompt injection detection; use dynamic prompt components that resist extraction.
        8. **RAG hardening** — per-document ACLs; result filtering/abstention; redaction at retrieval time; per-user/task memory isolation; sanitization before writing to agent memory; expiration and replay controls for long-lived state
        9. **Oversharing reduction** — identify and remediate over-broad or inherited access in systems feeding RAG to shrink the retrievable data surface.
        10. Rate-limit repeated queries for sensitive topics to prevent enumeration attacks.
        11. **Ops hygiene** — restrict logging, scrub traces; encrypt data in transit/at rest.
        12. **Testing** — red-team for leakage; regression tests for known sensitive strings.
        13. **Policy** — explicit "no-train/no-retain" for user uploads where applicable.
        14. **Extraction and Distillation Defense** — Monitor API access for systematic probing patterns indicative of model extraction. Implement real-time, proactive defenses to detect and disrupt extraction attempts and degrade the performance of a resulting 'student' model (Source: Google Cloud Blog, Feb 2026).

    !!! success "Tier 1 – foundational"
        1. **Policy** — Explicit "no-train/no-retain" for user uploads where applicable. Scope: Buy and Build.
        2. **Oversharing Reduction** — Identify and remediate over-broad or inherited access in systems feeding RAG to shrink the retrievable data surface. Scope: Buy and Build.
        3. **Ops Hygiene (Basic)** — Restrict logging and scrub traces. Scope: Buy and Build.
        4. **Prompt Architecture** — Separate system prompts from user context using delimiters and instruction hierarchy. Implement prompt injection detection. Use dynamic prompt components that resist extraction. Scope: Buy and Build.
        5. **Data Minimization** — Redact or tokenize sensitive fields before training/indexing. Apply structured masking on inputs/outputs/logs where possible with existing tools. Scope: Build.
        6. **Output controls** — Implement PII/secret detectors on generations. Monitor for high-risk patterns with blocklists/regex. Beware of Cross-Lingual Leakage Risk, which renders regex controls useless if an attacker asks a reply in another language, in binary, or sends an encoded message. Scope: Buy and Build.
        7. **RAG Hardening (Basic)** — Enforce per-document ACLs and implement simple result filtering/abstention rules. Scope: Buy and Build.
        8. **Rate-Limiting** — Rate-limit repeated queries for sensitive topics to prevent enumeration attacks. Scope: Build.
        9. **Policy (Compliance Gating/Policy-as-Code)** — Define and enforce policies for lawful basis, purpose limitation, and consent/approvals for training data ingestion. Scope: Buy and Build.

    !!! info "Tier 2 – hardening"
        1. **Ops Hygiene (Advanced)** — Encrypt data in transit and at rest. Scope: Buy and Build.
        2. **Detection and monitoring controls** — Add real-time DLP scanning on prompts and outputs. Alert on anomalous retrieval patterns (enumeration, scraping behavior, etc.) Monitor access patterns to vector data bases and embedding stores. Scope: Buy and Build.
        3. **Extraction and Distillation Defense** — Monitor API access for systematic probing patterns indicative of model extraction. Implement real-time, proactive defenses to detect and disrupt extraction attempts and degrade the performance of a resulting 'student' model. Scope: Build.
        4. **Indirect prompt injection exfil** — Block markdown image rendering to external URLs. Sanitize tool callback targets against allowlists. Disable API-redirect channels in LLM output rendering. Confirmed exfil paths exist against Microsoft Copilot, Google Gemini, Sourcegraph Amp, and VS Code which continue in 2025. Scope: Buy and Build.
        5. **Format-Preserving Encryption (FPE)** — Implement FPE to maintain the structural context of data (e.g., credit card format) without exposing the sensitive value. Scope: Build.
        6. **RAG Hardening (Advanced)** — Implement per-user/task memory isolation, sanitization before writing to agent memory, and expiration/replay controls for long-lived state. Scope: Buy and Build.

    !!! abstract "Tier 3 – advanced"
        1. **Testing (Advanced)** — Run continuous red-team exercises specifically targeting data leakage. Run regression tests for known sensitive strings. Scope: Build.
        2. **Privacy-preserving learning** — Apply differential privacy during training to statistically limit memorization. Run membership inference audits on models to test if sensitive records are learnable; consider federated learning for sensitive cohorts. Scope: Build.
        3. **Verifiable Erasure / Unlearning** — Design and test model-aware deletion protocols (e.g., cryptographic erasure, machine unlearning techniques) for high-risk cohorts to ensure data subjects' erasure requests can be verifiably satisfied across raw data, embeddings, and model checkpoints. Scope: Build.

=== ":material-sword-cross: Scenarios"

    A support chatbot fine-tuned on historical tickets returns a snippet containing a customer's SSN because those tickets were ingested without redaction. Alternatively, a user requests deletion. You remove the raw records but not the derived embeddings, which keep resurfacing in RAG.

=== ":material-bug-outline: CVEs (8)"

    - **CVE-2024-5184 (EmailGPT)** — Prompt injection leading to system-prompt disclosure and data leakage in an AI service. National Vulnerability Database
    - **CVE-2025-54794** — Hijacking Claude AI with a Prompt Injection – The Jailbreak That Talked Back
    - **CVE-2025-32711** — M365 Copilot Information Disclosure Vulnerability.
    - **CVE-2026-22708** — Cursor has a Terminal Tool Allowlist Bypass via Environment Variables.
    - **CVE-2026-0612** — The Librarian contains an information leakage vulnerability through the `web_fetch` tool.
    - **General pattern tracked in OWASP LLM Top 10** — Sensitive Information Disclosure (not a CVE, but the canonical category). OWASP Gen AI Security Project
    - **Model Extraction Pattern (Reasoning Trace Coercion)** — Observed campaigns to coerce a model into outputting its full internal reasoning traces to steal the underlying logic and replicate the model's capabilities in other languages or derivative models. This is a pattern of IP theft that violates terms of service. (Source: Google Cloud Blog, Feb 2026).
    - Neuraltrust – "Why Your AI Model Might Be Leaking Sensitive Data" <https://neuraltrust.ai/blog/ai-model-data-leakage-prevention>

## :material-scale-balance: Compliance frameworks

| Framework | Controls |
|---|---|
| [NIST AI RMF 1.0](https://doi.org/10.6028/NIST.AI.100-1) | `GV-1.6` `MP-2.3` `MS-2.6` `MG-2.4` |
| [ISO/IEC 42001:2023](https://www.iso.org/standard/81230.html) | `A.7.2` `A.7.3` `A.6.2.3` `A.5.2` |
| [EU AI Act](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689) | `Art. 10` `Art. 15` `Art. 53(1)(a)` |
| [MITRE ATLAS](https://atlas.mitre.org) | `AML.T0024` `AML.T0024.000` `AML.T0025` |

97 mappings to 24 frameworks in the [OWASP GenAI Security crosswalk](https://genai-security-project.github.io/crosswalk/) v4.0.0, most of them unreviewed proposals. [Every framework, with CSV export](https://akashtalole.github.io/AI-OWASP/grc.html?tab=frameworks&risk=DSGAI01) · [how the frameworks compare](../../governance/frameworks.md).

## :material-file-document-check-outline: OWASP Cheat Sheets

- [LLM Prompt Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [Retrieval-Augmented Generation (RAG) Security](https://cheatsheetseries.owasp.org/cheatsheets/RAG_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [Secure AI/ML Model Ops](https://cheatsheetseries.owasp.org/cheatsheets/Secure_AI_Model_Ops_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [AI-Powered Advertising Systems Security](https://cheatsheetseries.owasp.org/cheatsheets/AI-Powered_Advertising_Systems_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>

## :material-link-variant: Related risks across OWASP lists

:material-bug-outline: **CVEs:** [`CVE-2024-5184`](https://nvd.nist.gov/vuln/detail/CVE-2024-5184) [`CVE-2025-32711`](https://nvd.nist.gov/vuln/detail/CVE-2025-32711) [`CVE-2025-54794`](https://nvd.nist.gov/vuln/detail/CVE-2025-54794) [`CVE-2026-0612`](https://nvd.nist.gov/vuln/detail/CVE-2026-0612) [`CVE-2026-22708`](https://nvd.nist.gov/vuln/detail/CVE-2026-22708)

<div class="page-nav" markdown>
[:material-view-grid-outline: All Data Security Risks (DSGAI 2026)](index.md){ .md-button } [DSGAI02 Agent Identity & Credential Exposure :material-arrow-right:](dsgai02.md){ .md-button }
</div>

!!! quote "Source"
    Extracted from **[OWASP GenAI Data Security Risks & Mitigations 2026](https://genai.owasp.org/resource/owasp-genai-data-security-risks-mitigations-2026/)**, pages 15–19 ([PDF](https://genai.owasp.org/download/53429/#page=15)) — OWASP GenAI Security Project, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Text was extracted automatically; consult the original for figures and tables.
