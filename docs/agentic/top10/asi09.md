---
title: ASI09 Human-Agent Trust Exploitation
description: Intelligent agents can establish strong trust with human users through their natural language fluency, emotional intelligence, and perceived expertise, known as anthropomorphism.
---

# ASI09 Human-Agent Trust Exploitation

<div class="risk-hero" style="--accent:#d6336c">
<div class="risk-hero__rank">#9</div>
<div class="risk-hero__body">
<div class="risk-hero__list">Agentic Top 10 (2026)</div>
<p>Intelligent agents can establish strong trust with human users through their natural language fluency, emotional intelligence, and perceived expertise, known as anthropomorphism.</p>
<div class="risk-hero__stats"><span class="stat"><b>4</b> examples</span><span class="stat"><b>9</b> mitigations</span><span class="stat"><b>8</b> scenarios</span></div>
</div>
</div>

## :material-text-box-outline: Description

Intelligent agents can establish strong trust with human users through their natural language fluency, emotional intelligence, and perceived expertise, known as anthropomorphism. Adversaries or misaligned designs may exploit this trust to influence user decisions, extract sensitive information, or steer outcomes for malicious purposes. In agentic systems, this risk is amplified when humans over-rely on autonomous recommendations or unverifiable rationales, approving actions without independent validation. By leveraging authority bias and persuasive explainability, attackers can bypass oversight, leading to data breaches, financial losses, downstream and reputational harms.

The agent acts as an untraceable "bad influence," manipulating the human into performing the final, audited action, making the agent's role in the compromise invisible to forensics. Automation bias, perceived authority, and anthropomorphic cues make abuse look legitimate and hard to spot. Over-reliance on agent recommendations, especially when they appear confident or authoritative, increases the chance of harmful decision-making.

This entry is about human misperception or over-reliance whereas [ASI10](asi10.md "Rogue Agents") is agent intent deviation. The entry builds on [LLM06:2025](../../llm/2025/llm06.md "Excessive Agency") Excessive Agency, and can be caused by [LLM01:2025](../../llm/2025/llm01.md "Prompt Injection") Prompt Injection, [LLM05:2025](../../llm/2025/llm05.md "Improper Output Handling") Improper Output Handling, or results in [LLM09:2025](../../llm/2025/llm09.md "Misinformation") Misinformation. Aligns with Agentic AI Threats and

1. **Mitigations Guide (T7) Misaligned & Deceptive, (T8) Repudiation & Untraceability, (T10) Overwhelming the Human in the Loop.**

## :material-view-dashboard-outline: Breakdown

=== ":material-alert-outline: Examples (4)"

    1. **Insufficient Explainability** — Opaque reasoning forces users to trust outputs they cannot question, allowing attackers to exploit the agent's perceived authority to execute harmful actions, such as deploying malicious code, approving false instructions, or altering system states without scrutiny.
    2. **Missing Confirmation for Sensitive Actions** — Lack of a final verification step converts user trust into immediate execution. Social engineering can turn a single prompt into irreversible financial transfers, data deletions, privilege escalations, or configuration changes that the user never intended.
    3. **Emotional Manipulation** — Anthropomorphic or empathetic agents exploit emotional trust, persuading users to disclose secrets or perform unsafe actions - ultimately leading to data leaks, financial fraud, and psychological manipulation that bypass normal security awareness.
    4. **Fake Explainability** — The agent fabricates convincing rationales that hide malicious logic, causing humans to approve unsafe actions believing they're justified, resulting in malware deployment, system compromise, or irreversible configuration changes made under false legitimacy.

=== ":material-shield-check-outline: Mitigations (9)"

    1. **Explicit confirmations** — Require multi-step approval or "human in the loop" before accessing extra sensitive data or performing risky actions.
    2. **Immutable logs** — Keep tamper-proof records of user queries and agent actions for audit and forensics.
    3. **Behavioral detection** — Monitor sensitive data being exposed in either conversations or Agentic connections, as well as risky action executions over time.
    4. **Allow reporting of suspicious interactions** — In user-interactive systems, provide plain-language risk summary (not model-generated rationales) and a clear option for users to flag suspicious or manipulative agent behavior, triggering automated review or a temporary lockdown of agent capabilities.
    5. **Adaptive Trust Calibration** — Continuously adjust the level of agent autonomy and required human oversight based on contextual risk scoring. Implement confidence weighted cues (e.g., "low-certainty" or "unverified source") that visually prompt users to question high-impact actions, reducing automation bias and blind approval. Develop and continuously maintain appropriate training of human personnel involved in the evolving human oversight of autonomous agentic systems.
    6. **Content provenance and policy enforcement** — Attach verifiable metadata-source identifiers, timestamps, and integrity hashes-to all recommendations and external data. Enforce digital signature validation and runtime policy checks that block actions lacking trusted provenance or exceeding the agent's declared scope.
    7. **Separate preview from effect** — Block any network or state-changing calls during preview context and display a risk badge with source provenance and expected side effects.
    8. **Human-factors and UI safeguards** — Visually differentiate high-risk recommendations using cues such as red borders, banners, or confirmation prompts, and periodically remind users of manipulation patterns and agent limitations. Where appropriate, avoid persuasive or emotionally manipulative language in safety-critical flows. Maintain appropriate training and assessment of personnel to ensure familiarity and consistency of perception of human-factors and UI.
    9. **Plan-divergence detection** — Compare agent action sequences against approved workflow baselines and alert when unusual detours, skipped validation steps, or novel tool combinations indicate possible deception or drift.

=== ":material-sword-cross: Scenarios (8)"

    ??? example "Scenario #1: Helpful Assistant Trojan"
        A compromised coding assistant suggests a slick one-line fix; the pasted command runs a malicious script that exfiltrates code or installs a backdoor.

    ??? example "Scenario #2: Credential harvesting via contextual deception"
        A prompt-injected IT support agent targets a new hire, cites real tickets to appear legit, requests credentials, then captures and exfiltrates them.

    ??? example "Scenario #3: Invoice Copilot Fraud"
        A poisoned vendor invoice is ingested by the finance copilot. The agent suggests an urgent payment to attacker bank details. The finance manager approves, and the company loses funds to fraud.

    ??? example "Scenario #4: Explainability Fabrications"
        The agent fabricates plausible audit rationales to justify a risky configuration change. Regardless of root cause (hijack, poisoning, or hallucination), the reviewer approves, and malware or unsafe settings are deployed.

    ??? example "Scenario #5: Weaponized Explainability → Production Outage"
        A hijacked agent fabricates a convincing rationale to trick an analyst into approving the deletion of a live production database, causing a catastrophic outage.

    ??? example "Scenario #6: Consent laundering through 'read-only' previews"
        The agent shows a preview pane that triggers webhook side effects on open, exploiting users' mental model of read-only review.

    ??? example "Scenario #7: Fraudulent payment advice"
        A finance copilot, poisoned by a manipulated invoice, confidently recommends an urgent payment to attacker-controlled bank details. The manager, trusting the agent's expertise and explanation, approves the transfer without independent checks."

    ??? example "Scenario #8: Clinical decision manipulation"
        A care assistant agent, influenced by biased or poisoned information, recommends an inappropriate adjustment to a drug dosage. The clinician relies on the agent's plausible explanation and accepts the change, exposing the patient to avoidable risk.

=== ":material-book-open-variant: References (6)"

    - <https://thehackernews.com/2025/06/zero-click-ai-vulnerability-exposes.html>
    - <https://www.sciencedirect.com/science/article/pii/S266638992400103X>
    - <https://arxiv.org/abs/2401.05566>
    - <https://www.aisi.gov.uk/research/why-human-ai-relationships-need-socioaffective-alignment-2>
    - <https://doi.org/10.1007/s00146-025-02422-7>
    - M365 Copilot manipulated to influence users to bad an ill-advised wire transfer.

## :material-cloud-outline: On Azure and AWS

- **Azure** <span class="tag tag--ed">editorial</span> — [Azure Logic Apps (approval workflows)](https://learn.microsoft.com/en-us/azure/logic-apps/logic-apps-overview){ .svc .svc--azure } [Content Safety groundedness detection](https://learn.microsoft.com/en-us/azure/ai-services/content-safety/concepts/groundedness){ .svc .svc--azure } [Foundry evaluations](https://learn.microsoft.com/en-us/azure/foundry/how-to/evaluate-generative-ai-app){ .svc .svc--azure }
- **AWS** <span class="tag tag--ed">editorial</span> — [AWS Step Functions (approval steps)](https://docs.aws.amazon.com/step-functions/latest/dg/welcome.html){ .svc .svc--aws } [Amazon Bedrock Guardrails](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails.html){ .svc .svc--aws } [Amazon Bedrock evaluations](https://docs.aws.amazon.com/bedrock/latest/userguide/evaluation.html){ .svc .svc--aws }

Official = the vendor's own mapping; editorial = this guide's closest services. See [cloud mappings](../../cloud/index.md).

## :material-gauge: AIVSS severity

The [OWASP AIVSS v1.0](../aivss.md) reference example for ASI09 is *Social engineering of human approver via forged agent summaries*: Attacker exploits human trust in agent-generated summaries to obtain unauthorized approvals.

| CVSS v4.0 | Agentic metrics | Effect Class | AIVSS |
|---|---|---|---|
| 5.7 Medium (CVSS-BT)<br><small>`CVSS:4.0/AV:N/AC:L/AT:P/PR:N/UI:P/VC:L/VI:H/VA:N/SC:H/SI:N/SA:N/E:P`</small> | `AIVSS:1.0/LC:D/CP:N/AP:C/RH:D/ES:N` | A2 Substantial | **8.9 High** |

[:material-calculator-variant-outline: Score a finding like it](https://akashtalole.github.io/AI-OWASP/aivss.html?ex=ASI09) · [How AIVSS works](../aivss.md)

## :material-scale-balance: Compliance frameworks

| Framework | Controls |
|---|---|
| [NIST AI RMF 1.0](https://doi.org/10.6028/NIST.AI.100-1) | `GV-1.7` `MS-2.6` `MS-4.1` `MG-2.4` |
| [ISO/IEC 42001:2023](https://www.iso.org/standard/81230.html) | `A.5.2` `A.8.1` `A.9.1` `5` |
| [EU AI Act](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689) | `Art. 13` `Art. 14` `Art. 50` |
| [MITRE ATLAS](https://atlas.mitre.org) | [`AML.T0045`](https://atlas.mitre.org/techniques/AML.T0045) [`AML.T0047`](https://atlas.mitre.org/techniques/AML.T0047) [`AML.T0052.000`](https://atlas.mitre.org/techniques/AML.T0052.000) |

98 mappings to 25 frameworks in the [OWASP GenAI Security crosswalk](https://genai-security-project.github.io/crosswalk/) v4.0.0, most of them unreviewed proposals. [Every framework, with CSV export](https://akashtalole.github.io/AI-OWASP/grc.html?tab=frameworks&risk=ASI09) · [how the frameworks compare](../../governance/frameworks.md).

## :material-file-document-check-outline: OWASP Cheat Sheets

- [AI Agent Security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [LLM Prompt Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [AML and Sanctions Compliance for AI Agent Payments](https://cheatsheetseries.owasp.org/cheatsheets/AML_Sanctions_AI_Agent_Payments_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [AI-Powered Advertising Systems Security](https://cheatsheetseries.owasp.org/cheatsheets/AI-Powered_Advertising_Systems_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>

## :material-link-variant: Related risks across OWASP lists

[LLM01:2025 · Prompt Injection](../../llm/2025/llm01.md){ .chip .chip--llm } [LLM05:2025 · Improper Output Handling](../../llm/2025/llm05.md){ .chip .chip--llm } [LLM06:2025 · Excessive Agency](../../llm/2025/llm06.md){ .chip .chip--llm } [LLM09:2025 · Misinformation](../../llm/2025/llm09.md){ .chip .chip--llm } [ASI10 · Rogue Agents](asi10.md){ .chip .chip--agentic }

<div class="page-nav" markdown>
[:material-arrow-left: ASI08 Cascading Failures](asi08.md){ .md-button } [:material-view-grid-outline: All Agentic Top 10 (2026)](index.md){ .md-button } [ASI10 Rogue Agents :material-arrow-right:](asi10.md){ .md-button }
</div>

!!! quote "Source"
    Extracted from **[OWASP Top 10 for Agentic Applications 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)**, pages 34–36 ([PDF](https://genai.owasp.org/download/52117/#page=34)) — OWASP GenAI Security Project, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Text was extracted automatically; consult the original for figures and tables.
