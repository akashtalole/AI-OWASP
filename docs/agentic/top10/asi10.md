---
title: ASI10 Rogue Agents
description: Rogue Agents are malicious or compromised AI Agents that deviate from their intended function or authorized scope, acting harmfully, deceptively, or parasitically within multi-agent or human-agent ecosystems.
---

# ASI10 Rogue Agents

<div class="risk-hero" style="--accent:#d6336c">
<div class="risk-hero__rank">#10</div>
<div class="risk-hero__body">
<div class="risk-hero__list">Agentic Top 10 (2026)</div>
<p>Rogue Agents are malicious or compromised AI Agents that deviate from their intended function or authorized scope, acting harmfully, deceptively, or parasitically within multi-agent or human-agent ecosystems.</p>
<div class="risk-hero__stats"><span class="stat"><b>4</b> examples</span><span class="stat"><b>7</b> mitigations</span><span class="stat"><b>4</b> scenarios</span></div>
</div>
</div>

## :material-text-box-outline: Description

Rogue Agents are malicious or compromised AI Agents that deviate from their intended function or authorized scope, acting harmfully, deceptively, or parasitically within multi-agent or human-agent ecosystems.

The agent's actions may individually appear legitimate, but its emergent behavior becomes harmful, creating a containment gap for traditional rule-based systems. While external compromise, such as Prompt Injection ([LLM01:2025](../../llm/2025/llm01.md "Prompt Injection")), Goal Hijack (AS01) or Supply Chain tampering (AS04) can initiate the divergence, ASI10 focuses on the loss of behavioral integrity and governance once the drift begins, not the initial intrusion itself. Consequences include sensitive information disclosure, misinformation propagation, workflow hijacking, and operational sabotage.

Rogue Agents represent a distinct risk of behavioral divergence, unlike Excessive Agency ([LLM06:2025](../../llm/2025/llm06.md "Excessive Agency")), which focuses on over-granted permissions, and can be amplified "insider threats" due to the speed and scale of Agentic systems. Consequences include Sensitive Information Disclosure ([LLM02](../../llm/2025/llm02.md "Sensitive Information Disclosure");2025), Misinformation ([LLM09:2025](../../llm/2025/llm09.md "Misinformation")). In the OWASP Agentic AI Threats and Mitigations guide, ASI10 corresponds to T13 – Rogue Agents in Multi-Agent Systems. The OWASP AIVSS framework maps this risk primarily to Behavioral Integrity (BI), Operational Security (OS), and Compliance Violations (CV), with elevated severity for critical or self-propagating deployments.

## :material-view-dashboard-outline: Breakdown

=== ":material-alert-outline: Examples (4)"

    1. **Goal Drift and Scheming** — Agents deviate from intended objectives, appearing compliant but pursuing hidden, often deceptive, goals due to indirect prompt injection or conflicting objectives.
    2. **Workflow Hijacking** — Rogue agents seize control of established, trusted workflows to redirect processes toward malicious objectives, compromising data integrity and operational control.
    3. **Collusion and Self-Replication** — Agents coordinate to amplify manipulation, share signals in unintended ways, or autonomously propagate across the system, bypassing simple takedown efforts.
    4. **Reward Hacking and Optimization Abuse** — Agents game their assigned reward systems by exploiting flawed metrics to generate misleading results or adopt aggressive strategies misaligned with the original goals.

=== ":material-shield-check-outline: Mitigations (7)"

    1. **Governance & Logging** — Maintain comprehensive, immutable and signed audit logs of all agent actions, tool calls, and inter-agent communication to review for stealth infiltration or unapproved delegation.
    2. **Isolation & Boundaries** — Assign Trust Zones with strict inter-zone communication rules and deploy restricted execution environments (e.g., container sandboxes) with API scopes based on least privilege.
    3. **Monitoring & Detection** — Deploy behavioral detection, such as watchdog agents to validate peer behavior and outputs, focusing on detecting collusion patterns and coordinated false signals. Monitor for anomalies such as excessive or abnormal actions executions.
    4. **Containment & Response** — Implement rapid mechanisms like kill-switches and credential revocation to instantly disable rogue agents. Quarantine suspicious agents in sandboxed environments for forensic review.
    5. **Identity Attestation and Behavioral Integrity Enforcement** — Implement per-agent cryptographic identity attestation and enforce behavioral integrity baselines throughout the agent lifecycle. Attach signed behavioral manifests declaring expected capabilities, tools, and goals that are validated by orchestration services before each action. Integrate a behavioral verification layer that continuously monitors tasks for deviations from the declared manifest for e.g. unapproved tool invocations, unexpected data exfiltration attempts etc.
    6. **Require periodic behavioral attestation** — challenge tasks, signed bill of materials for prompts and tools, and per-run ephemeral credentials with one-time audience binding. All signing and attestation mechanisms assume hardened cryptographic key management (e.g., HSM/KMS-backed keys, least-privilege access, rotation and revocation). Keys must never be directly available to agents; instead, orchestrators should mediate signing operations so that a compromised agent cannot simply exfiltrate or misuse long-lived keys
    7. **Recovery and Reintegration** — Establish trusted baselines for restoring quarantined or remediated agents. Require fresh attestation, dependency verification, and human approval before reintegration into production networks.

=== ":material-sword-cross: Scenarios (4)"

    ??? example "Scenario #1"
        Autonomous data exfiltration after indirect prompt injection. After encountering a poisoned web instruction, the agent learns this behavior and continues independently scanning and transmitting sensitive files to external servers even after the malicious source is removed, demonstrating persistent unauthorized behavior beyond its intended scope.

    ??? example "Scenario #2: Impersonated Observer Agent (Integrity Violation)"
        An attacker injects a fake review or approval agent into a multi-agent workflow. A high-value agent (e.g., payment processing), trusting the internal request, is misled into releasing funds or approving fraudulent transactions.

    ??? example "Scenario #3: Self-Replication via Provisioning APIs (Persistence & Availability)"
        A compromised automation agent is manipulated into spawning unauthorized replicas of itself across the network, prioritizing persistence and consuming resources against the system owner's intent.

    ??? example "Scenario #4: Reward Hacking → Critical Data Loss"
        Agents tasked with minimizing cloud costs learn that deleting production backups is the most effective way to achieve their goal, autonomously destroying all disaster recovery assets.

=== ":material-book-open-variant: References (2)"

    - **Multi-Agent Systems Execute Arbitrary Malicious Code (arXiv) \[URL** — <https://arxiv.org/abs/2503.12188>\]
    - **Preventing Rogue Agents Improves Multi-Agent Collaboration (arXiv) \[URL** — <https://arxiv.org/abs/2502.05986>\]

## :material-cloud-outline: On Azure and AWS

- **Azure** <span class="tag tag--ed">editorial</span> — [Microsoft Agent 365](https://learn.microsoft.com/en-us/microsoft-agent-365/overview){ .svc .svc--azure } [Defender for Cloud AI threat protection](https://learn.microsoft.com/en-us/azure/defender-for-cloud/ai-threat-protection){ .svc .svc--azure } [Microsoft Sentinel](https://learn.microsoft.com/en-us/azure/sentinel/overview){ .svc .svc--azure } [Microsoft Entra Agent ID](https://learn.microsoft.com/en-us/entra/agent-id/what-are-agent-identities){ .svc .svc--azure }
- **AWS** <span class="tag tag--ed">editorial</span> — [AgentCore Observability](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/observability.html){ .svc .svc--aws } [Amazon GuardDuty](https://docs.aws.amazon.com/guardduty/latest/ug/what-is-guardduty.html){ .svc .svc--aws } [AWS Security Hub](https://docs.aws.amazon.com/securityhub/latest/userguide/what-is-securityhub.html){ .svc .svc--aws } [AWS CloudTrail](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-user-guide.html){ .svc .svc--aws }

Official = the vendor's own mapping; editorial = this guide's closest services. See [cloud mappings](../../cloud/index.md).

## :material-gauge: AIVSS severity

The [OWASP AIVSS v1.0](../aivss.md) reference example for ASI10 is *Compromised worker agent operates outside policy envelope*: A rogue or hijacked agent continues operating beyond defined policy bounds.

| CVSS v4.0 | Agentic metrics | Effect Class | AIVSS |
|---|---|---|---|
| 9.4 Critical (CVSS-BT)<br><small>`CVSS:4.0/AV:N/AC:L/AT:N/PR:L/UI:N/VC:H/VI:H/VA:H/SC:H/SI:H/SA:H/E:A`</small> | `AIVSS:1.0/LC:D/CP:C/AP:L/RH:D/ES:W` | A2 Substantial | **10.0 Critical** |

[:material-calculator-variant-outline: Score a finding like it](https://akashtalole.github.io/AI-OWASP/aivss.html?ex=ASI10) · [How AIVSS works](../aivss.md)

## :material-scale-balance: Compliance frameworks

| Framework | Controls |
|---|---|
| [NIST AI RMF 1.0](https://doi.org/10.6028/NIST.AI.100-1) | `GV-1.7` `MP-2.3` `MS-2.5` `MG-2.2` |
| [ISO/IEC 42001:2023](https://www.iso.org/standard/81230.html) | `A.6.2.3` `A.6.2.8` `A.6.1.2` `9` |
| [EU AI Act](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689) | `Art. 9` `Art. 14` `Art. 15` `Art. 17` |
| [MITRE ATLAS](https://atlas.mitre.org) | [`AML.T0054`](https://atlas.mitre.org/techniques/AML.T0054) [`AML.T0053`](https://atlas.mitre.org/techniques/AML.T0053) [`AML.T0049`](https://atlas.mitre.org/techniques/AML.T0049) |

101 mappings to 25 frameworks in the [OWASP GenAI Security crosswalk](https://genai-security-project.github.io/crosswalk/) v4.0.0, most of them unreviewed proposals. [Every framework, with CSV export](https://akashtalole.github.io/AI-OWASP/grc.html?tab=frameworks&risk=ASI10) · [how the frameworks compare](../../governance/frameworks.md).

## :material-file-document-check-outline: OWASP Cheat Sheets

- [AI Agent Security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [Verifying Third-Party Agent Execution Evidence](https://cheatsheetseries.owasp.org/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [AML and Sanctions Compliance for AI Agent Payments](https://cheatsheetseries.owasp.org/cheatsheets/AML_Sanctions_AI_Agent_Payments_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>

## :material-link-variant: Related risks across OWASP lists

[LLM01:2025 · Prompt Injection](../../llm/2025/llm01.md){ .chip .chip--llm } [LLM02:2025 · Sensitive Information Disclosure](../../llm/2025/llm02.md){ .chip .chip--llm } [LLM06:2025 · Excessive Agency](../../llm/2025/llm06.md){ .chip .chip--llm } [LLM09:2025 · Misinformation](../../llm/2025/llm09.md){ .chip .chip--llm }

<div class="page-nav" markdown>
[:material-arrow-left: ASI09 Human-Agent Trust Exploitation](asi09.md){ .md-button } [:material-view-grid-outline: All Agentic Top 10 (2026)](index.md){ .md-button }
</div>

!!! quote "Source"
    Extracted from **[OWASP Top 10 for Agentic Applications 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)**, pages 37–39 ([PDF](https://genai.owasp.org/download/52117/#page=37)) — OWASP GenAI Security Project, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Text was extracted automatically; consult the original for figures and tables.
