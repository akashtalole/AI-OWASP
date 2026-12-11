---
title: MCP07:2025 Insufficient Authentication & Authorization
description: Inadequate authentication and authorization occur when MCP servers, tools, or agents fail to properly verify identities or enforce access controls during interactions. Since MCP ecosystems often involve multiple agents, users, and services exchanging data and executing actions, weak or missing ident
---

# MCP07:2025 Insufficient Authentication & Authorization

<div class="risk-hero" style="--accent:#0ca678">
<div class="risk-hero__rank">#7</div>
<div class="risk-hero__body">
<div class="risk-hero__list">MCP Top 10 (2025)</div>
<p>Inadequate authentication and authorization occur when MCP servers, tools, or agents fail to properly verify identities or enforce access controls during interactions. Since MCP ecosystems often involve multiple agents, users, and services exchanging data and executing actions, weak or missing identity validation exposes critical attack paths.</p>
<div class="risk-hero__stats"><span class="stat"><b>9</b> checks</span><span class="stat"><b>7</b> mitigations</span><span class="stat"><b>4</b> scenarios</span></div>
</div>
</div>

## :material-text-box-outline: Description

Inadequate authentication and authorization occur when MCP servers, tools, or agents fail to properly verify identities or enforce access controls during interactions. Since MCP ecosystems often involve multiple agents, users, and services exchanging data and executing actions, weak or missing identity validation exposes critical attack paths.

1. **Insecure authentication typically manifests as**
    - Missing or optional API key or token validation
    - Hard-coded shared secrets across agents
    - Use of static credentials in configuration files or logs
    - Insecure token issuance (no expiry, weak entropy, or non-scoped tokens)
2. **Authorization flaws occur when**
    - Agents or users can perform actions beyond their intended privileges
    - Access control checks rely solely on client-side enforcement
    - MCP servers trust unverified “caller identity” metadata
    - Tool endpoints don’t validate permission scopes per user or agent
    - Together, these weaknesses can lead to unauthorized access, privilege escalation, and data compromise—the same class of issues that historically dominated web and API security, now amplified by autonomous, interconnected agents.

## :material-view-dashboard-outline: Breakdown

=== ":material-flash-alert-outline: Impact (6)"

    1. Unauthorized actions or data access (e.g., triggering deployment, retrieving confidential data)
    2. Privilege escalation through token reuse or misconfigured scopes
    3. Cross-agent impersonation, where one agent acts as another
    4. Data leakage via over-permissive APIs or shared context tokens
    5. Service compromise, allowing attackers to chain actions through trusted connectors
    6. Regulatory & compliance exposure, especially when sensitive data is accessed without audit trails

=== ":material-clipboard-check-outline: Am I vulnerable? (9)"

    You are likely exposed if any of the following apply:

    - [ ] MCP servers don’t require mutual authentication between agents and tools
    - [ ] Tokens or API keys are shared, static, or long-lived
    - [ ] Authorization decisions rely on client input or context hints rather than server-side checks
    - [ ] Tools or connectors don’t validate caller identity or scope before execution
    - [ ] There is no role-based or attribute-based access control (RBAC / ABAC)
    - [ ] Access logs lack identity correlation between agent and user actions
    - [ ] Agents can reuse tokens or credentials issued to others
    - [ ] No expiration or rotation policies for authentication credentials
    - [ ] If you cannot determine “who did what, and with what authority”, your system is already vulnerable.

=== ":material-shield-check-outline: Mitigations (7)"

    1. **Strong Authentication for All Entities**
        - Require mutual TLS (mTLS) between MCP clients, agents, and servers.
        - Use short-lived, scoped tokens (JWT/OAuth2-style) tied to specific sessions and permissions.
        - Enforce token binding to agent identity (e.g., signed agent attestation).
        - Validate every token on the server side — never trust client-provided claims.
    2. **Implement Fine-Grained Authorization**
        - Adopt RBAC (roles) or ABAC (attributes) models: Example: “Agent X may read customer data but not execute tools.”
        - Evaluate permissions per request, not per session.
        - Deny-by-default: any unrecognized agent or scope should be blocked automatically.
    3. **Token Lifecycle Management**
        - Enforce expiration, rotation, and revocation policies for all tokens.
        - Store tokens securely (vaulted or encrypted).
        - Detect and block replayed or duplicated tokens.
    4. **Least Privilege Principle**
        - Minimize agent permissions — assign only what’s needed for the task.
        - Split high-privilege operations into separate workflows requiring human review.
        - Restrict admin or system tokens from being used in development or shared contexts.
    5. **Centralized Identity & Access Management**
        - Integrate MCP authentication with organizational IAM or OIDC providers.
        - Require federated identity for all user-driven and system-driven actions.
        - Centralize policy enforcement through a Policy Decision Point (PDP).
    6. **Logging, Monitoring & Auditing**
        - Log every authentication attempt and authorization decision.
        - Detects repeated failed logins, invalid tokens, or cross-tenant token reuse.
        - Feed these logs into a SIEM/XDR for anomaly detection and alerting.
    7. **Secure-by-Default Configurations**
        - Disable guest or anonymous access in all MCP endpoints.
        - Prevent local testing servers from exposing endpoints publicly.
        - Enforce environment-specific credentials for dev/test/prod.

=== ":material-radar: Detection (5)"

    1. Tokens reused across multiple agents or IP addresses.
    2. Failed authentication attempts followed by successful privileged actions.
    3. Actions performed by unknown or unregistered agent IDs.
    4. Sudden increase in unauthorized “403” responses in logs.
    5. Tokens used after expiry timestamps.

=== ":material-fire-extinguisher: Response (6)"

    1. Revoke all compromised or static tokens immediately.
    2. Rotate all service credentials and enforce unique per-agent identities.
    3. Enable mTLS and strict API key binding.
    4. Audit existing agents, tools, and connectors for excessive privileges.
    5. Review and patch authorization middleware to enforce scope validation.
    6. **Add temporary compensating controls** — IP restrictions, manual approvals for sensitive actions.

=== ":material-sword-cross: Scenarios (4)"

    ??? example "Scenario 1 – Token Replay Attack"
        An attacker intercepts an API token used by one MCP agent. Because the token is static and not bound to a specific identity, they reuse it to perform admin-level actions on another server.

    ??? example "Scenario 2 – Cross-Agent Privilege Escalation"
        A misconfigured “Testing” agent has access to the same authorization scope as “Production.” A developer unintentionally executes tool commands against production data, causing a major incident.

    ??? example "Scenario 3 – Spoofed Identity in Unverified Agent"
        A malicious service registers as a fake MCP agent using an unprotected onboarding endpoint. Without certificate validation or signed manifests, it is treated as a legitimate internal agent.

    ??? example "Scenario 4 – Inherited Context Tokens"
        An assistant agent inherits the parent’s credentials through shared context, allowing it to execute privileged functions intended only for admins.

=== ":material-book-open-variant: References (6)"

    - [MCP Specification — Security Best Practices](https://modelcontextprotocol.io/specification/draft/basic/security_best_practices) — Official guidance on authentication, authorization, and transport security
    - [MCP Security Vulnerabilities: How to Prevent Prompt Injection and Tool Poisoning](https://www.practical-devsecops.com/mcp-security-vulnerabilities/) — Analysis finding 38% of MCP servers lack authentication entirely
    - [Microsoft & Anthropic MCP Servers at Risk of RCE, Cloud Takeovers](https://www.darkreading.com/application-security/microsoft-anthropic-mcp-servers-risk-takeovers) — Authorization bypass leading to cloud account compromise
    - [Systematic Analysis of MCP Security](https://arxiv.org/html/2508.12538v1) — Academic analysis of authentication and authorization gaps across MCP implementations
    - [Securing the Model Context Protocol: Risks, Controls, and Governance](https://arxiv.org/pdf/2511.20920) — Framework for MCP authentication and governance controls
    - [Model Context Protocol Security: Critical Vulnerabilities Every CISO Must Address](https://www.esentire.com/blog/model-context-protocol-security-critical-vulnerabilities-every-ciso-should-address-in-2025) — eSentire analysis of MCP auth boundaries

## :material-cloud-outline: On Azure and AWS

- **Azure** <span class="tag tag--off">official</span> — <span class="covl covl--full">Full coverage</span> [Microsoft Entra ID](https://learn.microsoft.com/en-us/entra/fundamentals/what-is-entra){ .svc .svc--azure } [Microsoft Entra Agent ID](https://learn.microsoft.com/en-us/entra/agent-id/what-are-agent-identities){ .svc .svc--azure } [Azure API Management](https://learn.microsoft.com/en-us/azure/api-management/mcp-server-overview){ .svc .svc--azure } [Azure AI Gateway](https://learn.microsoft.com/en-us/azure/ai-gateway/overview){ .svc .svc--azure } [Azure App Service](https://learn.microsoft.com/en-us/azure/app-service/configure-mcp-built-in){ .svc .svc--azure } [Azure Functions](https://learn.microsoft.com/en-us/azure/azure-functions/functions-bindings-mcp){ .svc .svc--azure } [Azure Virtual Network](https://learn.microsoft.com/en-us/azure/virtual-network/virtual-networks-overview){ .svc .svc--azure } — [Microsoft guide](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp07-authz/)
- **AWS** <span class="tag tag--ed">editorial</span> — [AgentCore Identity](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/identity.html){ .svc .svc--aws } [Amazon Cognito](https://docs.aws.amazon.com/cognito/latest/developerguide/what-is-amazon-cognito.html){ .svc .svc--aws } [AgentCore Gateway (MCP)](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/gateway.html){ .svc .svc--aws } [Amazon Verified Permissions (Cedar)](https://docs.aws.amazon.com/verifiedpermissions/latest/userguide/what-is-avp.html){ .svc .svc--aws }<br><small>Authenticate every client to the gateway (OAuth via Cognito or another IdP) and authorise each call per user and tool.</small>

Official = the vendor's own mapping; editorial = this guide's closest services. See [cloud mappings](../../cloud/index.md).

## :material-file-document-check-outline: OWASP Cheat Sheets

- [AI Agent Security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [MCP (Model Context Protocol) Security](https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>

## :material-link-variant: Related risks across OWASP lists

**Closest entries in the other lists**

[ASI03 · Identity and Privilege Abuse](../../agentic/top10/asi03.md){ .chip .chip--agentic } [ASI07 · Insecure Inter-Agent Communication](../../agentic/top10/asi07.md){ .chip .chip--agentic } [T9 · Identity Spoofing & Impersonation / Agent Identity Compromise](../../agentic/threat-taxonomy.md#t9){ .chip .chip--agentic }

<small>:material-pencil-outline: Editorial mapping by this guide, not part of the OWASP source. See the [crosswalk](../../crosswalk.md).</small>

<div class="page-nav" markdown>
[:material-arrow-left: MCP06:2025 Intent Flow Subversion](mcp06.md){ .md-button } [:material-view-grid-outline: All MCP Top 10 (2025)](index.md){ .md-button } [MCP08:2025 Lack of Audit and Telemetry :material-arrow-right:](mcp08.md){ .md-button }
</div>

!!! quote "Source"
    Converted from **[OWASP MCP Top 10 (2025)](https://owasp.org/projects/mcp-top-10?tab=top10)** ([Markdown source](https://github.com/OWASP/www-project-mcp-top-10/blob/main/2025/MCP07-2025%E2%80%93Insufficient-Authentication%26Authorization.md), snapshot 2026-07-29) — OWASP Foundation, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The project is a beta (v0.1) and still changing; consult the original for the current text.
