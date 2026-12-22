---
title: DSGAI02 Agent Identity & Credential Exposure
description: AI agent pipelines generate a rapidly expanding surface of Non-Human Identities (NHIs) — service accounts, API keys, OAuth tokens, and tool credentials — that accumulate across orchestration layers with little lifecycle governance.
---

# DSGAI02 Agent Identity & Credential Exposure

<div class="risk-hero" style="--accent:#1c7ed6">
<div class="risk-hero__rank">#2</div>
<div class="risk-hero__body">
<div class="risk-hero__list">Data Security Risks (DSGAI 2026)</div>
<p>AI agent pipelines generate a rapidly expanding surface of Non-Human Identities (NHIs) — service accounts, API keys, OAuth tokens, and tool credentials — that accumulate across orchestration layers with little lifecycle governance.</p>
<div class="risk-hero__stats"><span class="stat"><b>14</b> mitigations</span><span class="stat"><b>3</b> CVEs</span></div>
</div>
</div>

## :material-text-box-outline: Description

AI agent pipelines generate a rapidly expanding surface of Non-Human Identities (NHIs) — service accounts, API keys, OAuth tokens, and tool credentials — that accumulate across orchestration layers with little lifecycle governance. The core vulnerability is one of architectural mismatch: three-legged OAuth flows were designed around human consent, where a user actively delegates a bounded scope to an application at a known moment in time. When the same flows are bolted onto autonomous agents, that human-in-the-loop consent signal disappears, yet the granted scope often does not. Agents routinely inherit their human operator's full OAuth token — including permissions far beyond what any single task requires — and that over-provisioned credential then propagates downstream to sub-agents, tool calls, and memory retrievals without re-scoping or re-verification. In multi-agent ecosystems, agents may share credentials entirely, removing any meaningful identity boundary between them. The result is NHI sprawl: dozens of long-lived, broadly scoped credentials attached to agents whose task context has long since changed, creating persistent exfiltration paths into training datasets, vector stores, system prompts, and model registries that are difficult to audit and slow to revoke.

## :material-view-dashboard-outline: Breakdown

=== ":material-incognito: Attacker"

    Adversaries targeting agent identity and credential exposure operate across a spectrum from opportunistic credential harvesters to sophisticated actors who understand the structural weaknesses of agentic OAuth architectures. At the most accessible end, an attacker who compromises any single integration point — a sub-agent, a tool endpoint, a retrieved document containing a prompt injection payload — inherits whatever credentials that component holds. Because agents routinely carry over-provisioned, long-lived tokens inherited from human operators, a single point of compromise frequently yields data-tier access far exceeding what the targeted component was intended to have.

    The attacker does not need to breach the core AI system; they need only reach the weakest credential boundary in the chain. More sophisticated adversaries specifically target NHI sprawl as an attack surface — enumerating service accounts, API keys, and OAuth tokens accumulated across orchestration layers through credential scanning, token interception on unencrypted internal traffic, or exploitation of secrets embedded in prompts, logs, and memory contexts. In multi-agent ecosystems, attackers who understand the absence of per-agent identity can exploit shared credentials to move laterally across agent boundaries without triggering identity-based detection, since all actions appear to originate from the same broadly scoped token.

    The OAuth architectural mismatch is itself an exploitable property: because three-legged OAuth grants in agentic contexts cannot be meaningfully consented to or predicted at authorization time, attackers can manipulate agent behavior at runtime — through prompt injection or tool poisoning — to invoke scopes that were granted speculatively but never intended for the task being executed.

=== ":material-flash-alert-outline: Impact"

    Exfiltration of training datasets, embeddings, and system prompts; compliance breaches; sprawling incident response across an NHI inventory that may not be fully known; reputational damage where reconstructed data surfaces externally.

=== ":material-shield-check-outline: Mitigations (14)"

    !!! tip "General"
        1. **Per-agent identity issuance** — Every agent — including ephemeral and sub-agents — must have its own distinct, cryptographically verifiable identity. Strong PKI-backed agent IDs and signed requests prevent credential sharing and enable precise attribution of actions to a specific agent identity at a specific point in time.
        2. **Task-scoped permissions over inherited scope** — Break the credential inheritance chain. Agents should receive the minimum OAuth scope required for their current task, issued at task invocation and expiring at task completion. Human operator tokens must never be forwarded to agents or sub-agents directly.
        3. **Fixing the OAuth architectural mismatch** — Replace human-consent OAuth flows in agentic contexts with machine-to-machine credential patterns (client credentials flow, workload identity federation, or purpose-built agent identity frameworks) that do not depend on a human delegation event and that enforce scope at issuance rather than relying on downstream restraint.
        4. **NHI lifecycle governance** — Maintain a real-time inventory of all agent credentials — including dynamically spawned sub-agent identities. Enforce short TTLs, automated rotation, and immediate revocation on task completion. No long-lived tokens in agent tool chains.
        5. **Secret hygiene** — Use vaults for all credentials; enforce rotation policies; ensure no secrets are embedded in prompts, memory contexts, or logs.
        6. **Isolation of agent memory and retrieval contexts** — Agent memory and vector retrieval scopes must be bounded per-agent and per-task. Cross-agent memory access requires explicit, logged authorization.
        7. **Monitoring & behavior detection** — Maintain immutable access logs for all agent-driven data access events. Detect abnormal credential usage patterns — including unusual retrieval volumes, cross-tier access, or tool invocations inconsistent with the agent's declared task scope.

    !!! success "Tier 1 – Foundational"
        1. **Identity & Access** — Least privilege (PoLP); fine-grained RBAC/ABAC; short-lived tokens; mTLS; just-in-time access. Scope: Buy and Build.
        2. **Secret Hygiene** — Use vaults for secrets, enforce rotation, and ensure no secrets are exposed in prompts or logs. Scope: Buy and Build.
        3. **Monitoring** — Maintain immutable access logs for all agent data access events. Scope: Buy and Build.

    !!! info "Tier 2 – Hardening"
        1. **Task-Scoped OAuth** — Replace inherited operator tokens with task-scoped, time-bound credentials issued at invocation. Implement JIT access granting temporary, scoped tool/data permissions only for the duration of a specific task. Scope: Buy and Build.
        2. **NHI Inventory** — Establish continuous discovery and lifecycle tracking of all non-human identities across the agent tool chain. Scope: Build.
        3. **Monitoring** — Implement anomaly detection on access patterns to detect unusual, scraping, or credential-misuse behavior. Scope: Build.

    !!! abstract "Tier 3 – Advanced"
        1. **Agent Identity Infrastructure** — Implement strong PKI-backed agent IDs and signed requests for all agents operating in multi-agent ecosystems. Require per-agent identities at issuance, enforce scoped tool/data permissions, and isolate agent memory and retrieval contexts per identity. Replace three-legged OAuth consent flows in autonomous contexts with machine-to-machine identity patterns (workload identity federation or equivalent) that do not presuppose human delegation. Scope: Buy and Build.

=== ":material-sword-cross: Scenarios"

    An orchestration agent is provisioned with a developer's OAuth token to access a document retrieval tool. The token carries read/write scope across the entire data tier. A sub-agent spawned mid-workflow inherits the same token without re-scoping. An attacker who compromises the sub-agent — via prompt injection in a retrieved document — now holds a credential with full data-tier access, downloads vector store snapshots, and reconstructs sensitive content from embeddings before the token's manual rotation cycle triggers.

=== ":material-bug-outline: CVEs (3)"

    - No specific universal CVE; Hugging Face Spaces incident shows real-world secret/token exposure paths into AI data. The Hacker News+1
    - **CVE-2025-54795** — An error in command parsing makes it possible to bypass the Claude Code confirmation prompt to trigger execution of an untrusted command. More details: <https://www.wiz.io/vulnerability-database/cve/cve-2025-54795> For broader identity-based privilege abuse patterns — including human operator privilege escalation, role confusion attacks, and cross-tenant identity bleed — see cross-reference: [ASI03](../../agentic/top10/asi03.md "Identity and Privilege Abuse") — Identity & Privilege
    - **Abuse (OWASP GenAI Security Project - Agentic Top 10)**

## :material-scale-balance: Compliance frameworks

| Framework | Controls |
|---|---|
| [NIST AI RMF 1.0](https://doi.org/10.6028/NIST.AI.100-1) | `GV-1.6` `MP-2.3` `MS-2.5` `MG-2.2` |
| [ISO/IEC 42001:2023](https://www.iso.org/standard/81230.html) | `A.6.2.3` `A.6.1.2` `A.3.3` `5` |
| [EU AI Act](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689) | `Art. 9` `Art. 15` `Art. 17` |
| [MITRE ATLAS](https://atlas.mitre.org) | `AML.T0016` `AML.T0024` `AML.T0049` |

100 mappings to 24 frameworks in the [OWASP GenAI Security crosswalk](https://genai-security-project.github.io/crosswalk/) v4.0.0, most of them unreviewed proposals. [Every framework, with CSV export](https://akashtalole.github.io/AI-OWASP/grc.html?tab=frameworks&risk=DSGAI02) · [how the frameworks compare](../../governance/frameworks.md).

## :material-file-document-check-outline: OWASP Cheat Sheets

- [AI Agent Security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [MCP (Model Context Protocol) Security](https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [Verifying Third-Party Agent Execution Evidence](https://cheatsheetseries.owasp.org/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [AML and Sanctions Compliance for AI Agent Payments](https://cheatsheetseries.owasp.org/cheatsheets/AML_Sanctions_AI_Agent_Payments_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>

## :material-link-variant: Related risks across OWASP lists

[ASI03 · Identity and Privilege Abuse](../../agentic/top10/asi03.md){ .chip .chip--agentic }

:material-bug-outline: **CVEs:** [`CVE-2025-54795`](https://nvd.nist.gov/vuln/detail/CVE-2025-54795)

<div class="page-nav" markdown>
[:material-arrow-left: DSGAI01 Sensitive Data Leakage](dsgai01.md){ .md-button } [:material-view-grid-outline: All Data Security Risks (DSGAI 2026)](index.md){ .md-button } [DSGAI03 Shadow AI & Unsanctioned Data Flows :material-arrow-right:](dsgai03.md){ .md-button }
</div>

!!! quote "Source"
    Extracted from **[OWASP GenAI Data Security Risks & Mitigations 2026](https://genai.owasp.org/resource/owasp-genai-data-security-risks-mitigations-2026/)**, pages 20–23 ([PDF](https://genai.owasp.org/download/53429/#page=20)) — OWASP GenAI Security Project, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Text was extracted automatically; consult the original for figures and tables.
