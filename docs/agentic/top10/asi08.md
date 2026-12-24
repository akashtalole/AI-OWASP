---
title: ASI08 Cascading Failures
description: Agentic cascading failures occur when a single fault (hallucination, malicious input, corrupted tool, or poisoned memory) propagates across autonomous agents, compounding into system-wide harm.
---

# ASI08 Cascading Failures

<div class="risk-hero" style="--accent:#d6336c">
<div class="risk-hero__rank">#8</div>
<div class="risk-hero__body">
<div class="risk-hero__list">Agentic Top 10 (2026)</div>
<p>Agentic cascading failures occur when a single fault (hallucination, malicious input, corrupted tool, or poisoned memory) propagates across autonomous agents, compounding into system-wide harm.</p>
<div class="risk-hero__stats"><span class="stat"><b>7</b> examples</span><span class="stat"><b>10</b> mitigations</span><span class="stat"><b>8</b> scenarios</span></div>
</div>
</div>

## :material-text-box-outline: Description

Agentic cascading failures occur when a single fault (hallucination, malicious input, corrupted tool, or poisoned memory) propagates across autonomous agents, compounding into system-wide harm. Because agents plan, persist, and delegate autonomously, a single error can bypass stepwise human checks and persist in a saved state. As agents form emergent links to new tools or peers, these latent faults chain into privileged operations that compromise confidentiality, integrity, availability, leading to widespread service failures across agent networks, systems, and workflows.

Cascading Failures describes the propagation and amplification of an initial fault-not the initial vulnerability itself-across agents, tools, and workflows, turning a single error into system-wide impact.

ASI08 focuses on the propagation and amplification of faults rather than their origin. Use the initial defect under [ASI04](asi04.md "Agentic Supply Chain Vulnerabilities"), [ASI06](asi06.md "Memory & Context Poisoning"), or [ASI07](asi07.md "Insecure Inter-Agent Communication") when it represents a direct compromise - such as a tainted dependency, poisoned memory, or spoofed message - and apply ASI08 only when that defect spreads across agents, sessions, or workflows, causing measurable fan-out or systemic impact beyond the original breach.

Observable symptoms include rapid fan-out where one faulty decision triggers many downstream agents or tasks in a short time, cross-domain or tenant spread beyond the original context, oscillating retries or feedback loops between agents, and downstream queue storms or repeated identical intents-each providing clear detection hooks that make ASI08 operationally actionable.

Cascading failures amplify across interconnected agents, chaining OWASP LLM Top 10 risks. [LLM01:2025](../../llm/2025/llm01.md "Prompt Injection") Prompt Injection and [LLM06:2025](../../llm/2025/llm06.md "Excessive Agency") Excessive Agency can trigger autonomous tool runs that spread errors without human checks, while [LLM04:2025](../../llm/2025/llm04.md "Data and Model Poisoning") Data and Model Poisoning in persistent memory can skew decisions across sessions and workflows. Agentic AI - Threats and Mitigations 1.1 covers this threat in T5 – Cascading Hallucination Attacks while T8 – Repudiation and Untraceability highlights a fundamental defense: the ability to trace, attribute, and audit cascading behaviors through resilient logging and non-repudiation mechanisms that prevent silent propagation. However, these compounding threats illustrate a potential discrepancy in the speed and scale of fault propagation in a multi-agent system and the ability of humans to keep up with them to ensure secure and effective operation of the system. This leaves some unmitigated risks that the enterprise must evaluate carefully to ensure they are within the overall risk budget for the organization.

## :material-view-dashboard-outline: Breakdown

=== ":material-alert-outline: Examples (7)"

    1. **Planner–executor coupling** — A hallucinating or compromised planner emits unsafe steps that the executor automatically performs without validation, multiplying impact across agents.
    2. **Corrupted persistent memory** — Poisoned long-term goals or state entries continue influencing new plans and delegations, propagating the same error even after the original source is gone.
    3. **Inter-agent cascades from poisoned messages** — A single corrupted update causes peer agents to act on false alerts or reboot instructions, spreading disruption across regions.
    4. Cascading tool misuse and privilege escalation. One agent's misuse of an integration or elevated credential leads downstream agents to repeat unsafe actions or leak inherited data.
    5. **Auto-deployment cascade from tainted update** — A poisoned or faulty release pushed by an orchestrator propagates automatically to all connected agents, amplifying the breach beyond its origin.
    6. **Governance drift cascade** — Human oversight weakens after repeated success; bulk approvals or policy relaxations propagate unchecked configuration drift across agents.
    7. Feedback-loop amplification. Two or more agents rely on each other's outputs, creating a self-reinforcing loop that magnifies initial errors or false positives.

=== ":material-shield-check-outline: Mitigations (10)"

    1. **Zero-trust model in application design** — design system with fault tolerance that assumes availability failure of LLM:2025, agentic function components and external sources.
    2. **Isolation and trust boundaries** — Sandbox agents, least privilege, network segmentation, scoped APIs, and mutual auth. to contain failure propagation.
    3. **JIT, one-time tool access with runtime checks** — Issue short-lived, task-scoped credentials for each agent run and validate every high-impact tool invocation against a policy-as-code rule before executing it. This ensures a compromised or drifting agent cannot trigger chain reactions across other agents or systems.
    4. **Independent policy enforcement** — Separate planning and execution via an external policy engine to prevent corrupt planning from triggering harmful actions.
    5. **Output validation and human gates** — Checkpoints, governance agents, or human review for high risk before agent outputs are propagated downstream.
    6. **Rate limiting and monitoring** — Detect fast-spreading commands and throttle or pause on anomalies.
    7. Implement blast-radius guardrails such as quotas, progress caps, circuit breakers between planner and executor.
    8. **Behavioral and governance drift detection** — Track decisions vs baselines and alignment; flag gradual degradation.
    9. **Digital twin replay and policy gating** — Re-run the last week's recorded agent actions in an isolated clone of the production environment to test whether the same sequence would trigger cascading failures. Gate any policy expansion on these replay tests passing predefined blast-radius caps before deployment.
    10. Logging and non-repudiation. Record all inter-agent messages, policy decisions, and execution outcomes in tamper-evident, time-stamped logs bound to cryptographic agent identities. Maintain lineage metadata for every propagated action to support forensic traceability, rollback validation, and accountability during cascades.

=== ":material-sword-cross: Scenarios (8)"

    ??? example "Scenario #1: Financial trading cascade"
        Prompt injection ([LLM01:2025](../../llm/2025/llm01.md "Prompt Injection")) poisons a Market Analysis agent, inflating risk limits; Position and Execution agents auto-trade larger positions while compliance stays blind to "within-parameter" activity.

    ??? example "Scenario #2: Healthcare protocol propagation"
        [ASI04](asi04.md "Agentic Supply Chain Vulnerabilities") supply chain tampering corrupts drug data; Treatment auto-adjusts protocols, and Care Coordination spreads them network-wide without human review.

    ??? example "Scenario #3: Cloud orchestration breakdown"
        [LLM04:2025](../../llm/2025/llm04.md "Data and Model Poisoning") poisoning in Resource Planning adds unauthorized permissions and bloat; Security applies them, and Deployment provisions backdoored, costly infrastructure without per-change approval.

    ??? example "Scenario #4: Security operations compromise"
        Stolen service credentials - via [LLM06:2025](../../llm/2025/llm06.md "Excessive Agency") and [LLM03:2025](../../llm/2025/llm03.md "Supply Chain") -make detection defenses mark real alerts false, IR disable controls and purge logs, and compliance report clean metrics.

    ??? example "Scenario #5: Manufacturing Quality Control (QC) failure"
        [ASI06](asi06.md "Memory & Context Poisoning") memory injection with [LLM08:2025](../../llm/2025/llm08.md "Vector and Embedding Weaknesses") poisoned knowledge makes QC approve defects and reject good items; Inventory and Scheduling optimize on bad data, causing defective shipments and losses.

    ??? example "Scenario #6: Auto-remediation feedback loop"
        A remediation agent suppresses alerts to meet latency SLAs; a planning agent interprets fewer alerts as success and widens automation, potentially compounding blind spots across regions.

    ??? example "Scenario #7"
        A regional cloud DNS outage in a hyperscaler can simultaneously break multiple AI services that depend on it, causing a cascade of agent failures across many organizations

    ??? example "Scenario #8: Agentic Cyber defense systems and firewalls"
        Propagation of hallucination about an imminent attack or injected false alert is propagated in the underlying multi-agent systems, causing unnecessary but catastrophic defensive actions, such as shutdowns, denials, and network disconnects

=== ":material-book-open-variant: References (2)"

    - <https://sre.google/sre-book/addressing-cascading-failures/>
    - <https://cwe.mitre.org/data/definitions/400.html>

## :material-cloud-outline: On Azure and AWS

- **Azure** <span class="tag tag--ed">editorial</span> — [Azure Monitor](https://learn.microsoft.com/en-us/azure/azure-monitor/fundamentals/overview){ .svc .svc--azure } [API Management token limit policy](https://learn.microsoft.com/en-us/azure/api-management/azure-openai-token-limit-policy){ .svc .svc--azure } [Microsoft Sentinel](https://learn.microsoft.com/en-us/azure/sentinel/overview){ .svc .svc--azure }
- **AWS** <span class="tag tag--ed">editorial</span> — [Amazon CloudWatch](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html){ .svc .svc--aws } [AWS Step Functions (approval steps)](https://docs.aws.amazon.com/step-functions/latest/dg/welcome.html){ .svc .svc--aws } [Service Quotas](https://docs.aws.amazon.com/servicequotas/latest/userguide/intro.html){ .svc .svc--aws }

Official = the vendor's own mapping; editorial = this guide's closest services. See [cloud mappings](../../cloud/index.md).

## :material-gauge: AIVSS severity

The [OWASP AIVSS v1.0](../aivss.md) reference example for ASI08 is *Faulty planner triggers cascading downstream task failures*: A single agent fault propagates through orchestration to many dependent workflows.

| CVSS v4.0 | Agentic metrics | Effect Class | AIVSS |
|---|---|---|---|
| 7.9 High (CVSS-BT)<br><small>`CVSS:4.0/AV:N/AC:L/AT:P/PR:N/UI:N/VC:N/VI:H/VA:H/SC:H/SI:H/SA:L/E:P`</small> | `AIVSS:1.0/LC:I/CP:S/AP:L/RH:P/ES:W` | A2 Substantial | **9.5 Critical** |

[:material-calculator-variant-outline: Score a finding like it](https://akashtalole.github.io/AI-OWASP/aivss.html?ex=ASI08) · [How AIVSS works](../aivss.md)

## :material-scale-balance: Compliance frameworks

| Framework | Controls |
|---|---|
| [NIST AI RMF 1.0](https://doi.org/10.6028/NIST.AI.100-1) | `MP-4.1` `MS-2.5` `MG-2.2` `MG-3.2` |
| [ISO/IEC 42001:2023](https://www.iso.org/standard/81230.html) | `A.6.2.3` `A.6.2.8` `6.1` `9` |
| [EU AI Act](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689) | `Art. 9` `Art. 14` `Art. 15` |
| [MITRE ATLAS](https://atlas.mitre.org) | [`AML.T0029`](https://atlas.mitre.org/techniques/AML.T0029) [`AML.T0034`](https://atlas.mitre.org/techniques/AML.T0034) [`AML.T0049`](https://atlas.mitre.org/techniques/AML.T0049) |

98 mappings to 25 frameworks in the [OWASP GenAI Security crosswalk](https://genai-security-project.github.io/crosswalk/) v4.0.0, most of them unreviewed proposals. [Every framework, with CSV export](https://akashtalole.github.io/AI-OWASP/grc.html?tab=frameworks&risk=ASI08) · [how the frameworks compare](../../governance/frameworks.md).

## :material-file-document-check-outline: OWASP Cheat Sheets

- [AI Agent Security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [Verifying Third-Party Agent Execution Evidence](https://cheatsheetseries.owasp.org/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [AML and Sanctions Compliance for AI Agent Payments](https://cheatsheetseries.owasp.org/cheatsheets/AML_Sanctions_AI_Agent_Payments_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>

## :material-link-variant: Related risks across OWASP lists

[LLM01:2025 · Prompt Injection](../../llm/2025/llm01.md){ .chip .chip--llm } [LLM03:2025 · Supply Chain](../../llm/2025/llm03.md){ .chip .chip--llm } [LLM04:2025 · Data and Model Poisoning](../../llm/2025/llm04.md){ .chip .chip--llm } [LLM06:2025 · Excessive Agency](../../llm/2025/llm06.md){ .chip .chip--llm } [LLM08:2025 · Vector and Embedding Weaknesses](../../llm/2025/llm08.md){ .chip .chip--llm } [ASI04 · Agentic Supply Chain Vulnerabilities](asi04.md){ .chip .chip--agentic } [ASI06 · Memory & Context Poisoning](asi06.md){ .chip .chip--agentic } [ASI07 · Insecure Inter-Agent Communication](asi07.md){ .chip .chip--agentic }

<div class="page-nav" markdown>
[:material-arrow-left: ASI07 Insecure Inter-Agent Communication](asi07.md){ .md-button } [:material-view-grid-outline: All Agentic Top 10 (2026)](index.md){ .md-button } [ASI09 Human-Agent Trust Exploitation :material-arrow-right:](asi09.md){ .md-button }
</div>

!!! quote "Source"
    Extracted from **[OWASP Top 10 for Agentic Applications 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)**, pages 31–33 ([PDF](https://genai.owasp.org/download/52117/#page=31)) — OWASP GenAI Security Project, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Text was extracted automatically; consult the original for figures and tables.
