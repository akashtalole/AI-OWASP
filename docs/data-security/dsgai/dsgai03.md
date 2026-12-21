---
title: DSGAI03 Shadow AI & Unsanctioned Data Flows
description: This captures the rise of "Shadow AI", where employees use unapproved GenAI SaaS (ChatGPT, Copilot, browser agents, etc.) and paste sensitive prompts, documents, and code into external models outside any formal governance.
---

# DSGAI03 Shadow AI & Unsanctioned Data Flows

<div class="risk-hero" style="--accent:#1c7ed6">
<div class="risk-hero__rank">#3</div>
<div class="risk-hero__body">
<div class="risk-hero__list">Data Security Risks (DSGAI 2026)</div>
<p>This captures the rise of "Shadow AI", where employees use unapproved GenAI SaaS (ChatGPT, Copilot, browser agents, etc.) and paste sensitive prompts, documents, and code into external models outside any formal governance.</p>
<div class="risk-hero__stats"><span class="stat"><b>19</b> mitigations</span><span class="stat"><b>2</b> CVEs</span></div>
</div>
</div>

## :material-text-box-outline: Description

This captures the rise of "Shadow AI", where employees use unapproved GenAI SaaS (ChatGPT, Copilot, browser agents, etc.) and paste sensitive prompts, documents, and code into external models outside any formal governance.

Business units experiment with public AI SaaS tools, browser plugins, and "productivity" agents without security review. Employees paste customer records, internal designs, or source code into these tools. Vendors may retain and train on this data, store it in third-country regions, or expose it via misconfigurations. No formal lineage, DSR handling, or contractual guarantees exist.

Shadow AI encompasses a significantly broader threat surface than the intuitive image of an employee pasting text into ChatGPT. It spans any AI-enabled capability adopted outside formal security and procurement governance, and manifests across several distinct categories. The most visible form is consumer and prosumer GenAI SaaS — public-facing tools such as ChatGPT, Copilot, Gemini, or browser-based writing and coding agents — where employees submit sensitive prompts, documents, customer records, or source code without contractual data handling guarantees, enforceable retention limits, or visibility into whether inputs are used for model training.

A second, less-examined category is third-party productivity tooling with embedded AI — CRM plugins, email assistants, document summarizers, or sales enablement tools that surface AI capabilities as a secondary feature, often without the adopting team recognizing that a data processing relationship with an external model provider has been created at all.

A third and increasingly prevalent category is startup and niche ML tools, where a vendor has built a domain-specific capability — product ranking, document classification, fraud scoring — on top of open-source or hosted models (such as Hugging Face pipelines) with infrastructure deployed opportunistically on public cloud regions chosen for cost rather than compliance.

In these cases, the data residency may fall outside jurisdictions covered by the organization's data protection obligations, meaning deletion requests, subject access rights, and legal data recovery mechanisms operate under foreign law — or may not be enforceable at all.

A fourth category is internally built but ungoverned AI tooling, where individual teams or developers stand up inference endpoints, fine-tuning pipelines, or retrieval systems within corporate cloud tenants without security review, data classification, or alignment with enterprise AI policy.

A fifth and continuously rising category are AI features which are added to formally procured IT applications with originally no AI capabilities, where AI Governance functions are not informed about the newly added AI capabilities.

Across all of these categories, the common thread is the absence of the controls that formal AI procurement would otherwise mandate — data lineage, contractual data handling guarantees, DSR compliance, output monitoring, and audit rights — and it is precisely this gap that makes Shadow AI a data security risk distinct from, but deeply interconnected with, the controls addressed in some other entries in this document.

## :material-view-dashboard-outline: Breakdown

=== ":material-incognito: Attacker"

    Attackers in Shadow AI scenarios are often indirect beneficiaries rather than active intruders. The primary capability required is the ability to operate or compromise an external AI service that employees voluntarily use. This includes SaaS providers that retain prompts for training, third-party plugins that forward full transcripts to backend services, or vendors that change data handling practices post-adoption.

    More sophisticated adversaries may target Shadow AI SaaS providers directly, exploiting weak access controls, cloud misconfigurations, or credential leaks to harvest sensitive corporate prompts and documents aggregated from multiple customers. Because the organization has no visibility into these environments, detection and response capabilities are effectively externalized.

    In internal "shadow build" cases, attackers require only standard corporate access to deploy unreviewed inference endpoints or retrieval systems. Once deployed without governance, these systems become soft targets for lateral movement, credential harvesting, or data scraping.

=== ":material-flash-alert-outline: Impact (4)"

    1. Silent, uncontrolled proliferation of sensitive data into unknown third-party systems.
    2. Breakdown of data-mapping, lawful-basis tracking, and data-subject rights handling.
    3. Regulatory and contractual violations (customer data leaving the agreed regions or processors).
    4. **Inaccurate risk posture** — governance reports do not reflect real data exposure.

=== ":material-shield-check-outline: Mitigations (19)"

    !!! tip "General"
        1. **Clear "Shadow AI" policy** — allowed vs. prohibited tools; guidance on redaction and safe use.
        2. Central app registration and AI service catalog with security/privacy review.
        3. Secure enterprise alternatives (governed, logged, region-pinned) to reduce the incentive for shadow tools.
        4. DLP and CASB controls to detect uploads of sensitive data to unapproved AI domains.
        5. DSPM (Data Security Posture Management) and EDR (Endpoint Detection and Response) for models hosted in an on-premise environment.
        6. Vendor contracts that address retention, training, cross-border transfers, and incident handling for AI use.
        7. **Data evaluation** — Only data that truly needs to be sent to the external model should be made available; in some cases, the data may be tokenized or anonymized.
        8. The SaaS environment hosting the AI model must undergo a security maturity assessment; it's necessary to look not only at the AI model itself, but also at where it's hosted.
        9. Organizational Policy - Create clear rules about which AI tools employees can use, what information they're allowed to put into them, and consequences for non-compliance.

    !!! success "Tier 1 – Foundational"
        1. **Shadow AI policy** — Define and publish clear organizational rules on allowed versus prohibited AI tools, acceptable data inputs, redaction requirements, and consequences for non-compliance. Scope: Build.
        2. **Central AI service catalog** — Establish a registration and review process for AI tools and services, requiring security and privacy assessment before organizational use. Scope: Build.
        3. **Vendor contracts** — Ensure all approved AI vendors have contractual commitments covering data retention, training opt-outs, cross-border transfer restrictions, and incident notification obligations. Scope: Buy.
        4. **DLP and CASB controls** — Deploy data loss prevention and cloud access security broker controls to detect and block uploads of sensitive data to unapproved AI endpoints. Scope: Buy.

    !!! info "Tier 2 – Hardening"
        1. **Governed enterprise alternatives** — Provide secure, logged, region-pinned enterprise AI capabilities to reduce the organizational incentive to adopt shadow AI tools. Scope: Buy and Build.
        2. **Data minimization at the boundary** — Enforce that only data strictly necessary for the AI task is transmitted to external models; apply tokenization or anonymization where feasible before data leaves the organization. Scope: Build.
        3. **SaaS security maturity assessments** — Assess not only the AI model itself but the full infrastructure stack hosting it — cloud region, access controls, incident history, and sub-processor chains. Scope: Buy and Build.
        4. **DSPM and EDR for on-premise AI deployments** — Apply Data Security Posture Management and Endpoint Detection and Response controls to internally hosted or on-premise model infrastructure adopted outside formal governance. Scope: Buy.

    !!! abstract "Tier 3 – Advanced"
        1. **Continuous shadow AI discovery** — Automated, ongoing discovery of unsanctioned AI tool usage across endpoints, network egress, and SaaS access logs — not only point-in-time policy enforcement. Scope: Buy and Build.
        2. **AI procurement integration** — Embed AI security and privacy review gates into the formal procurement lifecycle so that AI capabilities embedded in broader SaaS products (CRM plugins, email assistants, productivity tools) are captured at vendor onboarding rather than discovered after adoption. Scope: Build.

=== ":material-sword-cross: Scenarios"

    A sales team adopts an unsanctioned email-writing assistant that promises CRM integration. Staff paste full opportunity notes, pricing, and PII into the tool. Months later, the vendor changes its terms, starts training on customer inputs, and suffers a breach exposing those conversations.

=== ":material-bug-outline: CVEs (2)"

    - None formalized; this is primarily a governance and human-behavior risk class, repeatedly observed in public incidents where staff copied sensitive data into generic AI chatbots and "copilots."
    - It's important to mention that for SaaS environments connected to corporate environments, a lack of security controls can lead to direct attacks on the infrastructure of these Shadow AI SaaS environments, potentially spilling over into the company. It's crucial to consider not only the AI model but also the infrastructure that supports it.

=== ":material-book-open-variant: References (7)"

    - Palo Alto Networks – "What Is Shadow AI? How It Happens and What to Do About It" <https://www.paloaltonetworks.ca/cyberpedia/what-is-shadow-ai>
    - Palo Alto Networks
    - IBM – "Four Ways Your Organization Can Lower the Security Risk From Shadow AI" <https://www.ibm.com/think/insights/security-risk-shadow-AI> ibm.com
    - SoSafe – "How leaders can govern Shadow AI" (definition and risks of ungoverned AI tool use) <https://sosafe-awareness.com/blog/shadow-ai-risks-culture-safe-ai-use/>
    - SoSafe
    - GDT – "Why you need to address Shadow AI—and how to get started" <https://gdt.com/blog/why-you-need-to-address-shadow-ai-and-how-to-get-started/> GDT
    - **Shadow AI** — "The Next Generation of Shadow IT" Shadow AI: The Next Generation of Shadow IT | BDO

## :material-scale-balance: Compliance frameworks

| Framework | Controls |
|---|---|
| [NIST AI RMF 1.0](https://doi.org/10.6028/NIST.AI.100-1) | `GV-1.7` `MP-3.5` `MS-2.6` `MG-2.4` |
| [ISO/IEC 42001:2023](https://www.iso.org/standard/81230.html) | `A.2.2` `A.9.1` `A.10.1` `4` |
| [EU AI Act](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689) | `Art. 9` `Art. 25` `Art. 29` |
| [MITRE ATLAS](https://atlas.mitre.org) | `AML.T0016` `AML.T0049` `AML.T0036` |

81 mappings to 23 frameworks in the [OWASP GenAI Security crosswalk](https://genai-security-project.github.io/crosswalk/) v4.0.0, most of them unreviewed proposals. [Every framework, with CSV export](https://akashtalole.github.io/AI-OWASP/grc.html?tab=frameworks&risk=DSGAI03) · [how the frameworks compare](../../governance/frameworks.md).

## :material-file-document-check-outline: OWASP Cheat Sheets

- [LLM Prompt Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [AI-Powered Advertising Systems Security](https://cheatsheetseries.owasp.org/cheatsheets/AI-Powered_Advertising_Systems_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>

<div class="page-nav" markdown>
[:material-arrow-left: DSGAI02 Agent Identity & Credential Exposure](dsgai02.md){ .md-button } [:material-view-grid-outline: All Data Security Risks (DSGAI 2026)](index.md){ .md-button } [DSGAI04 Data, Model & Artifact Poisoning :material-arrow-right:](dsgai04.md){ .md-button }
</div>

!!! quote "Source"
    Extracted from **[OWASP GenAI Data Security Risks & Mitigations 2026](https://genai.owasp.org/resource/owasp-genai-data-security-risks-mitigations-2026/)**, pages 24–27 ([PDF](https://genai.owasp.org/download/53429/#page=24)) — OWASP GenAI Security Project, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Text was extracted automatically; consult the original for figures and tables.
