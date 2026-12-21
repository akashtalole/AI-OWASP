---
title: DSGAI15 Over-Broad Context Windows & Prompt Over-Sharing
description: This extends classic "least data necessary" failures to LLM and agent prompts, where entire records, documents, or screens are stuffed into context windows and sent to external models and observability stacks.
---

# DSGAI15 Over-Broad Context Windows & Prompt Over-Sharing

<div class="risk-hero" style="--accent:#1c7ed6">
<div class="risk-hero__rank">#15</div>
<div class="risk-hero__body">
<div class="risk-hero__list">Data Security Risks (DSGAI 2026)</div>
<p>This extends classic "least data necessary" failures to LLM and agent prompts, where entire records, documents, or screens are stuffed into context windows and sent to external models and observability stacks.</p>
<div class="risk-hero__stats"><span class="stat"><b>15</b> mitigations</span><span class="stat"><b>1</b> CVEs</span></div>
</div>
</div>

## :material-text-box-outline: Description

This extends classic "least data necessary" failures to LLM and agent prompts, where entire records, documents, or screens are stuffed into context windows and sent to external models and observability stacks.

To "improve answers," teams pack prompts with full user profiles, tickets, transaction histories, and document blobs. LLM gateways automatically append rich context (e.g., "customer\_360") to every request. These payloads are sent to external API providers, cached by edge services, and logged for debugging. A breach at the provider, misconfigured cache, or insider with log access now has a 360° view of sensitive user data that never needed to leave the core systems.

## :material-view-dashboard-outline: Breakdown

=== ":material-incognito: Attacker"

    Adversaries exploiting over-broad context windows do not need to defeat encryption or bypass model safeguards. Their advantage comes from gaining access to systems where excessive prompt payloads are routinely transmitted, stored, or observed.

    At a basic level, an attacker who compromises an upstream LLM provider account, edge cache, observability stack, or logging pipeline gains visibility into entire prompt bodies. When prompts systematically include full user profiles, transaction histories, internal notes, or document blobs, a single breach yields disproportionately rich datasets. Because the over-sharing is structural rather than accidental, every request becomes a high-density intelligence artifact.

    More capable adversaries target internal access paths. An insider with log access, a contractor with debugging privileges, or an attacker who gains foothold in monitoring infrastructure can harvest sensitive information from prompt telemetry without touching core databases.

    Attackers may also exploit framework defaults and configuration drift. If auto-context features expand silently over time such as appending additional fields, attachments, or historical threads, adversaries monitoring outbound traffic can detect and capitalize on this "field creep," knowing that sensitive elements are likely included regardless of task necessity.

    In multi-provider architectures, adversaries can aggregate exposure across vendors. Even if no single prompt contains a full record, repeated over-scoped requests allow reconstruction of comprehensive user profiles through correlation of logs, cached payloads, or retained API traces.

    Ultimately, the attacker's capability is amplified by systemic prompt inflation. When excessive context is normalized as a design pattern, any compromise in the provider, logging, or observability chain yields access not just to answers — but to complete underlying records that never needed to leave the originating system.

=== ":material-flash-alert-outline: Impact (3)"

    1. Massive overexposure of PII/PHI/financial data to upstream LLM providers and their subcontractors.
    2. Difficult-to-contain breaches because sensitive data is scattered across logs, caches, and analytics pipelines.
    3. Regulatory scrutiny when it becomes clear that data exported to third parties was not strictly necessary for the stated purpose.

=== ":material-shield-check-outline: Mitigations (15)"

    !!! tip "General"
        1. **Data minimization at the prompt layer** — send only fields strictly required for the task; use scoped summaries instead of raw records.
        2. Prompt "shapers" that enforce redaction/masking policies before any call to external LLMs.
        3. Enforce strict prompt size limits and require justification for including each data element. If a prompt exceeds a token threshold or contains certain sensitive fields, block it or route for manual review. Often, these 'auto-append' features are on by default in frameworks. Teams should disable or restrict them unless needed. Unvetted inclusion of full records (address, history, etc.) vastly expands breach impact.
        4. Separate "internal-only" vs. "external-provider" routing, with stricter schemas and filters on the latter.
        5. **Contractual and technical controls with LLM providers** — retention limits, no-train modes, regional pinning, and auditability of data use.
        6. Privacy-by-design reviews for new prompt templates and auto-context features.

    !!! success "Tier 1 – Foundational"
        1. **Data minimization at the prompt layer** — Only fields strictly required for the specific task included in any prompt sent to an external LLM provider. Full records, document blobs, and auto-appended context profiles disabled by default in all LLM gateway configurations. Scope: Build.
        2. **Prompt redaction and masking policies** — Prompt shapers or gateway middleware enforcing field-level redaction and masking before any call to an external model. PII, PHI, financial identifiers, and credentials stripped or tokenized at the boundary. Scope: Build.
        3. **Contractual controls with LLM providers** — All external LLM providers under contractual obligations covering prompt retention limits, no-train modes, regional data pinning, subcontractor disclosure, and auditability of data use before any production traffic is routed to them. Scope: Buy.

    !!! info "Tier 2 – Hardening"
        1. **Prompt size limits and sensitive field gating** — Hard token limits enforced on outbound prompts. Prompts exceeding a defined threshold, or containing flagged sensitive field types, automatically blocked or routed for manual review before dispatch. Scope: Build.
        2. **Internal versus external provider routing separation** — Strict routing separation between internal-only LLM deployments and external provider calls. Tighter schema enforcement, field allow-lists, and data category restrictions applied to the external routing path. Sensitive data classes that cannot be minimized must not transit the external path. Scope: Build.
        3. **Privacy-by-design reviews for prompt templates** — Mandatory privacy review for all new prompt templates and auto-context features before deployment, with explicit justification required for each data element included. Auto-append and customer-360 context features require opt-in approval, not opt-out disabling. Scope: Build.

    !!! abstract "Tier 3 – Advanced"
        1. **Automated context scope auditing** — Continuous or sampled auditing of outbound prompt payloads to detect field creep — cases where prompt templates have expanded to include data elements beyond their original approved scope, either through framework defaults, dependency updates, or unreviewed configuration changes. Scope: Build.
        2. **Scoped summary generation as a prompt input pattern** — Architectural pattern enforced for high-sensitivity use cases where raw records are replaced by model-generated, field-scoped summaries produced in the trusted environment before the summarized output is forwarded to the external LLM. Ensures the external provider receives only task-relevant abstracted content rather than source records. Scope: Build.
        3. **Provider subcontractor chain audit** — Periodic audit of the subcontractor and sub-processor chains of all external LLM providers receiving prompt data, validated against contractual disclosure obligations and data residency commitments. Scope: Buy and Build.

=== ":material-sword-cross: Scenarios"

    A banking assistant includes full KYC files, address history, and account notes in every "What's my balance?" prompt. The cloud LLM provider stores prompts for quality monitoring and shares them with subcontractors under its privacy policy. A later incident exposes these logs, revealing far more customer data than was necessary for the use case.

=== ":material-bug-outline: CVEs (1)"

    - None specific; this is a design and governance issue. Public discussions on ChatGPT and GenAI privacy risks show how over-sharing in prompts can expose sensitive data to third parties. OpenAI+1

=== ":material-book-open-variant: References (2)"

    - OpenAI – ROW Privacy Policy (see sections on data sharing with third parties) <https://openai.com/policies/row-privacy-policy> OpenAI
    - **Private Internet Access – "ChatGPT and Privacy** — Everything You Need to Know in 2025" <https://www.privateinternetaccess.com/blog/chatgpt-privacy/> Private Internet Access

## :material-scale-balance: Compliance frameworks

| Framework | Controls |
|---|---|
| [NIST AI RMF 1.0](https://doi.org/10.6028/NIST.AI.100-1) | `MP-2.3` `MS-2.5` `MS-2.6` `MG-2.2` |
| [ISO/IEC 42001:2023](https://www.iso.org/standard/81230.html) | `A.7.2` `A.6.2.3` `A.5.2` `8` |
| [EU AI Act](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689) | `Art. 10` `Art. 15` `Art. 17` |
| [MITRE ATLAS](https://atlas.mitre.org) | `AML.T0049` `AML.T0025` `AML.T0024` |

76 mappings to 23 frameworks in the [OWASP GenAI Security crosswalk](https://genai-security-project.github.io/crosswalk/) v4.0.0, most of them unreviewed proposals. [Every framework, with CSV export](https://akashtalole.github.io/AI-OWASP/grc.html?tab=frameworks&risk=DSGAI15) · [how the frameworks compare](../../governance/frameworks.md).

## :material-file-document-check-outline: OWASP Cheat Sheets

- [AI Agent Security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [LLM Prompt Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [Retrieval-Augmented Generation (RAG) Security](https://cheatsheetseries.owasp.org/cheatsheets/RAG_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>

<div class="page-nav" markdown>
[:material-arrow-left: DSGAI14 Excessive Telemetry & Monitoring Leakage](dsgai14.md){ .md-button } [:material-view-grid-outline: All Data Security Risks (DSGAI 2026)](index.md){ .md-button } [DSGAI16 Endpoint & Browser Assistant Overreach :material-arrow-right:](dsgai16.md){ .md-button }
</div>

!!! quote "Source"
    Extracted from **[OWASP GenAI Data Security Risks & Mitigations 2026](https://genai.owasp.org/resource/owasp-genai-data-security-risks-mitigations-2026/)**, pages 74–77 ([PDF](https://genai.owasp.org/download/53429/#page=74)) — OWASP GenAI Security Project, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Text was extracted automatically; consult the original for figures and tables.
