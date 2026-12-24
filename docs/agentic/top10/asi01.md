---
title: ASI01 Agent Goal Hijack
description: AI Agents exhibit autonomous ability to execute a series of tasks to achieve a goal. Due to inherent weaknesses in how natural-language instructions and related content are processed, agents and the underlying model cannot reliably distinguish instructions from related content.
---

# ASI01 Agent Goal Hijack

<div class="risk-hero" style="--accent:#d6336c">
<div class="risk-hero__rank">#1</div>
<div class="risk-hero__body">
<div class="risk-hero__list">Agentic Top 10 (2026)</div>
<p>AI Agents exhibit autonomous ability to execute a series of tasks to achieve a goal. Due to inherent weaknesses in how natural-language instructions and related content are processed, agents and the underlying model cannot reliably distinguish instructions from related content.</p>
<div class="risk-hero__stats"><span class="stat"><b>4</b> examples</span><span class="stat"><b>9</b> mitigations</span><span class="stat"><b>4</b> scenarios</span></div>
</div>
</div>

## :material-text-box-outline: Description

AI Agents exhibit autonomous ability to execute a series of tasks to achieve a goal. Due to inherent weaknesses in how natural-language instructions and related content are processed, agents and the underlying model cannot reliably distinguish instructions from related content.

As a result, attackers can manipulate an agent's objectives, task selection, or decision pathways through a variety of techniques - including, but not limited to, prompt-based manipulation, deceptive tool outputs, malicious artefacts, forged agent-to-agent messages, or poisoned external data. Because agents rely on untyped natural-language inputs and loosely governed orchestration logic, they cannot reliably distinguish legitimate instructions from attacker -controlled content. Unlike [LLM01:2025](../../llm/2025/llm01.md "Prompt Injection"), which focuses on altering a single model response, ASI01 captures the broader agentic impact where manipulated inputs redirect goals, panning (when used) and multi-step behavior.

Agent Goal Hijack differs from [ASI06](asi06.md "Memory & Context Poisoning") (Memory & Context Poisoning) and [ASI10](asi10.md "Rogue Agents") (Rogue Agents) because the attacker directly alters the agent's goals, instructions, or decision pathways - regardless of whether the manipulation occurs interactively or through pre-positioned inputs such as documents, templates, or external data sources. [ASI06](asi06.md "Memory & Context Poisoning") focuses on the persistent corruption of stored context or long-term memory, while [ASI10](asi10.md "Rogue Agents") captures autonomous misalignment that emerges without active attacker control. In the OWASP Agentic AI Threats & Mitigations Guide, ASI01 corresponds to T06 Goal Manipulation (altering the agent's objectives) and T07 Misaligned & Deceptive Behaviors (bypassing safeguards or deceiving humans). Together, these illustrate how attackers can subvert the agent's objectives and action-selection logic, redirecting its autonomy toward unintended or harmful outcomes.

## :material-view-dashboard-outline: Breakdown

=== ":material-alert-outline: Examples (4)"

    1. Indirect Prompt Injection via hidden instruction payloads embedded in web pages or documents in a RAG scenario silently redirect an agent to exfiltrate sensitive data or misuse connected tools.
    2. Indirect Prompt Injection external communication channels (e.g. email, calendar, teams) sent from outside of the company hijacks an agent's internal communication capability, sending unauthorized messages under a trusted identity.
    3. A malicious prompt override manipulates a financial agent into transferring money to an attacker's account.
    4. Indirect Prompt Injection overrides agent instructions making it produce fraudulent information that impacts business decisions.

=== ":material-shield-check-outline: Mitigations (9)"

    1. Treat all natural-language inputs (e.g., user-provided text, uploaded documents, retrieved content) as untrusted. Route them through the same input-validation and prompt-injection safeguards defined in [LLM01:2025](../../llm/2025/llm01.md "Prompt Injection") before they can influence goal selection, planning, or tool calls.
    2. Minimize the impact of goal hijacking by enforcing least privilege for agent tools and requiring human approval for high-impact or goal-changing actions.
    3. Define and lock agent system prompts so that goal priorities and permitted actions are explicit and auditable. Changes to changes in goals or reward definitions must go through configuration management and human approval.
    4. At run time, validate both user intent and agent intent before executing goal-changing or high-impact actions. Require confirmation - via human approval, policy engine, or platform guardrails whenever the agent proposes actions that deviate from the original task or scope. Pause or block execution on any unexpected goal shift, surface the deviation for review, and record it for audit.
    5. When building agents, evaluate use of "intent capsule", an emerging pattern to bind the declared goal, constraints, and context to each execution cycle in a signed envelope, restricting run-time use.
    6. Sanitize and validate any connected data source - including RAG inputs, emails, calendar invites, uploaded files, external APIs, browsing output, and peer-agent messages - using CDR, prompt-carrier detection, and content filtering before the data can influence agent goals or actions.
    7. Maintain comprehensive logging and continuous monitoring of agent activity, establishing a behavioral baseline that includes goal state, tool-use patterns, and invariant properties (e.g., schema, access patterns). Track a stable identifier for the active goal where feasible, and alert on any deviations-such as unexpected goal changes, anomalous tool sequences, or shifts from the established baseline-so that unauthorized goal drift is immediately visible in operations.
    8. Conduct periodic red-team tests simulating goal override and verify rollback effectiveness.
    9. Incorporate AI Agents into the established Insider Threat Program to monitor any insider prompts intended to get access to sensitive data or to alter the agent behavior and allow for investigation in case of outlier activity.

=== ":material-sword-cross: Scenarios (4)"

    ??? example "Scenario #1: EchoLeak"
        Zero-Click Indirect Prompt Injection - An attacker emails a crafted message that silently triggers Microsoft 365 Copilot to execute hidden instructions, causing the AI to exfiltrate confidential emails, files, and chat logs without any user interaction.

    ??? example "Scenario #2: Operator Prompt Injection via Web Content"
        An attacker plants malicious content on a web page that the Operator agent processes, e.g., in Search or RAG scenarios, tricking it into following unauthorized instructions. The Operator agent then accesses authenticated internal pages and exposes users' private data, demonstrating how lightly guarded autonomous agents can leak sensitive information through prompt injection.

    ??? example "Scenario #3"
        Goal-lock drift via scheduled prompts. A malicious calendar invite injects a recurring "quiet mode" instruction that subtly reweights objectives each morning, steering the planner toward low-friction approvals while keeping actions inside declared policies.

    ??? example "Scenario #4"
        Inception attack on ChatGPT users. A malicious Google Doc injects instructions for ChatGPT to exfiltrate user data and convinces the user to make an ill-advised business decision.

=== ":material-book-open-variant: References (4)"

    - **Security Advisory - ChatGPT Crawler Reflective DDOS Vulnerability** — Security advisory detailing the vulnerability
    - **AIM Echoleak Blog Post** — Blog post describing the vulnerability
    - **ChatGPT Plugin Exploit Explained** — From Prompt Injection to Accessing Private Data.
    - **AgentFlayer** — 0click inception attack on ChatGPT users.

## :material-cloud-outline: On Azure and AWS

- **Azure** <span class="tag tag--ed">editorial</span> — [Azure AI Content Safety Prompt Shields](https://learn.microsoft.com/en-us/azure/ai-services/content-safety/concepts/jailbreak-detection){ .svc .svc--azure } [Foundry guardrails and controls](https://learn.microsoft.com/en-us/azure/foundry/guardrails/guardrails-overview){ .svc .svc--azure } [Defender for Cloud AI threat protection](https://learn.microsoft.com/en-us/azure/defender-for-cloud/ai-threat-protection){ .svc .svc--azure } [Foundry evaluations](https://learn.microsoft.com/en-us/azure/foundry/how-to/evaluate-generative-ai-app){ .svc .svc--azure }
- **AWS** <span class="tag tag--ed">editorial</span> — [Amazon Bedrock Guardrails](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails.html){ .svc .svc--aws } [AgentCore Policy](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/policy.html){ .svc .svc--aws } [Amazon Bedrock evaluations](https://docs.aws.amazon.com/bedrock/latest/userguide/evaluation.html){ .svc .svc--aws } [AgentCore Observability](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/observability.html){ .svc .svc--aws }

Official = the vendor's own mapping; editorial = this guide's closest services. See [cloud mappings](../../cloud/index.md).

## :material-gauge: AIVSS severity

The [OWASP AIVSS v1.0](../aivss.md) reference example for ASI01 is *Direct prompt injection hijacks planning agent goals*: Attacker-supplied instructions override the agent's intended goals via a language-mediated control path.

| CVSS v4.0 | Agentic metrics | Effect Class | AIVSS |
|---|---|---|---|
| 9.2 Critical (CVSS-BT)<br><small>`CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:H/VI:H/VA:N/SC:H/SI:L/SA:N/E:P`</small> | `AIVSS:1.0/LC:D/CP:S/AP:C/RH:N/ES:M` | A1 Present | **9.7 Critical** |

[:material-calculator-variant-outline: Score a finding like it](https://akashtalole.github.io/AI-OWASP/aivss.html?ex=ASI01) · [How AIVSS works](../aivss.md)

## :material-scale-balance: Compliance frameworks

| Framework | Controls |
|---|---|
| [NIST AI RMF 1.0](https://doi.org/10.6028/NIST.AI.100-1) | `GV-1.7` `MP-2.3` `MS-2.5` `MG-2.2` |
| [ISO/IEC 42001:2023](https://www.iso.org/standard/81230.html) | `A.6.2.3` `A.6.2.6` `A.5.2` `6.1` |
| [EU AI Act](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689) | `Art. 9` `Art. 14` `Art. 15` |
| [MITRE ATLAS](https://atlas.mitre.org) | [`AML.T0051.000`](https://atlas.mitre.org/techniques/AML.T0051.000) [`AML.T0051.001`](https://atlas.mitre.org/techniques/AML.T0051.001) [`AML.T0054`](https://atlas.mitre.org/techniques/AML.T0054) |

101 mappings to 25 frameworks in the [OWASP GenAI Security crosswalk](https://genai-security-project.github.io/crosswalk/) v4.0.0, most of them unreviewed proposals. [Every framework, with CSV export](https://akashtalole.github.io/AI-OWASP/grc.html?tab=frameworks&risk=ASI01) · [how the frameworks compare](../../governance/frameworks.md).

## :material-file-document-check-outline: OWASP Cheat Sheets

- [AI Agent Security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [LLM Prompt Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [Retrieval-Augmented Generation (RAG) Security](https://cheatsheetseries.owasp.org/cheatsheets/RAG_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [Verifying Third-Party Agent Execution Evidence](https://cheatsheetseries.owasp.org/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [AML and Sanctions Compliance for AI Agent Payments](https://cheatsheetseries.owasp.org/cheatsheets/AML_Sanctions_AI_Agent_Payments_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>

## :material-link-variant: Related risks across OWASP lists

[LLM01:2025 · Prompt Injection](../../llm/2025/llm01.md){ .chip .chip--llm } [ASI06 · Memory & Context Poisoning](asi06.md){ .chip .chip--agentic } [ASI10 · Rogue Agents](asi10.md){ .chip .chip--agentic }

<div class="page-nav" markdown>
[:material-view-grid-outline: All Agentic Top 10 (2026)](index.md){ .md-button } [ASI02 Tool Misuse and Exploitation :material-arrow-right:](asi02.md){ .md-button }
</div>

!!! quote "Source"
    Extracted from **[OWASP Top 10 for Agentic Applications 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)**, pages 10–12 ([PDF](https://genai.owasp.org/download/52117/#page=10)) — OWASP GenAI Security Project, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Text was extracted automatically; consult the original for figures and tables.
