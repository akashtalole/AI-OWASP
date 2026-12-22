---
title: DSGAI14 Excessive Telemetry & Monitoring Leakage
description: This extends classic logging/monitoring risks to LLM observability and agent tracing, where full prompts, responses, tool calls, and vector results are captured to debug GenAI workflows.
---

# DSGAI14 Excessive Telemetry & Monitoring Leakage

<div class="risk-hero" style="--accent:#1c7ed6">
<div class="risk-hero__rank">#14</div>
<div class="risk-hero__body">
<div class="risk-hero__list">Data Security Risks (DSGAI 2026)</div>
<p>This extends classic logging/monitoring risks to LLM observability and agent tracing, where full prompts, responses, tool calls, and vector results are captured to debug GenAI workflows.</p>
<div class="risk-hero__stats"><span class="stat"><b>14</b> mitigations</span><span class="stat"><b>1</b> CVEs</span></div>
</div>
</div>

## :material-text-box-outline: Description

This extends classic logging/monitoring risks to LLM observability and agent tracing, where full prompts, responses, tool calls, and vector results are captured to debug GenAI workflows.

Teams instrument every request/response with rich logs, traces, and session captures to debug agent workflows and RAG quality. Logging middleware dumps full prompts, tool outputs, vector results, and credentials into centralized observability stacks. Highlight for third-party risk, if using external log analytic services, ensure they are secured to the same standard. Even limited data in logs can be sensitive. Disclosure reference from OpenAI's in November 2025, regarding Mixpanel <https://openai.com/index/mixpanel-incident/>

A compromise of the logging platform, mis-scoped search permissions, or an overly curious insider allows bulk access to conversation histories, secrets, and training samples that were never meant to be persisted.

## :material-view-dashboard-outline: Breakdown

=== ":material-incognito: Attacker"

    Adversaries targeting observability infrastructure recognize that logging and tracing platforms represent a uniquely high-value, often under-secured aggregation point: a single compromise yields not one user's data but the accumulated prompts, responses, credentials, and tool outputs of an entire system across weeks or months of operation.

    The attacker does not need to breach the primary data store — they need only reach the observability stack, which frequently has weaker access controls, broader internal network exposure, and less rigorous data classification than the systems it monitors. At the opportunistic end, a phished or compromised analyst account with bulk log export permissions is sufficient to exfiltrate conversation histories, embedded secrets, and system prompt content at scale — as the OpenAI Mixpanel incident illustrated. More targeted adversaries actively probe observability infrastructure as a preferred lateral movement destination precisely because logs aggregate sensitive data from multiple upstream systems in a single queryable interface.

    Insiders present a distinct and elevated risk in this context: a SOC analyst, ML engineer, or DevOps operator with legitimate access to the observability stack may have visibility into prompt and response content that far exceeds what their role requires, and bulk export of that data is indistinguishable from normal investigative activity without behavioral baselining. In agentic systems, the attack surface expands further — agent traces capture not only user prompts but tool call parameters, retrieved document content, intermediate reasoning steps, and inter-agent communication payloads, meaning a single observability breach can expose the full operational context of an autonomous workflow including credentials passed between agents that were never intended to be logged.

=== ":material-flash-alert-outline: Impact (3)"

    1. Large-scale exfiltration of sensitive prompts, documents, and secrets aggregated in one place.
    2. Retroactive privacy and regulatory exposure because logs outlive and out-scope primary systems.
    3. **High blast radius** — observability often bypasses data classification, masking, and retention controls.

=== ":material-shield-check-outline: Mitigations (14)"

    !!! tip "General"
        1. **Least-logging principle** — avoid body-level logging by default; aggressively redact or tokenize high-risk fields.
        2. **Tiered logging** — short-lived, tightly scoped debug sessions with approvals and automatic expiry.
        3. **Hardened observability stacks** — strict RBAC/ABAC, mTLS, private networking, encryption at rest, baselining.
        4. Automated PII/secret scanning on logs and traces; retention aligned to or shorter than source systems.
        5. Regular "log leak" red-teaming and table-top exercises focused on SIEM/APM compromise paths.

    !!! success "Tier 1 – Foundational"
        1. **Least-logging principle by default** — Body-level logging disabled by default across all GenAI pipeline components. Prompts, responses, tool outputs, and vector results logged at metadata level only unless explicitly elevated. High-risk fields — credentials, OAuth tokens, system prompts, PII — redacted or tokenized before any log write. Scope: Build.
        2. **Hardened observability stack access controls** — Strict RBAC/ABAC enforced on all logging, tracing, and APM platforms. Access scoped to role and need; bulk export and cross-session search restricted to named approvers. mTLS and private networking are enforced for all observability infrastructure. Scope: Buy and Build.
        3. **Retention alignment to source systems** — Where possible keep log and trace retention periods set to match or be shorter than the retention obligations of the systems they observe. Logs must not outlive the data they capture. Automated purge on schedule. Scope: Build.
        4. **Third-party observability vendor controls** — External log analytics and APM services held to the same security and data handling standard as primary data processors — including DPAs, data residency confirmation, and sub-processor disclosure. Scope: Buy.

    !!! info "Tier 2 – Hardening"
        1. **Automated PII and secret scanning on logs and traces** — Continuous scanning of log streams and trace payloads for PII, credentials, API keys, and system prompt content, with automated redaction or alerting on detection. Applied at write time, not only retrospectively. Scope: Buy and Build.
        2. **Tiered debug logging with approvals and expiry** — Debug and verbose logging modes require explicit approval, are scoped to the minimum necessary traffic, and carry automatic expiry — reverting to baseline logging level without manual intervention. All debug session activations logged with approver identity and justification. Scope: Build.
        3. **Encryption at rest for all observability data** — All log stores, trace databases, and session capture stores encrypted at rest with access-controlled key management. Observability data treated as a sensitive data tier, not infrastructure metadata. Scope: Buy and Build.

    !!! abstract "Tier 3 – Advanced"
        1. **Log leak red-teaming and tabletop exercises** — Structured adversarial evaluation of observability infrastructure as a primary exfiltration target — including SIEM and APM compromise scenarios, insider bulk-export paths, and phished analyst account simulations. Conducted before major observability platform changes and at least annually. Scope: Build.
        2. **Behavioral anomaly detection on observability access** — Automated detection of unusual observability platform usage — bulk log exports, cross-session searches, high-volume trace downloads, or access outside normal working patterns — with alerting and session suspension on threshold breach. Scope: Buy and Build.

=== ":material-sword-cross: Scenarios"

    To investigate flaky agent behavior, engineers enable "debug mode" that logs full HTTP bodies for all traffic. This includes OAuth tokens, internal system prompts, and pasted customer data. Months later, a SOC analyst account is phished, and the attacker exports weeks of observability data from the logging cluster.

=== ":material-bug-outline: CVEs (1)"

    - Non-specific; this is a systemic pattern behind many token and secret leaks where observability platforms became the easiest exfiltration path rather than the primary data stores.

=== ":material-book-open-variant: References (3)"

    - Datadog – LLM Observability overview <https://docs.datadoghq.com/llm_observability/docs.datadoghq.com>
    - Datadog – Prompt tracking for LLM applications <https://docs.datadoghq.com/llm_observability/monitoring/prompt_tracking/docs.datadoghq.com>
    - **Datadog – Product page** — LLM Observability (tracing prompts, responses, intermediate steps) <https://www.datadoghq.com/product/llm-observability/> Datadog

## :material-scale-balance: Compliance frameworks

| Framework | Controls |
|---|---|
| [NIST AI RMF 1.0](https://doi.org/10.6028/NIST.AI.100-1) | `GV-1.6` `MP-2.3` `MS-2.6` `MG-2.4` |
| [ISO/IEC 42001:2023](https://www.iso.org/standard/81230.html) | `A.7.2` `A.2.2` `A.6.2.6` `9` |
| [EU AI Act](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689) | `Art. 10` `Art. 17` |
| [MITRE ATLAS](https://atlas.mitre.org) | `AML.T0024` `AML.T0025` `AML.T0036` |

82 mappings to 24 frameworks in the [OWASP GenAI Security crosswalk](https://genai-security-project.github.io/crosswalk/) v4.0.0, most of them unreviewed proposals. [Every framework, with CSV export](https://akashtalole.github.io/AI-OWASP/grc.html?tab=frameworks&risk=DSGAI14) · [how the frameworks compare](../../governance/frameworks.md).

## :material-file-document-check-outline: OWASP Cheat Sheets

- [Verifying Third-Party Agent Execution Evidence](https://cheatsheetseries.owasp.org/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>

<div class="page-nav" markdown>
[:material-arrow-left: DSGAI13 Vector Store Platform Data Security](dsgai13.md){ .md-button } [:material-view-grid-outline: All Data Security Risks (DSGAI 2026)](index.md){ .md-button } [DSGAI15 Over-Broad Context Windows & Prompt Over-Sharing :material-arrow-right:](dsgai15.md){ .md-button }
</div>

!!! quote "Source"
    Extracted from **[OWASP GenAI Data Security Risks & Mitigations 2026](https://genai.owasp.org/resource/owasp-genai-data-security-risks-mitigations-2026/)**, pages 71–73 ([PDF](https://genai.owasp.org/download/53429/#page=71)) — OWASP GenAI Security Project, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Text was extracted automatically; consult the original for figures and tables.
