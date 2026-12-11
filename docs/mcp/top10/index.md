---
title: OWASP MCP Top 10 (2025)
description: Securing Model Context Protocol servers you build and third-party MCP servers you connect to.
---

# OWASP MCP Top 10 (2025)

<div class="meta-row" style="--accent:#0ca678"><span class="pill">MCP Security</span><span class="pill pill--ghost">v0.1 beta</span><span class="pill pill--ghost">Published 2025-11-21</span><span class="pill pill--ghost">Snapshot 2026-07-29</span><span class="pill pill--ghost">8,281 words</span></div>

[:material-open-in-new: Project page](https://owasp.org/projects/mcp-top-10?tab=top10){ .md-button .md-button--primary } [:material-github: Source on GitHub](https://github.com/OWASP/www-project-mcp-top-10){ .md-button }

??? info "About the MCP Top 10"
    As AI systems become increasingly integrated into software supply chains, enterprise applications, and security infrastructure, the need for structured, secure, and interpretable model interaction layers is paramount. The Model Context Protocol (MCP) is emerging as a framework to define the operational, contextual, and behavioral boundaries of AI models. However, with the power and flexibility of MCPs comes a new class of vulnerabilities and attack surfaces that remain underexplored. This OWASP Top 10 for MCP outlines the most critical security concerns arising in the lifecycle of MCP-enabled systems—spanning from model misbinding, context spoofing, and prompt-state manipulation to insecure memory references and covert channel abuse. These risks are amplified in scenarios involving agentic AI, model chaining, multi-modal orchestration, and dynamic role assignment. By mapping the top 10 MCP-related vulnerabilities and offering concrete recommendations for secure design, implementation, and auditing practices, this project aims to equip AI developers, ML engineers, and security practitioners with the insights necessary to build context-aware and attack-resilient AI systems. The OWASP MCP Top 10 will serve as a living document, evolving alongside the pace of AI model capability and protocol innovation—anchored in real-world threats, research findings, and industry feedback.

## :material-progress-check: Project status

<div class="roadmap">
<div class="rm-step rm-step--done"><b>1</b><strong>Drafting</strong><span>Create an initial draft of requirements that cover the industry aspects.</span></div>
<div class="rm-step rm-step--done"><b>2</b><strong>Community Review and Feedback</strong><span>Publish the draft in a public repository for the community to review. Inputs from the community</span></div>
<div class="rm-step rm-step--current"><b>3</b><strong>Beta Release and Pilot Testing</strong><span>Release a “beta” version of MCP Top 10. Gather feedback on usability and coverage.</span><em>we are here</em></div>
<div class="rm-step rm-step--todo"><b>4</b><strong>Final Release</strong><span>Incorporate feedback from pilot testing.</span></div>
<div class="rm-step rm-step--todo"><b>5</b><strong>Continuous Improvement & Next Release in October 2026</strong><span>Periodically release updated versions</span></div>
</div>

!!! note "Naming differences between the project pages"
    - **MCP06** is **Intent Flow Subversion** on its entry page and the project index; the [Top10 tab](https://owasp.org/projects/mcp-top-10?tab=top10) still calls it **Prompt Injection via Contextual Payloads**.

## :material-view-grid-outline: The list at a glance

<div class="grid cards risk-grid" markdown>

-   <span class="rank" style="--accent:#0ca678">01</span> __[Token Mismanagement & Secret Exposure](mcp01.md)__

    <small class="risk-id">MCP01:2025</small>

    ---

    Hard-coded credentials, long-lived tokens, and secrets stored in model memory or protocol logs can expose sensitive environments to unauthorized access.

-   <span class="rank" style="--accent:#0ca678">02</span> __[Privilege Escalation via Scope Creep](mcp02.md)__

    <small class="risk-id">MCP02:2025</small>

    ---

    Temporary or loosely defined permissions within MCP servers often expand over time, granting agents excessive capabilities.

-   <span class="rank" style="--accent:#0ca678">03</span> __[Tool Poisoning](mcp03.md)__

    <small class="risk-id">MCP03:2025</small>

    ---

    Tool poisoning occurs when an adversary compromises the tools, plugins, or their outputs that an AI model depends on - injecting malicious, misleading, or biased context to manipulate model behavior.

-   <span class="rank" style="--accent:#0ca678">04</span> __[Software Supply Chain Attacks & Dependency Tampering](mcp04.md)__

    <small class="risk-id">MCP04:2025</small>

    ---

    MCP environments rely heavily on third-party components — SDKs, connectors, protocol servers, vector database clients, plugins, and model-side tool integrations.

-   <span class="rank" style="--accent:#0ca678">05</span> __[Command Injection & Execution](mcp05.md)__

    <small class="risk-id">MCP05:2025</small>

    ---

    Command injection occurs when an AI agent constructs and executes system commands, shell scripts, API calls, or code snippets using untrusted input whether from user prompts, retrieved context, or third-party data sources without…

-   <span class="rank" style="--accent:#0ca678">06</span> __[Intent Flow Subversion](mcp06.md)__

    <small class="risk-id">MCP06:2025</small>

    ---

    The Model Context Protocol enables agents to retrieve complex context that can act as a secondary instruction channel.

-   <span class="rank" style="--accent:#0ca678">07</span> __[Insufficient Authentication & Authorization](mcp07.md)__

    <small class="risk-id">MCP07:2025</small>

    ---

    Inadequate authentication and authorization occur when MCP servers, tools, or agents fail to properly verify identities or enforce access controls during interactions.

-   <span class="rank" style="--accent:#0ca678">08</span> __[Lack of Audit and Telemetry](mcp08.md)__

    <small class="risk-id">MCP08:2025</small>

    ---

    Limited telemetry from MCP servers and agents impedes investigation and incident response. Maintain detailed logs of tool invocations, context changes, and user-agent interactions with immutable audit trails.

-   <span class="rank" style="--accent:#0ca678">09</span> __[Shadow MCP Servers](mcp09.md)__

    <small class="risk-id">MCP09:2025</small>

    ---

    “Shadow MCP Servers” refer to unapproved or unsupervised deployments of Model Context Protocol instances that operate outside the organization’s formal security governance.Much like Shadow IT, these rogue MCP nodes are often spun…

-   <span class="rank" style="--accent:#0ca678">10</span> __[Context Injection & Over-Sharing](mcp10.md)__

    <small class="risk-id">MCP10:2025</small>

    ---

    In the Model Context Protocol (MCP), “context” represents the working memory that stores prompts, retrieved data, and intermediate outputs across agents or sessions.

</div>

## :material-chart-bar: Depth of guidance per risk

Number of items the source gives for each risk (bars are relative to the largest value in the column).

| # | Risk | Checks | Mitigations | Detection | Scenarios |
|---|---|---|---|---|---|
| 1 | [MCP01 Token Mismanagement & Secret Exposure](mcp01.md) | <span class="bar-num">5</span><span class="bar"><span style="width:42%;background:#0ca678"></span></span> | <span class="bar-num">5</span><span class="bar"><span style="width:62%;background:#0ca678"></span></span> | <span class="bar-num">0</span><span class="bar"><span style="width:0%;background:#0ca678"></span></span> | <span class="bar-num">3</span><span class="bar"><span style="width:60%;background:#0ca678"></span></span> |
| 2 | [MCP02 Privilege Escalation via Scope Creep](mcp02.md) | <span class="bar-num">6</span><span class="bar"><span style="width:50%;background:#0ca678"></span></span> | <span class="bar-num">8</span><span class="bar"><span style="width:100%;background:#0ca678"></span></span> | <span class="bar-num">0</span><span class="bar"><span style="width:0%;background:#0ca678"></span></span> | <span class="bar-num">3</span><span class="bar"><span style="width:60%;background:#0ca678"></span></span> |
| 3 | [MCP03 Tool Poisoning](mcp03.md) | <span class="bar-num">6</span><span class="bar"><span style="width:50%;background:#0ca678"></span></span> | <span class="bar-num">6</span><span class="bar"><span style="width:75%;background:#0ca678"></span></span> | <span class="bar-num">5</span><span class="bar"><span style="width:71%;background:#0ca678"></span></span> | <span class="bar-num">4</span><span class="bar"><span style="width:80%;background:#0ca678"></span></span> |
| 4 | [MCP04 Software Supply Chain Attacks & Dependency Tampering](mcp04.md) | <span class="bar-num">9</span><span class="bar"><span style="width:75%;background:#0ca678"></span></span> | <span class="bar-num">6</span><span class="bar"><span style="width:75%;background:#0ca678"></span></span> | <span class="bar-num">5</span><span class="bar"><span style="width:71%;background:#0ca678"></span></span> | <span class="bar-num">5</span><span class="bar"><span style="width:100%;background:#0ca678"></span></span> |
| 5 | [MCP05 Command Injection & Execution](mcp05.md) | <span class="bar-num">12</span><span class="bar"><span style="width:100%;background:#0ca678"></span></span> | <span class="bar-num">6</span><span class="bar"><span style="width:75%;background:#0ca678"></span></span> | <span class="bar-num">7</span><span class="bar"><span style="width:100%;background:#0ca678"></span></span> | <span class="bar-num">2</span><span class="bar"><span style="width:40%;background:#0ca678"></span></span> |
| 6 | [MCP06 Intent Flow Subversion](mcp06.md) | <span class="bar-num">4</span><span class="bar"><span style="width:33%;background:#0ca678"></span></span> | <span class="bar-num">5</span><span class="bar"><span style="width:62%;background:#0ca678"></span></span> | <span class="bar-num">0</span><span class="bar"><span style="width:0%;background:#0ca678"></span></span> | <span class="bar-num">2</span><span class="bar"><span style="width:40%;background:#0ca678"></span></span> |
| 7 | [MCP07 Insufficient Authentication & Authorization](mcp07.md) | <span class="bar-num">9</span><span class="bar"><span style="width:75%;background:#0ca678"></span></span> | <span class="bar-num">7</span><span class="bar"><span style="width:88%;background:#0ca678"></span></span> | <span class="bar-num">5</span><span class="bar"><span style="width:71%;background:#0ca678"></span></span> | <span class="bar-num">4</span><span class="bar"><span style="width:80%;background:#0ca678"></span></span> |
| 8 | [MCP08 Lack of Audit and Telemetry](mcp08.md) | <span class="bar-num">8</span><span class="bar"><span style="width:67%;background:#0ca678"></span></span> | <span class="bar-num">8</span><span class="bar"><span style="width:100%;background:#0ca678"></span></span> | <span class="bar-num">5</span><span class="bar"><span style="width:71%;background:#0ca678"></span></span> | <span class="bar-num">4</span><span class="bar"><span style="width:80%;background:#0ca678"></span></span> |
| 9 | [MCP09 Shadow MCP Servers](mcp09.md) | <span class="bar-num">8</span><span class="bar"><span style="width:67%;background:#0ca678"></span></span> | <span class="bar-num">8</span><span class="bar"><span style="width:100%;background:#0ca678"></span></span> | <span class="bar-num">5</span><span class="bar"><span style="width:71%;background:#0ca678"></span></span> | <span class="bar-num">4</span><span class="bar"><span style="width:80%;background:#0ca678"></span></span> |
| 10 | [MCP10 Context Injection & Over-Sharing](mcp10.md) | <span class="bar-num">8</span><span class="bar"><span style="width:67%;background:#0ca678"></span></span> | <span class="bar-num">8</span><span class="bar"><span style="width:100%;background:#0ca678"></span></span> | <span class="bar-num">0</span><span class="bar"><span style="width:0%;background:#0ca678"></span></span> | <span class="bar-num">2</span><span class="bar"><span style="width:40%;background:#0ca678"></span></span> |

## :material-map-marker-radius-outline: Where each risk sits

Where in an MCP deployment each risk takes effect, following a request from the agent to the server. <small>(Editorial placement by this guide, not part of the OWASP source.)</small>

<div class="zone-map" style="--accent:#0ca678" markdown>
<div class="zone-row zone-row--flow" markdown>
<div class="zone" markdown>
<div class="zone__title">Host / client (the agent)</div>

[**MCP06** Intent Flow Subversion](mcp06.md){ .zone__risk }
[**MCP10** Context Injection & Over-Sharing](mcp10.md){ .zone__risk }

</div>
<div class="zone" markdown>
<div class="zone__title">Connection and credentials</div>

[**MCP07** Insufficient Authentication & Authorization](mcp07.md){ .zone__risk }
[**MCP01** Token Mismanagement & Secret Exposure](mcp01.md){ .zone__risk }

</div>
<div class="zone" markdown>
<div class="zone__title">MCP server and its tools</div>

[**MCP03** Tool Poisoning](mcp03.md){ .zone__risk }
[**MCP02** Privilege Escalation via Scope Creep](mcp02.md){ .zone__risk }
[**MCP05** Command Injection & Execution](mcp05.md){ .zone__risk }

</div>
</div>
<div class="zone-lane">across the whole deployment</div>
<div class="zone-row zone-row--cross" markdown>
<div class="zone" markdown>
<div class="zone__title">Build and supply chain</div>

[**MCP04** Software Supply Chain Attacks & Dependency Tampering](mcp04.md){ .zone__risk }

</div>
<div class="zone" markdown>
<div class="zone__title">Organisation and operations</div>

[**MCP09** Shadow MCP Servers](mcp09.md){ .zone__risk }
[**MCP08** Lack of Audit and Telemetry](mcp08.md){ .zone__risk }

</div>
</div>
</div>

## :material-shield-lock-outline: Recommended controls in the project repository

The project repository also holds community-contributed *recommended controls*. Each maps itself onto the Top 10; the matrix shows that self-reported coverage. They are not part of the ranked list, and each is tied to a specific open-source implementation.

<span class="dot dot--strong"></span> addressed &nbsp; <span class="dot dot--gap"></span> stated as not addressed &nbsp; <small>(hover a dot for the mechanism)</small>

| Risk | [Client-Side Tool Risk Gating for MCP Hosts](https://github.com/OWASP/www-project-mcp-top-10/blob/main/2025/recommended-controls/Client-Side-Tool-Risk-Gating.md) | [MCPS — Cryptographic Security Layer for MCP](https://github.com/OWASP/www-project-mcp-top-10/blob/main/2025/recommended-controls/MCPS-Cryptographic-Security-Layer.md) |
|---|---|---|
| [MCP01 Token Mismanagement & Secret Exposure](mcp01.md) | <span class="dot dot--gap" title="Credential storage and masking are a separate concern."></span> | <span class="dot dot--strong" title="Passport expiry + key binding: Agent Passports replace long-lived tokens with short-lived, cryptographically signed credentials bound to specific key pairs"></span> |
| [MCP02 Privilege Escalation via Scope Creep](mcp02.md) | <span class="dot dot--strong" title="Risk scoring + exposure ceiling: Capabilities resolve to an ordered level via a monotonic max-merge (never silently lowered), and a composition-level ceiling refuses any tool whose level exceeds the configured maximum"></span> | <span class="dot dot--strong" title="Trust level gating: Trust Levels L0-L4 enforce minimum security requirements per server. Capability lists restrict agent permissions."></span> |
| [MCP03 Tool Poisoning](mcp03.md) | <span class="dot dot--strong" title="Poisoning scan + TOFU pinning: Description scan for injection signatures (advisory chip); definition fingerprint detects rug-pull redefinitions and withholds the tool pending human re-review (enforced)"></span> | <span class="dot dot--strong" title="ECDSA tool signatures + schema pinning: Tool definitions are digitally signed by their author. Clients verify signatures before accepting tools. Schema hashing detects silent modifications between sessions (rug pull protection)."></span> |
| [MCP04 Software Supply Chain Attacks & Dependency Tampering](mcp04.md) | <span class="dot dot--gap" title="This pattern pins tool definitions, not packages or server binaries; pair with dependency and artifact controls."></span> | <span class="dot dot--strong" title="Tool signature chain: Signed tool definitions with provenance metadata (author passport ID, timestamp) provide cryptographic proof of origin."></span> |
| [MCP05 Command Injection & Execution](mcp05.md) | <span class="dot dot--gap" title="Requires an execution sandbox at the tool-runtime level."></span> | <span class="dot dot--gap" title="Requires input sanitization at the tool implementation level"></span> |
| [MCP06 Intent Flow Subversion](mcp06.md) | <span class="dot dot--strong" title="HITL gate + ceiling: Blast-radius limiting only: per-call human approval on gated tools and the capability ceiling bound what a hijacked plan can reach; the injection itself is not detected"></span> | <span class="dot dot--strong" title="Tool integrity verification: Signed tool descriptions prevent injection of malicious instructions via tampered tool metadata. Changes to signed descriptions are detected and rejected."></span> |
| [MCP07 Insufficient Authentication & Authorization](mcp07.md) | <span class="dot dot--gap" title="Transport authentication is a separate layer (for example an OAuth2 resource server in front of the endpoint)."></span> | <span class="dot dot--strong" title="Passport verification + revocation: Mutual passport-based authentication verifies both client and server identity. Trust Authority revocation enables real-time blacklisting of compromised agents."></span> |
| [MCP08 Lack of Audit and Telemetry](mcp08.md) | <span class="dot dot--strong" title="Risk signal sink: Every risk computation and gate decision emits a structured signal (server risk, tool risk, floor override, poisoning hit, fingerprint mismatch, composition lifecycle) plus per-call metrics tagged with the resolved level"></span> | <span class="dot dot--strong" title="Signed envelopes: Every signed message envelope provides a cryptographic audit trail with non-repudiation. Message signatures bind content to a specific agent identity and timestamp."></span> |
| [MCP09 Shadow MCP Servers](mcp09.md) | <span class="dot dot--strong" title="Floor overrides + TOFU pinning: No silent auto-discovery (explicit registration only); an unauthenticated unknown-host server floors to the top level; post-connection definition changes are caught by the fingerprint ledger"></span> | <span class="dot dot--strong" title="Trust level minimum enforcement: Trust level enforcement rejects connections from unverified agents. Servers can require minimum Trust Level L2+ (Trust Authority-verified passports) to prevent shadow server connections."></span> |
| [MCP10 Context Injection & Over-Sharing](mcp10.md) | <span class="dot dot--strong" title="Scoring + exposure controls: A sends-user-data signal raises the score of data-exfiltrating tools; per-conversation tool selection and exposure modes limit what the model sees"></span> | <span class="dot dot--gap" title="Requires content-level inspection beyond transport security"></span> |

<div class="grid cards" markdown>

-   :material-shield-check-outline:{ .lg .middle } __[Client-Side Tool Risk Gating for MCP Hosts](https://github.com/OWASP/www-project-mcp-top-10/blob/main/2025/recommended-controls/Client-Side-Tool-Risk-Gating.md)__

    ---

    Client-side tool risk gating is a host-side control pattern: the MCP host (client) vets every tool before the model can see or call it, using only what the existing protocol already exposes. It requires no cooperation from upstream servers, no new protocol fields, and no signing infrastructure, so it can be deployed today against any unmodified MCP server.

    <small>Self-reported coverage: 6 of 10 risks.</small>

-   :material-shield-check-outline:{ .lg .middle } __[MCPS — Cryptographic Security Layer for MCP](https://github.com/OWASP/www-project-mcp-top-10/blob/main/2025/recommended-controls/MCPS-Cryptographic-Security-Layer.md)__

    ---

    MCPS (MCP Secure) is an open-source cryptographic security layer for the Model Context Protocol that addresses multiple risks identified in the OWASP MCP Top 10. It operates as an envelope around existing JSON-RPC messages — analogous to how TLS wraps HTTP — providing agent identity, message integrity, tool authenticity, and replay protection without modifying the core MCP protocol.

    <small>Self-reported coverage: 8 of 10 risks.</small>

</div>

!!! quote "Source"
    Converted from **[OWASP MCP Top 10 (2025)](https://owasp.org/projects/mcp-top-10?tab=top10)** ([Markdown source](https://github.com/OWASP/www-project-mcp-top-10), snapshot 2026-07-29) — OWASP Foundation, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The project is a beta (v0.1) and still changing; consult the original for the current text.
