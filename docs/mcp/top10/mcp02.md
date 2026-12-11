---
title: MCP02:2025 Privilege Escalation via Scope Creep
description: Temporary or loosely defined permissions within MCP servers often expand over time, granting agents excessive capabilities. An attacker exploiting weak scope enforcement can perform unintended actions such as repository modification, system control, or data exfiltration.
---

# MCP02:2025 Privilege Escalation via Scope Creep

<div class="risk-hero" style="--accent:#0ca678">
<div class="risk-hero__rank">#2</div>
<div class="risk-hero__body">
<div class="risk-hero__list">MCP Top 10 (2025)</div>
<p>Temporary or loosely defined permissions within MCP servers often expand over time, granting agents excessive capabilities. An attacker exploiting weak scope enforcement can perform unintended actions such as repository modification, system control, or data exfiltration.</p>
<div class="risk-hero__stats"><span class="stat"><b>6</b> checks</span><span class="stat"><b>8</b> mitigations</span><span class="stat"><b>3</b> scenarios</span></div>
</div>
</div>

## :material-text-box-outline: Description

Scope creep occurs when temporary or narrowly scoped permissions granted to an MCP agent or tool are expanded over time—intentionally for convenience or accidentally through configuration drift—until the agent holds broad or administrative privileges.

Because MCP deployments frequently connect models to multiple systems (repositories, cloud APIs, ticketing, CI/CD), small, cumulative scope increases can transform a low-risk automation into a high-impact attack surface. Scope creep is especially dangerous in agentic systems because agents act autonomously: an over-privileged agent can make unlabeled changes, trigger deployments, or access sensitive data without human review.

## :material-view-dashboard-outline: Breakdown

=== ":material-flash-alert-outline: Impact (5)"

    Exposure of authentication tokens can lead to:

    1. Unauthorized modifications to code, infrastructure-as-code (IaC) manifests, or production configuration.
    2. Unreviewed deployments and potential introduction of backdoors or vulnerabilities.
    3. Full environment control when privileges allow service account impersonation, creation of new credentials, or management of identity resources.
    4. Regulatory and compliance exposure due to uncontrolled data access or change history gaps.
    5. Amplified incident blast radius because agents often have automated, repeatable execution paths.

=== ":material-clipboard-check-outline: Am I vulnerable? (6)"

    Your MCP deployment may be vulnerable if any of the following are true:

    - [ ] Permissions are modified manually in development or prod without automated change logs.
    - [ ] Service/agent accounts are shared across teams or sessions (no per-agent identity).
    - [ ] There is no enforced expiration for scopes or tokens.
    - [ ] Ad-hoc testing changes are promoted to production without approval gates.
    - [ ] There is limited visibility into which agent invoked which action (weak or missing attribution).
    - [ ] No automated entitlement/permission review process exists.

=== ":material-shield-check-outline: Mitigations (8)"

    1. **Least Privilege by Design**
        - Define minimal permissions required per agent before deployment. Document intended actions and map them to explicit scopes.
        - Use fine-grained scopes (e.g., repo:write:branch=feature/\* rather than repo:write).
    2. **Policy-as-Code & Automated Enforcement**
        - Encode permission policies as code (Rego, OPA, IAM policies in Terraform) and enforce them in CI/CD pipelines.
        - Reject configurations that violate policy rules during PR checks.
    3. **Expiry-Based & Just-in-Time (JIT) Access**
        - Issue time-limited scopes/tokens for sessions. Require revalidation for long-running or recurring tasks.
        - Use JIT elevation workflows with approval gates for any higher-risk action.
    4. **Per-Agent Identity & Credential Binding**
        - Assign unique identities to agents and bind credentials to the agent and session context (no shared global service accounts).
        - Use token binding or attestation to prevent credential reuse outside the intended session.
    5. **Automated Entitlement Reviews & Drift Detection**
        - Periodically (and on change) run entitlement audits to find scope expansions.
        - Alert on permission increases and requires a documented justification and approval.
    6. **Runtime Controls & Guardrails**
        - Implement runtime policy enforcement (PDP/PIP) to block disallowed commands or tool calls.
        - Apply action whitelists, safe execution sandboxes, and require multi-step confirmation for high-impact operations.
    7. **Strong Change Management & Audit Trails**
        - All permission changes must be tracked, reviewed, and linked to a change request or ticket.
        - Keep immutable, tamper-evident logs tying actions to agent identity and session.
    8. **Separation of Duties & Approval Flows**
        - Separate the authority to grant permissions from the authority to deploy code or change production settings.
        - Require human-in-the-loop approvals for non-routine privilege grants.

=== ":material-sword-cross: Scenarios (3)"

    ??? example "Scenario A — Accidental Escalation → Supply-chain Compromise"
        A developer grants repo:write for a temporary test. Later, a malicious contributor creates a crafted PR that the over-privileged agent auto-merges into main. The merged code introduces a dependency that includes a malicious payload; CI deploys it automatically.

    ??? example "Scenario B — Credential Harvesting + Escalation"
        An attacker discovers an agent's long-lived token in logs. Using that token, they grant the agent additional scopes via an exposed internal API. The agent then creates new service accounts and exfiltrates data to an external endpoint.

    ??? example "Scenario C — Automated Policy Bypass"
        An organization allows unrestricted modifications to agent manifests via an internal tooling endpoint used by developers. An attacker uses social engineering to get temporary access to that tool and updates the manifest to include org:admin, enabling a full takeover.

=== ":material-book-open-variant: References (6)"

    - [MCP Specification — Security Best Practices](https://modelcontextprotocol.io/specification/draft/basic/security_best_practices) — Official guidance on principle of least privilege for MCP tools
    - [Microsoft & Anthropic MCP Servers at Risk of RCE, Cloud Takeovers](https://www.darkreading.com/application-security/microsoft-anthropic-mcp-servers-risk-takeovers) — Dark Reading analysis of privilege escalation via overly broad tool permissions
    - [Three Flaws in Anthropic MCP Git Server Enable File Access and Code Execution](https://thehackernews.com/2026/01/three-flaws-in-anthropic-mcp-git-server.html) — CVE-2025-68143, CVE-2025-68144, CVE-2025-68145: privilege escalation via path validation bypass
    - [Securing the Model Context Protocol: Risks, Controls, and Governance](https://arxiv.org/pdf/2511.20920) — Academic analysis of MCP threat models including scope creep
    - [MCP Servers: The New Security Nightmare](https://equixly.com/blog/2025/03/29/mcp-server-new-security-nightmare/) — Overview of privilege escalation risks in MCP deployments
    - [Model Context Protocol Security: Critical Vulnerabilities Every CISO Must Address](https://www.esentire.com/blog/model-context-protocol-security-critical-vulnerabilities-every-ciso-should-address-in-2025) — eSentire analysis of MCP privilege boundaries

## :material-cloud-outline: On Azure and AWS

- **Azure** <span class="tag tag--off">official</span> — <span class="covl covl--partial">Partial coverage</span> [Microsoft Entra ID](https://learn.microsoft.com/en-us/entra/fundamentals/what-is-entra){ .svc .svc--azure } [Microsoft Entra Agent ID](https://learn.microsoft.com/en-us/entra/agent-id/what-are-agent-identities){ .svc .svc--azure } [Azure API Management](https://learn.microsoft.com/en-us/azure/api-management/mcp-server-overview){ .svc .svc--azure } [Azure AI Gateway](https://learn.microsoft.com/en-us/azure/ai-gateway/overview){ .svc .svc--azure } [Azure MCP Server](https://learn.microsoft.com/en-us/azure/developer/azure-mcp-server/security){ .svc .svc--azure } — [Microsoft guide](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp02-privilege-escalation/)
- **AWS** <span class="tag tag--ed">editorial</span> — [AWS Identity and Access Management](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html){ .svc .svc--aws } [AgentCore Policy](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/policy.html){ .svc .svc--aws } [AgentCore Gateway (MCP)](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/gateway.html){ .svc .svc--aws } [AWS Organizations service control policies](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps.html){ .svc .svc--aws }<br><small>Scope each server's role and tool targets narrowly; enforce allowed tool calls with AgentCore Policy and cap the ceiling with service control policies.</small>

Official = the vendor's own mapping; editorial = this guide's closest services. See [cloud mappings](../../cloud/index.md).

## :material-file-document-check-outline: OWASP Cheat Sheets

- [AI Agent Security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [MCP (Model Context Protocol) Security](https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>

## :material-link-variant: Related risks across OWASP lists

**Cited in the entry**

:material-bug-outline: **CVEs:** [`CVE-2025-68143`](https://nvd.nist.gov/vuln/detail/CVE-2025-68143) [`CVE-2025-68144`](https://nvd.nist.gov/vuln/detail/CVE-2025-68144) [`CVE-2025-68145`](https://nvd.nist.gov/vuln/detail/CVE-2025-68145)

**Closest entries in the other lists**

[LLM06:2025 · Excessive Agency](../../llm/2025/llm06.md){ .chip .chip--llm } [ASI03 · Identity and Privilege Abuse](../../agentic/top10/asi03.md){ .chip .chip--agentic } [T3 · Privilege Compromise](../../agentic/threat-taxonomy.md#t3){ .chip .chip--agentic }

<small>:material-pencil-outline: Editorial mapping by this guide, not part of the OWASP source. See the [crosswalk](../../crosswalk.md).</small>

<div class="page-nav" markdown>
[:material-arrow-left: MCP01:2025 Token Mismanagement & Secret Exposure](mcp01.md){ .md-button } [:material-view-grid-outline: All MCP Top 10 (2025)](index.md){ .md-button } [MCP03:2025 Tool Poisoning :material-arrow-right:](mcp03.md){ .md-button }
</div>

!!! quote "Source"
    Converted from **[OWASP MCP Top 10 (2025)](https://owasp.org/projects/mcp-top-10?tab=top10)** ([Markdown source](https://github.com/OWASP/www-project-mcp-top-10/blob/main/2025/MCP02-2025%E2%80%93Privilege-Escalation-via-Scope-Creep.md), snapshot 2026-07-29) — OWASP Foundation, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The project is a beta (v0.1) and still changing; consult the original for the current text.
