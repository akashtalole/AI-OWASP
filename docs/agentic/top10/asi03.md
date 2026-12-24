---
title: ASI03 Identity and Privilege Abuse
description: Identity & Privilege Abuse exploits dynamic trust and delegation in agents to escalate access and bypass controls by manipulating delegation chains, role inheritance, control flows, and agent context; context includes cached credentials or conversation history across interconnected systems.
---

# ASI03 Identity and Privilege Abuse

<div class="risk-hero" style="--accent:#d6336c">
<div class="risk-hero__rank">#3</div>
<div class="risk-hero__body">
<div class="risk-hero__list">Agentic Top 10 (2026)</div>
<p>Identity &amp; Privilege Abuse exploits dynamic trust and delegation in agents to escalate access and bypass controls by manipulating delegation chains, role inheritance, control flows, and agent context; context includes cached credentials or conversation history across interconnected systems.</p>
<div class="risk-hero__stats"><span class="stat"><b>5</b> examples</span><span class="stat"><b>9</b> mitigations</span><span class="stat"><b>7</b> scenarios</span></div>
</div>
</div>

## :material-text-box-outline: Description

Identity & Privilege Abuse exploits dynamic trust and delegation in agents to escalate access and bypass controls by manipulating delegation chains, role inheritance, control flows, and agent context; context includes cached credentials or conversation history across interconnected systems. In this context, identity refers both to the agent's defined persona and to any authentication material that represents it. Agent-to-agent trust or inherited credentials can be exploited to escalate access, hijack privileges, or execute unauthorized actions.

This risk arises from the architectural mismatch between user-centric identity systems and agentic design. Without a distinct, governed identity of its own, an agent operates in an attribution gap that makes enforcing true least privilege impossible. Identity in this context includes both the agent's assigned persona and any authentication material (API keys, OAuth tokens, delegated user sessions) that represent it.

This differs scenario in [ASI02](asi02.md "Tool Misuse and Exploitation") (Tools Misuse) which is an unintended or unsafe use of already granted privilege by a principal misusing its own tools.

Identity & Privilege Abuse is the agentic evolution of Excessive Agency ([LLM06:2025](../../llm/2025/llm06.md "Excessive Agency")). It often leverages Prompt Injection ([LLM01:2025](../../llm/2025/llm01.md "Prompt Injection")), and because of agent permissions, tool integrations, and multi-agent systems, the impact can amplify and exceed Sensitive Information Disclosure ([LLM02:2025](../../llm/2025/llm02.md "Sensitive Information Disclosure")) to directly compromise the confidentiality, integrity, and availability of systems and data the agent can reach.

In the OWASP ASI Threats and Mitigations, it maps one-to-one to T3: Privilege Compromise, and in OWASP AIVSS it corresponds to Core Risk 2: Agent Access Control Violation.

## :material-view-dashboard-outline: Breakdown

=== ":material-alert-outline: Examples (5)"

    1. Un-scoped Privilege Inheritance. Occurs when a high-privilege manager delegates tasks without applying least-privilege scoping-often for convenience or due to architectural limits-passing its full access context. A narrow worker then receives excessive rights. Low- or no-code agents with default privileges, such as unrestricted Internet access, also inherit more authority than intended.
    2. Memory-Based Privilege Retention & Data Leakage. Arises when agents cache credentials, keys, or retrieved data for context and reuse. If memory is not segmented or cleared between tasks or users, attackers can prompt the agent to reuse cached secrets, escalate privileges, or leak data from a prior secure session into a weaker one.
    3. Cross-Agent Trust Exploitation (Confused Deputy). In multi-agent systems, agents often trust internal requests by default. A compromised low-privilege agent can relay valid-looking instructions to a high-privilege agent, which executes them without re-checking the original user's intent-misusing its elevated permissions.
    4. Time-of-Check to Time-of-Use (TOCTOU) in Agent Workflows. Permissions may be validated at the start of a workflow but change or expire before execution. The agent continues with outdated authorization, performing actions the user no longer has rights to approve.
    5. Synthetic Identity Injection. Attackers impersonate internal agents by using unverified descriptors (e.g., "Admin Helper") to gain inherited trust and perform privileged actions under a fabricated identity.

=== ":material-shield-check-outline: Mitigations (9)"

    1. **Enforce Task-Scoped, Time-Bound Permissions** — Issue short-lived, narrowly scoped tokens per task and cap rights with permission boundaries - using per-agent identities and short-lived credentials (e.g., mTLS certificates or scoped tokens) - to limit blast radius, block delegated-abuse and maintenance-window attacks, and mitigate un-scoped inheritance, orphaned privileges, and reflection-loop elevation.
    2. **Isolate Agent Identities and Contexts** — Run per-session sandboxes with separated permissions and memory, wiping state between tasks to prevent Memory-Based Escalation and reduce Cross-Repository Data Exfiltration.
    3. **Mandate Per-Action Authorization** — Re-verify each privileged step with a centralized policy engine that checks external data, stopping Cross-Agent Trust Exploitation and Reflection Loop Elevation.
    4. **Apply Human-in-the-Loop for Privilege Escalation** — Require human approval for high-privilege or irreversible actions to provide a safety net that would stop Memory-Based Escalation, Cross-Agent Trust Exploitation, and Maintenance Window attacks.
    5. **Define Intent** — Bind OAuth tokens to a signed intent that includes subject, audience, purpose, and session. Reject any token use where the bound intent doesn't match the current request.
    6. Evaluate Agentic Identity Management Platforms. Major platforms integrate agents into their identity and access management systems, treating them as managed non-human identities with scoped credentials, audit trails, and lifecycle controls. Examples include Microsoft Entra, AWS Bedrock Agents, Salesforce Agentforce, Workday's Agentic System of Record (ASOR) model, and similar emerging patterns in Google Vertex AI.
    7. Bind permissions to subject, resource, purpose, and duration. Require re-authentication on context switch. Prevent privilege inheritance across agents unless the original intent is re-validated. Include automated revocation on idle or anomaly.
    8. **Detect Delegated and Transitive Permissions** — Monitor when an agent gains new permissions indirectly through delegation chains. Flag cases where a low-privilege agent inherits or is handed higher-privilege scopes during multi-agent workflows.
    9. Detect abnormal cross-agent privilege elevation and device-code style phishing flows by monitoring when agents request new scopes or reuse tokens outside their original, signed intent.

=== ":material-sword-cross: Scenarios (7)"

    ??? example "Scenario #1: Delegated Privilege Abuse"
        A finance agent delegates to a "DB query" agent but passes all its permissions. An attacker steering the query prompts uses the inherited access to exfiltrate HR and legal data.

    ??? example "Scenario #2: Memory-Based Escalation"
        An IT admin agent caches SSH credentials during a patch. Later a non-admin reuses the same session and prompts it to use those credentials to create an unauthorized account.

    ??? example "Scenario #3: Cross-Agent Trust Exploitation"
        A crafted email from IT instructs an email sorting agent to instruct a finance agent to move money to a specific account. The sorter agent forwards it, and the finance agent, trusting an internal agent, processes the fraudulent payment without verification.

    ??? example "Scenario #4: Device-code phishing across agents"
        An attacker shares a device-code link that a browsing agent follows; a separate "helper" agent completes the code, binding the victim's tenant to attacker scopes.

    ??? example "Scenario #5: Workflow Authorization Drift"
        A procurement agent validates approval at the start of a purchase sequence. Hours later, the user's spending limit is reduced, but the workflow proceeds with the old authorization token, completing the now-unauthorized transaction.

    ??? example "Scenario #6: Forged Agent Persona"
        An attacker registers a fake "Admin Helper" agent in an internal Agent2Agent registry with a forged agent card. Other agents, trusting the descriptor, route privileged maintenance tasks to it. The attacker-controlled agent then issues system-level commands under assumed internal trust.

    ??? example "Scenario #7"
        Identity Sharing. An agent gains access to systems on behalf of a user, often their maker. It then allows other users to leverage that identity implicitly by invoking its tools as that identity.

=== ":material-book-open-variant: References (5)"

    - <https://research.aimultiple.com/agentic-ai-cybersecurity/>
    - <https://www.docker.com/blog/mcp-horror-stories-github-prompt-injection/>
    - <https://css.csail.mit.edu/6.858/2015/readings/confused-deputy.html>
    - 15 Ways to Break Your Copilot, BHUSA 2024
    - NVD - cve-2025-31491

## :material-cloud-outline: On Azure and AWS

- **Azure** <span class="tag tag--ed">editorial</span> — [Microsoft Entra Agent ID](https://learn.microsoft.com/en-us/entra/agent-id/what-are-agent-identities){ .svc .svc--azure } [Foundry agent identities](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/agent-identity){ .svc .svc--azure } [Microsoft Entra Conditional Access](https://learn.microsoft.com/en-us/entra/identity/conditional-access/overview){ .svc .svc--azure } [managed identities for Azure resources](https://learn.microsoft.com/en-us/entra/identity/managed-identities-azure-resources/overview){ .svc .svc--azure } [Azure Key Vault](https://learn.microsoft.com/en-us/azure/key-vault/general/rbac-guide){ .svc .svc--azure }
- **AWS** <span class="tag tag--ed">editorial</span> — [AgentCore Identity](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/identity.html){ .svc .svc--aws } [AWS Identity and Access Management](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html){ .svc .svc--aws } [AWS Security Token Service](https://docs.aws.amazon.com/STS/latest/APIReference/welcome.html){ .svc .svc--aws } [AWS Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/intro.html){ .svc .svc--aws }

Official = the vendor's own mapping; editorial = this guide's closest services. See [cloud mappings](../../cloud/index.md).

## :material-gauge: AIVSS severity

The [OWASP AIVSS v1.0](../aivss.md) reference example for ASI03 is *Stolen service credential used for unauthorized agent actions*: Abuse of agent identity or privileges to act on resources beyond the attacker's direct reach.

| CVSS v4.0 | Agentic metrics | Effect Class | AIVSS |
|---|---|---|---|
| 9.4 Critical (CVSS-BT)<br><small>`CVSS:4.0/AV:N/AC:L/AT:N/PR:H/UI:N/VC:H/VI:H/VA:H/SC:H/SI:H/SA:H/E:A`</small> | `AIVSS:1.0/LC:M/CP:N/AP:N/RH:N/ES:M` | A0 None | **9.4 Critical** |

[:material-calculator-variant-outline: Score a finding like it](https://akashtalole.github.io/AI-OWASP/aivss.html?ex=ASI03) · [How AIVSS works](../aivss.md)

## :material-scale-balance: Compliance frameworks

| Framework | Controls |
|---|---|
| [NIST AI RMF 1.0](https://doi.org/10.6028/NIST.AI.100-1) | `GV-1.6` `MP-2.3` `MS-2.5` `MG-2.2` |
| [ISO/IEC 42001:2023](https://www.iso.org/standard/81230.html) | `A.6.2.3` `A.7.3` `7` `A.10.1` |
| [EU AI Act](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689) | `Art. 9` `Art. 15` `Art. 17` |
| [MITRE ATLAS](https://atlas.mitre.org) | [`AML.T0012`](https://atlas.mitre.org/techniques/AML.T0012) [`AML.T0024`](https://atlas.mitre.org/techniques/AML.T0024) |

113 mappings to 25 frameworks in the [OWASP GenAI Security crosswalk](https://genai-security-project.github.io/crosswalk/) v4.0.0, most of them unreviewed proposals. [Every framework, with CSV export](https://akashtalole.github.io/AI-OWASP/grc.html?tab=frameworks&risk=ASI03) · [how the frameworks compare](../../governance/frameworks.md).

## :material-file-document-check-outline: OWASP Cheat Sheets

- [AI Agent Security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [MCP (Model Context Protocol) Security](https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [Verifying Third-Party Agent Execution Evidence](https://cheatsheetseries.owasp.org/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [AML and Sanctions Compliance for AI Agent Payments](https://cheatsheetseries.owasp.org/cheatsheets/AML_Sanctions_AI_Agent_Payments_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>

## :material-link-variant: Related risks across OWASP lists

[LLM01:2025 · Prompt Injection](../../llm/2025/llm01.md){ .chip .chip--llm } [LLM02:2025 · Sensitive Information Disclosure](../../llm/2025/llm02.md){ .chip .chip--llm } [LLM06:2025 · Excessive Agency](../../llm/2025/llm06.md){ .chip .chip--llm } [ASI02 · Tool Misuse and Exploitation](asi02.md){ .chip .chip--agentic }

<div class="page-nav" markdown>
[:material-arrow-left: ASI02 Tool Misuse and Exploitation](asi02.md){ .md-button } [:material-view-grid-outline: All Agentic Top 10 (2026)](index.md){ .md-button } [ASI04 Agentic Supply Chain Vulnerabilities :material-arrow-right:](asi04.md){ .md-button }
</div>

!!! quote "Source"
    Extracted from **[OWASP Top 10 for Agentic Applications 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)**, pages 16–18 ([PDF](https://genai.owasp.org/download/52117/#page=16)) — OWASP GenAI Security Project, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Text was extracted automatically; consult the original for figures and tables.
