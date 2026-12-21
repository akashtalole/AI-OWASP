---
title: DSGAI11 Cross-Context & Multi-User Conversation Bleed
description: This addresses multi-user and multi-tenant GenAI systems where session state, KV caches, or shared vector indexes allow prompts and context from one user/tenant to leak into another user's conversation.
---

# DSGAI11 Cross-Context & Multi-User Conversation Bleed

<div class="risk-hero" style="--accent:#1c7ed6">
<div class="risk-hero__rank">#11</div>
<div class="risk-hero__body">
<div class="risk-hero__list">Data Security Risks (DSGAI 2026)</div>
<p>This addresses multi-user and multi-tenant GenAI systems where session state, KV caches, or shared vector indexes allow prompts and context from one user/tenant to leak into another user's conversation.</p>
<div class="risk-hero__stats"><span class="stat"><b>19</b> mitigations</span><span class="stat"><b>1</b> CVEs</span></div>
</div>
</div>

## :material-text-box-outline: Description

This addresses multi-user and multi-tenant GenAI systems where session state, KV caches, or shared vector indexes allow prompts and context from one user/tenant to leak into another user's conversation.

LLM systems reuse conversation state or shared memory across sessions, tenants, or users to create "persistent assistants." Weak isolation between workspaces, mishandled conversation IDs, or bugs in session management cause content from one user/tenant to appear in another's context window or RAG index. We saw this in March 2023 where a ChatGPT bug exposed users' conversation titles to others due to shared cache issues. <https://openai.com/index/march-20-chatgpt-outage/>

## :material-view-dashboard-outline: Breakdown

=== ":material-incognito: Attacker"

    Adversaries exploiting cross-context and multi-user conversation bleed do not need privileged access to backend systems. Their leverage often comes from understanding how session state, caching, and retrieval scoping are implemented and where isolation assumptions break down.

    At a basic level, an attacker can perform context probing. By issuing structured prompts designed to elicit residual memory ("What was the previous question?" / "Summarize the last uploaded document"), they test whether the assistant retains state beyond the authenticated session boundary. If session identifiers are predictable, reused, or weakly bound to identity, attackers may also attempt session fixation or enumeration to inherit another user's active context.

    More technically capable actors exploit weaknesses in retrieval scoping and shared indexes. They craft queries likely to collide semantically with content belonging to other tenants — especially in systems using shared vector stores with soft filters. If filtering is applied after retrieval rather than before ranking, attackers may trigger partial leakage, metadata exposure, or paraphrased fragments from another tenant's corpus.

    In shared inference environments, attackers may target serving-layer side channels. Where KV caches or response caches are reused across tenants for performance optimization, carefully timed or structured requests can expose fragments of prior prompts or completions. Such attacks rely on understanding serving internals rather than application-layer flaws.

    Advanced adversaries may combine these techniques with authorization boundary testing. By manipulating user roles, switching workspaces, or exploiting race conditions during permission updates, they probe for transient states where isolation checks fail. Because these issues often surface only under specific concurrency or caching conditions, attackers may automate repeated edge-case testing to trigger rare bleed events.

    Across all variants, the attacker's capability centers on systematically probing isolation guarantees, at the session layer, retrieval layer, and serving layer, to surface residual state or improperly scoped data that crosses tenant or user boundaries.

=== ":material-flash-alert-outline: Impact (3)"

    1. Unintentional lateral exposure of proprietary or personal data across users, teams, or customers.
    2. Breach of contractual and multi-tenant isolation guarantees in SaaS environments.
    3. Difficult-to-reproduce incidents where only some prompts reveal cross-tenant data.

=== ":material-shield-check-outline: Mitigations (19)"

    !!! tip "General"
        1. **Strong tenancy model** — tenant IDs enforced at all layers (conversation store, vector DB, caches).
        2. Per-tenant or per-space indexes; strict filters on retrieval and prompt construction.
        3. **Session isolation** — robust auth-bound session IDs; no cross-user cache reuse for sensitive responses.
        4. Automated tests and red-teaming for cross-tenant bleed (e.g., "can I see another tenant's data?").Also, log any cross-tenant data access, even if benign, like if an index query returns another tenant's ID, even if filtered out, record it. Those breadcrumbs help investigate bleed incidents quickly (and prove to regulators you're monitoring for this)
        5. Clear incident playbooks for suspected tenant-boundary failures.
        6. Should "Fine grained authorization" as a key word be mentioned ?
        7. The data has been classified and redacted so that the authorized information can be responded to or transferred; this authorization must be implemented through specific alignment and guardrails.
        8. The solution should include a cycle for evaluating what the agent is responding with, for semantic analysis of responses, and evaluation of semantic tokens.

    !!! success "Tier 1 – Foundational"
        1. **Tenant ID enforcement at all layers** — Tenant and user identifiers enforced consistently across conversation stores, vector databases, KV caches, and prompt construction pipelines. No shared state across tenant boundaries without explicit, audited authorization. Scope: Build.
        2. **Per-tenant or per-space retrieval indexes** — Dedicated indexes or strict, validated tenant-scoped retrieval filters applied at query time. Retrieval results must never be returned without tenant scope validation, regardless of query structure. Scope: Build.
        3. **Auth-bound session isolation** — Session IDs cryptographically bound to authenticated user identity; no cross-user or cross-session cache reuse for responses containing user-submitted or retrieved content. Scope: Build.
        4. **Cross-tenant access logging** — All retrieval queries logged with tenant scope metadata. Any query that returns or touches another tenant's data — even if subsequently filtered — recorded for audit and incident investigation purposes. Scope: Build.

    !!! info "Tier 2 – Hardening"
        1. **Fine-grained authorization on retrieval and context construction** — Attribute-based access controls (ABAC) applied at the retrieval layer to enforce data-level permissions, not only tenant-level partitioning. Authorization decisions made at query time against the classification and ownership of each retrieved artifact, not only at ingestion. Scope: Build.
        2. **Data classification and redaction before context injection** — Retrieved content classified and redacted to the authorization level of the requesting user before inclusion in the context window. Guardrails and alignment checks applied to ensure only authorized content is surfaced in responses. Scope: Build.
        3. **Automated cross-tenant bleed testing** — Automated test suite covering cross-tenant retrieval scenarios — including attempts to access another tenant's index, inject cross-tenant context, or exploit session ID weaknesses — executed on every deployment. Scope: Build.
        4. **Incident playbooks for tenant boundary failures** — Defined detection, containment, and notification procedures for suspected cross-tenant data exposure, including criteria for triggering regulatory notification obligations. Scope: Build.

    !!! abstract "Tier 3 – Advanced"
        1. **Semantic response evaluation** — Continuous or sampled semantic analysis of model responses to detect cross-context bleed that bypasses structural filters — including cases where retrieved content from another tenant's context is paraphrased or embedded in a response rather than quoted directly. Scope: Build.
        2. **KV-cache isolation for multi-tenant serving** — For deployments sharing inference infrastructure, enforce KV-cache partitioning at the serving layer to prevent prompt leakage via cache side-channels, as demonstrated in the NDSS 2025 research on multi-tenant LLM serving. Scope: Build.
        3. **Red-teaming for multi-tenant isolation** — Structured adversarial evaluation of tenant boundary controls, including prompt injection attempts designed to extract cross-tenant context, session ID enumeration, and retrieval filter bypass techniques. Scope: Build.

=== ":material-sword-cross: Scenarios"

    A "team assistant" is backed by a single shared vector store. Developer A uploads design docs; Developer B from a different project (or customer) asks a question and is shown A's proprietary diagrams as part of the answer due to missing tenant scoping in the retrieval filter.

=== ":material-bug-outline: CVEs (1)"

    - **CVE-2025-6515** — The MCP SSE endpoint in oatpp-mcp returns an instance pointer as the session ID, which is not unique nor cryptographically secure.

=== ":material-book-open-variant: References (6)"

    - **Giskard – "Cross Session Leak** — when your AI assistant becomes a data breach" <https://www.giskard.ai/knowledge/cross-session-leak-when-your-ai-assistant-becomes-a-data-breach> Giskard+1
    - **NDSS 2025 – "I Know What You Asked** — Prompt Leakage via KV-Cache Sharing in Multi-Tenant LLM Serving" (NDSS page) <https://www.ndss-symposium.org/ndss-paper/i-know-what-you-asked-prompt-leakage-via-kv-cache-sharing-in-multi-tenant-llm-serving/>
    - NDSS Symposium
    - (PDF) <https://www.ndss-symposium.org/wp-content/uploads/2025-1772-paper.pdf> NDSS Symposium
    - NeurIPS 2025 - "Memory Injection Attacks on LLM Agents via Query-Only Interaction" <https://neurips.cc/virtual/2025/loc/san-diego/poster/118152>
    - **(PDF)- "INJECMEM** — Memory Injection Attack on LLM Agent Memory Systems" <https://openreview.net/pdf?id=QVX6hcJ2um>

## :material-scale-balance: Compliance frameworks

| Framework | Controls |
|---|---|
| [NIST AI RMF 1.0](https://doi.org/10.6028/NIST.AI.100-1) | `MP-2.3` `MS-2.5` `MS-2.6` `MG-2.2` |
| [ISO/IEC 42001:2023](https://www.iso.org/standard/81230.html) | `A.7.2` `A.6.2.3` `A.6.2.6` `8` |
| [EU AI Act](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689) | `Art. 10` `Art. 15` `Art. 17` |
| [MITRE ATLAS](https://atlas.mitre.org) | `AML.T0024` `AML.T0025` `AML.T0049` |

83 mappings to 24 frameworks in the [OWASP GenAI Security crosswalk](https://genai-security-project.github.io/crosswalk/) v4.0.0, most of them unreviewed proposals. [Every framework, with CSV export](https://akashtalole.github.io/AI-OWASP/grc.html?tab=frameworks&risk=DSGAI11) · [how the frameworks compare](../../governance/frameworks.md).

## :material-file-document-check-outline: OWASP Cheat Sheets

- [AI Agent Security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>

## :material-link-variant: Related risks across OWASP lists

:material-bug-outline: **CVEs:** [`CVE-2025-6515`](https://nvd.nist.gov/vuln/detail/CVE-2025-6515)

<div class="page-nav" markdown>
[:material-arrow-left: DSGAI10 Synthetic Data, Anonymization & Transformation Pitfalls](dsgai10.md){ .md-button } [:material-view-grid-outline: All Data Security Risks (DSGAI 2026)](index.md){ .md-button } [DSGAI12 Unsafe Natural-Language Data Gateways (LLM-to-SQL/Graph) :material-arrow-right:](dsgai12.md){ .md-button }
</div>

!!! quote "Source"
    Extracted from **[OWASP GenAI Data Security Risks & Mitigations 2026](https://genai.owasp.org/resource/owasp-genai-data-security-risks-mitigations-2026/)**, pages 59–62 ([PDF](https://genai.owasp.org/download/53429/#page=59)) — OWASP GenAI Security Project, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Text was extracted automatically; consult the original for figures and tables.
