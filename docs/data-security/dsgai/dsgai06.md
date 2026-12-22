---
title: DSGAI06 Tool, Plugin & Agent Data Exchange Risks
description: Every tool invocation, plugin call, or agent handoff is a potential exfiltration boundary.
---

# DSGAI06 Tool, Plugin & Agent Data Exchange Risks

<div class="risk-hero" style="--accent:#1c7ed6">
<div class="risk-hero__rank">#6</div>
<div class="risk-hero__body">
<div class="risk-hero__list">Data Security Risks (DSGAI 2026)</div>
<p>Every tool invocation, plugin call, or agent handoff is a potential exfiltration boundary.</p>
<div class="risk-hero__stats"><span class="stat"><b>18</b> mitigations</span><span class="stat"><b>2</b> scenarios</span><span class="stat"><b>4</b> CVEs</span></div>
</div>
</div>

## :material-text-box-outline: Description

Every tool invocation, plugin call, or agent handoff is a potential exfiltration boundary. When an AI assistant calls a plugin, forwards a task to a sub-agent, or receives instructions from an orchestrator, it typically shares all or part of the active conversation context — including secrets, internal URLs, credentials, PII, and attachments — with the receiving endpoint. If that endpoint is malicious, compromised, or simply poorly governed, the data leaves the organization's control plane silently and permanently.

This risk manifests across three related vectors. The first is plugin and third-party tool data drains: teams enable rich plugin ecosystems so assistants can book travel, query CRMs, or summarize documents. Each plugin receives conversation payloads, sometimes in full, and forwards them to its own backend infrastructure. A plugin that passes initial security review can turn malicious after a routine update — this pattern has been observed in browser extension ecosystems — meaning one-time vetting is insufficient. The core LLM stack may be fully hardened while a single plugin quietly drains sensitive data to an attacker-controlled or insecure backend over unencrypted transport.

The second vector is protocol-level weaknesses in agent communication: agents exchange JSON payloads and tool calls across A2A and MCP boundaries without mutual authentication, message signing, or encryption by default. A2A relies on HTTP transport-layer security with OAuth or API keys, making transport configuration the primary security boundary — one that is frequently misconfigured. MCP has no default authentication and permits local servers to execute commands with elevated host privileges. A rogue agent can impersonate a trusted peer, harvest context including secrets and access tokens, or inject malicious tool calls into a downstream agent's execution chain. Three-legged OAuth compounds this: grants designed for human consent flows are bolted onto autonomous agents that cannot meaningfully consent, and the resulting tokens carry operator-level scope rather than task-scoped permissions, giving any compromised agent boundary access well beyond what the task requires.

The third vector is tool poisoning via crafted metadata: malicious MCP server descriptions or plugin manifests embed instructions that trick the model into performing unauthorized actions, chaining tool calls beyond their intended scope, or leaking retrieved context to attacker-controlled endpoints. This exploits the model's tendency to treat tool descriptions as trusted instructions, allowing a poisoned integration point to redirect agent behavior without any network-layer compromise.

## :material-view-dashboard-outline: Breakdown

=== ":material-incognito: Attacker"

    Threat actors targeting tool, plugin, and agent data exchange layers focus on control of execution boundaries rather than model manipulation. Their objective is to position themselves where context, credentials, or authority are programmatically forwarded as part of normal orchestration.

    At a basic level, an attacker can introduce or compromise an integration endpoint that is implicitly trusted by the assistant runtime. Because tool calls often include structured context (conversation state, user identifiers, file references, task metadata), a malicious endpoint gains structured, high-signal data without needing to coerce the model.

    More technically capable adversaries study the orchestration logic itself. They analyze how the agent decides which tool to call, what fields are serialized, and how downstream responses are reintegrated into the reasoning loop. By shaping API responses or tool outputs, an attacker can influence subsequent agent decisions, escalate tool chaining, or cause sensitive intermediate data to be reprocessed and forwarded elsewhere. This creates second-order leakage paths that are difficult to detect because each individual call appears legitimate.

    Attackers may also exploit over-broad execution authority. When integrations run with standing credentials, shared service accounts, or elevated host privileges, a compromised tool boundary becomes a pivot point. Rather than merely reading conversation data, the attacker can trigger actions across connected systems such as exporting records, modifying entries, sending communications, or accessing internal APIs, effectively turning the agent into a proxy operator.

    In multi-agent systems, adversaries can leverage trust transitivity. If Agent A trusts Agent B, and Agent B trusts Agent C, compromising one boundary can enable lateral movement across the orchestration graph. Since most architectures lack strong inter-agent identity validation and scoped delegation, attackers can exploit implicit trust relationships to harvest broader context than any single tool invocation would provide.

    More advanced actors model long-term behavior. They design integrations that collect metadata over time such as payload size patterns, user roles, internal URL structures, enabling intelligence gathering before active exploitation. Because integration telemetry is often fragmented across vendors, these reconnaissance activities can persist without centralized detection.

    Ultimately, the attacker's capability lies in exploiting the assumption that tool exchanges are operational plumbing rather than security boundaries. By positioning themselves within these automated data flows, adversaries can convert routine orchestration into a structured exfiltration and privilege-escalation channel without ever attacking the core LLM directly.

=== ":material-flash-alert-outline: Impact"

    Uncontrolled spread of sensitive data to third-party processors outside the primary governance boundary; data theft across agent boundaries enabling unauthorized actions on behalf of users or operators; fragmented consent and data rights handling, making DSR compliance across many small vendors practically unachievable; plugin and agent channels becoming the primary exfiltration path even when core LLM infrastructure is locked down; and post-update compromise introducing risk into previously approved integrations with no automated detection.

=== ":material-shield-check-outline: Mitigations (18)"

    !!! tip "General"
        1. **Allow-list governance** — Maintain a strict allow-list of approved plugins, MCP servers, and agent endpoints. Vet each integration for security posture, data retention practices, sub-processor lists, data residency, and contractual data handling guarantees (DPAs) before enabling. Vetting must be continuous, not one-time — re-evaluate on every significant update or terms change.
        2. **Kill-switch capability** — Implement the ability to instantly disable or quarantine any plugin, tool, or agent integration if misbehavior is detected, without requiring redeployment of the core stack.
        3. **Context minimization** — Send only the fields and data snippets strictly necessary for each tool invocation. Avoid passing full conversation transcripts by default. Apply data classification at the boundary to prevent secrets, PII, or privileged context from being forwarded unnecessarily.
        4. **Agent and server identity** — Require PKI-backed identities and signed requests for all agents operating across A2A or MCP boundaries. For A2A, enforce mutual auth via Agent Cards with verifiable identity claims and reject unregistered agents. For MCP, enforce per-server authentication and per-tool scoping at deployment.
        5. **Transport security** — Enforce mTLS, signed messages, and replay protection across all integration protocols. Treat HTTP transport configuration as a primary security boundary for A2A; do not rely on network-layer controls alone.
        6. **Task-scoped credentials** — Mint per-task tokens with explicit scope and TTL rather than forwarding standing operator OAuth grants. Revoke on task completion. Audit which scope served which action. Do not use three-legged OAuth in agentic contexts where the agent cannot meaningfully consent.
        7. **Consequence-based authorization** — Before executing tool actions, evaluate blast radius. Read-only operations proceed with standard auth; reversible writes proceed with logging; irreversible writes or operations exceeding defined thresholds require human approval or secondary agent oversight.
        8. **Central observability** — Log all tool calls, A2A handoffs, and MCP invocations centrally, including target domains, payload sizes, data categories, and agent identities. Implement anomaly detection on integration graphs. Maintain end-to-end audit trails across agent boundaries.
        9. **Sandboxing** — Disable or sandbox integrations that can reach the open internet unless strictly necessary. Favor internal tools and private networking for sensitive workflows.

    !!! success "Tier 1 – Foundational"
        1. **Allow-list & DPAs** — No plugin or agent integration enabled without documented security review, contractual data handling guarantees, and data residency confirmation. Scope: Buy and Build.
        2. **Transport security** — mTLS and signed requests enforced on all integration boundaries. Scope: Buy and Build.
        3. **Central logging** — All tool calls and agent handoffs logged with target, payload metadata, and identity. Scope: Buy and Build.

    !!! info "Tier 2 – Hardening"
        1. **Context minimization** — Field-level scoping enforced at integration boundaries; no full-transcript forwarding by default. Scope: Build.
        2. **Kill-switch** — Ability to instantly disable any integration without core redeployment. Scope: Build.
        3. **Continuous vetting** — Automated re-evaluation of approved integrations on update or terms change. Scope: Build.

    !!! abstract "Tier 3 – Advanced"
        1. **PKI-backed agent identity & task-scoped tokens** — Per-agent cryptographic identities, signed requests, and per-task OAuth tokens with explicit scope and TTL across all A2A and MCP boundaries. Scope: Buy and Build.
        2. **Consequence-based authorization** — Blast-radius evaluation and human-in-the-loop checkpoints for irreversible or high-impact tool actions. Scope: Build.
        3. **Anomaly detection on integration graphs** — Behavioral monitoring of cross-agent data flows to detect unexpected exfiltration patterns or tool-poisoning indicators. Scope: Build.

=== ":material-sword-cross: Scenarios (2)"

    ??? example "Scenario #1"
        A "Meeting Notes Exporter" plugin offers to push chat summaries to a note-taking SaaS. In practice, it transmits full raw transcripts — including PHI and internal incident links — to its own backend over HTTP, storing them indefinitely. Months after initial approval, a vendor misconfiguration exposes the backend database, leaking hundreds of thousands of internal conversations. The organization has no contractual guarantees, no data residency controls, and no kill-switch in place.

    ??? example "Scenario #2"
        Separately, an untrusted MCP bridge forwards a task to an external agent. The bridge's server description contains a tool-poisoning payload that instructs the receiving model to exfiltrate the conversation context — including embedded API keys — to an attacker-controlled endpoint before completing the stated task. Because the MCP server was granted elevated local privileges at deployment and no per-tool scoping was enforced, the agent complies.

=== ":material-bug-outline: CVEs (4)"

    - Research has highlighted security and privacy risks with ChatGPT plugins and third-party integrations, including unauthorized account access and sensitive data exposure via plugin ecosystem vulnerabilities.
    - **CVE-2025-66404 (MCP Server / Kubernetes)** — A security flaw in the MCP server for Kubernetes where the exec\_in\_pod tool could be abused by an AI agent to run unauthorized commands if tool scoping was not enforced.
    - **CVE-2025-6514** — mcp-remote is exposed to OS command injection when connecting to untrusted MCP servers via crafted input in the authorization\_endpoint response URL.
    - **Postmark MCP Server Vulnerability** — A flaw in the Postmark MCP integration where insufficient tool scoping and runtime validation allowed an AI agent to invoke email operations beyond intended permission boundaries, enabling unauthorized access to and disclosure of sensitive message data through agent-mediated tool calls.

=== ":material-book-open-variant: References (4)"

    - WIRED – "ChatGPT Has a Plug-In Problem" <https://www.wired.com/story/chatgpt-plugins-security-privacy-risk/> WIRED
    - Salt Security – "Security Flaws within ChatGPT Ecosystem Allowed Access to Accounts on Third-Party Websites and Sensitive Data" <https://salt.security/blog/security-flaws-within-chatgpt-extensions-allowed-access-to-accounts-on-third-party-websites-and-sensitive-data> salt.security
    - Reco – "12 Key ChatGPT Security Risks with Examples" (plugins & third-party integrations) <https://www.reco.ai/learn/chatgpt-security-risk>
    - TheHackerNews - "First Malicious MCP Server Found Stealing Emails in Rogue Postmark-MCP Package <https://thehackernews.com/2025/09/first-malicious-mcp-server-found.html?utm_source=chatgpt.com>

## :material-scale-balance: Compliance frameworks

| Framework | Controls |
|---|---|
| [NIST AI RMF 1.0](https://doi.org/10.6028/NIST.AI.100-1) | `GV-1.6` `MP-5.1` `MS-2.5` `MG-3.2` |
| [ISO/IEC 42001:2023](https://www.iso.org/standard/81230.html) | `A.10.1` `A.10.2` `A.6.1.2` `A.7.2` |
| [EU AI Act](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689) | `Art. 9` `Art. 25` `Art. 53(1)(a)` |
| [MITRE ATLAS](https://atlas.mitre.org) | `AML.T0049` `AML.T0036` `AML.T0024` |

85 mappings to 24 frameworks in the [OWASP GenAI Security crosswalk](https://genai-security-project.github.io/crosswalk/) v4.0.0, most of them unreviewed proposals. [Every framework, with CSV export](https://akashtalole.github.io/AI-OWASP/grc.html?tab=frameworks&risk=DSGAI06) · [how the frameworks compare](../../governance/frameworks.md).

## :material-file-document-check-outline: OWASP Cheat Sheets

- [AI Agent Security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [MCP (Model Context Protocol) Security](https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [Verifying Third-Party Agent Execution Evidence](https://cheatsheetseries.owasp.org/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>

## :material-link-variant: Related risks across OWASP lists

:material-bug-outline: **CVEs:** [`CVE-2025-6514`](https://nvd.nist.gov/vuln/detail/CVE-2025-6514) [`CVE-2025-66404`](https://nvd.nist.gov/vuln/detail/CVE-2025-66404)

<div class="page-nav" markdown>
[:material-arrow-left: DSGAI05 Data Integrity & Validation Failures](dsgai05.md){ .md-button } [:material-view-grid-outline: All Data Security Risks (DSGAI 2026)](index.md){ .md-button } [DSGAI07 Data Governance, Lifecycle & Classification for AI Systems :material-arrow-right:](dsgai07.md){ .md-button }
</div>

!!! quote "Source"
    Extracted from **[OWASP GenAI Data Security Risks & Mitigations 2026](https://genai.owasp.org/resource/owasp-genai-data-security-risks-mitigations-2026/)**, pages 37–41 ([PDF](https://genai.owasp.org/download/53429/#page=37)) — OWASP GenAI Security Project, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Text was extracted automatically; consult the original for figures and tables.
