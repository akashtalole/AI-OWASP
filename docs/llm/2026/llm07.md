---
title: LLM07:2026 Misinformation
description: Misinformation occurs when an LLM or LLM-enabled application produces incorrect, incomplete, unsupported, or misleading information that appears credible enough to influence a human decision, an automated workflow, or an agent action. The core risk is that the incorrect output is trusted and acted u
---

# LLM07:2026 Misinformation

<div class="risk-hero" style="--accent:#6f42c1">
<div class="risk-hero__rank">#7</div>
<div class="risk-hero__body">
<div class="risk-hero__list">LLM Top 10 (2026)</div>
<p>Misinformation occurs when an LLM or LLM-enabled application produces incorrect, incomplete, unsupported, or misleading information that appears credible enough to influence a human decision, an automated workflow, or an agent action. The core risk is that the incorrect output is trusted and acted upon.</p>
<div class="risk-hero__stats"><span class="stat"><b>7</b> examples</span><span class="stat"><b>10</b> mitigations</span><span class="stat"><b>7</b> scenarios</span></div>
</div>
</div>

## :material-text-box-outline: Description

Misinformation occurs when an LLM or LLM-enabled application produces incorrect, incomplete, unsupported, or misleading information that appears credible enough to influence a human decision, an automated workflow, or an agent action. The core risk is that the incorrect output is trusted and acted upon.

In modern systems, model outputs drive tool calls, generate code, infer system state, authorize actions, and coordinate across agents. This makes misinformation a system-level failure that can lead to financial loss, security incidents, safety risks, or operational disruption.

In agentic systems, misinformation often manifests as incorrect state, reasoning, or evidence that is consumed by downstream components, leading directly to unintended actions.

Misinformation can arise from hallucination, incomplete or stale context, weak grounding, ambiguous prompts, biased or corrupted data, misleading summaries, or unvalidated tool outputs. It can also be deliberately induced by attackers. Where the root cause is prompt injection, poisoning, or supply chain compromise, those risks should be referenced separately. The execution and handling of unsafe generated code is covered by [LLM10:2026](llm10.md "Improper Output Handling") Improper Output Handling, and the registration of hallucinated package names as a supply-chain vector is covered by [LLM04:2026](llm04.md "Supply Chain") Supply Chain. This entry focuses on the resulting failure mode: a false representation that drives a harmful decision or action.

Overreliance remains a key factor. Humans and systems often treat fluent, confident, or well-structured outputs as authoritative. In agentic architectures, this overreliance is frequently embedded in system design.

## :material-view-dashboard-outline: Breakdown

=== ":material-alert-outline: Examples (7)"

    1. **Unsupported or False Decision Support** — Incorrect or unsupported information influences business, legal, healthcare, financial, or operational decisions.
    2. **Incorrect State Inference in Workflows** — An LLM infers that a condition has been met when it has not, triggering unintended actions.
    3. **Incorrect or Fabricated Code and Dependencies** — The model produces incorrect code recommendations or references non-existent (hallucinated) packages (Spracklen et al., 2025).
    4. **Misleading Summaries and Critical Omissions** — Summaries omit key constraints, exceptions, timestamps, or risks.
    5. **Adversarially Induced Misinformation** — Attackers craft inputs that cause false claims or omission of critical facts.
    6. **Cross-Agent Misinformation Propagation** — Incorrect outputs propagate across agents and workflows.
    7. **Forged or Misattributed Evidence** — Fabricated or manipulated content is presented as authoritative evidence.

=== ":material-shield-check-outline: Mitigations (10)"

    1. **Ground Claims Before Action** — Require outputs to be grounded in authoritative and current sources.
    2. **Implement Claim-Check-Act Patterns** — Separate generation from execution and verify claims before acting.
    3. **Validate Tool Calls** — Check arguments, authorization, preconditions, and current state before execution.
    4. **Use Verification Signals (Not Just Confidence)** — Incorporate groundedness and consistency checks.
    5. **Enforce Runtime Verification for High-Impact Actions** — Introduce approval workflows and system checks.
    6. **Detect and Prevent Omission Failures** — Require structured outputs with mandatory fields.
    7. **Limit Blast Radius** — Apply least privilege, sandboxing, and rate limits.
    8. **Monitor and Test for Misinformation** — Log claims, evidence, and outcomes, and test adversarial scenarios.
    9. **Calibrate Human and System Trust** — Distinguish verified facts from assumptions.
    10. **Adversarial Evaluation and Continuous Testing** — Regularly test workflows against misleading scenarios.

=== ":material-sword-cross: Scenarios (7)"

    ??? example "Scenario #1"
        Hallucinated Dependency Recommendation A coding assistant recommends a plausible but non-existent package, which an attacker has pre-registered under the hallucinated name, so a developer who trusts the suggestion installs attacker-controlled code (Spracklen et al., 2025).

    ??? example "Scenario #2"
        Incorrect Policy Decision by Agent A customer-service agent misreads a policy and approves a refund that violates the terms, resulting in financial loss.

    ??? example "Scenario #3"
        Omission in Safety-Critical Summary A clinical summary omits a drug contraindication, and a clinician acts on the incomplete recommendation.

    ??? example "Scenario #4"
        Adversarially Induced False Reasoning An attacker seeds a support forum with false remediation steps that a troubleshooting agent retrieves and repeats as a trusted recommendation.

    ??? example "Scenario #5"
        False Alert Triggers Automated Response A security agent misclassifies normal traffic as an intrusion and automatically blocks a production network segment, causing an outage.

    ??? example "Scenario #6"
        Cross-Agent Trust Failure A retrieval agent reports a customer as identity-verified when it is not, and a downstream payment agent trusts that state and releases funds.

    ??? example "Scenario #7"
        Fabricated Task Completion An agent reports that a nightly database backup completed when it never ran, and a later restore fails because no backup exists.

## :material-cloud-outline: On Azure and AWS

- **Azure** <span class="tag tag--off">official</span> — [1. Govern, Assure, and Respond](https://learn.microsoft.com/en-us/security/zero-trust/catalog-ai-defense-capabilities/govern-assure-respond) · [5. Model Hardening and Alignment](https://learn.microsoft.com/en-us/security/zero-trust/catalog-ai-defense-capabilities/model-hardening-alignment) <small>(via LLM09:2025)</small><br><small>Microsoft Zero Trust AI defense capability families.</small>
- **AWS** <span class="tag tag--off">official</span> — [1.1 Use deterministic execution logic unless AI is needed](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-security/best-practices-system-design.html#best-practices-1-deterministic-execution-logic) · [2.1 Conduct threat modeling](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-security/best-practices-dev-practices.html#best-practices-2-threat-modeling) · [3.1 Conduct model system card reviews](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-security/best-practices-eval-suites.html#best-practices-3-model-card-reviews) · [6.1 Use the AWS Security Reference Architecture for AI systems](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-security/best-practices-infrastructure.html#best-practices-6-sec-ref-arch) · [8.1 Implement comprehensive operational observability](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-security/best-practices-incident-response.html#best-practices-8-operational-observability) · … <small>(via LLM09:2025)</small><br><small>10 AWS Prescriptive Guidance practices mapped to LLM09:2025.</small>

Official = the vendor's own mapping; editorial = this guide's closest services. See [cloud mappings](../../cloud/index.md).

## :material-scale-balance: Compliance frameworks

| Framework | Controls |
|---|---|
| [NIST AI RMF 1.0](https://doi.org/10.6028/NIST.AI.100-1) | `GV-1.7` `MS-2.6` `MS-4.1` `MG-2.4` |
| [ISO/IEC 42001:2023](https://www.iso.org/standard/81230.html) | `A.5.2` `A.6.2.8` `A.8.1` `A.9.1` |
| [EU AI Act](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689) | `Art. 13` `Art. 50` `Art. 55(1)(a)` |
| [MITRE ATLAS](https://atlas.mitre.org) | [`AML.T0045`](https://atlas.mitre.org/techniques/AML.T0045) [`AML.T0047`](https://atlas.mitre.org/techniques/AML.T0047) |

95 mappings to 26 frameworks in the [OWASP GenAI Security crosswalk](https://genai-security-project.github.io/crosswalk/) v4.0.0, most of them unreviewed proposals. [Every framework, with CSV export](https://akashtalole.github.io/AI-OWASP/grc.html?tab=frameworks&risk=LLM07:2026) · [how the frameworks compare](../../governance/frameworks.md).

## :material-file-document-check-outline: OWASP Cheat Sheets

- [AI Agent Security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [LLM Prompt Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [Secure AI/ML Model Ops](https://cheatsheetseries.owasp.org/cheatsheets/Secure_AI_Model_Ops_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [AML and Sanctions Compliance for AI Agent Payments](https://cheatsheetseries.owasp.org/cheatsheets/AML_Sanctions_AI_Agent_Payments_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [AI-Powered Advertising Systems Security](https://cheatsheetseries.owasp.org/cheatsheets/AI-Powered_Advertising_Systems_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>

## :material-link-variant: Related risks across OWASP lists

[LLM04:2026 · Supply Chain](llm04.md){ .chip .chip--llm } [LLM10:2026 · Improper Output Handling](llm10.md){ .chip .chip--llm }

<div class="page-nav" markdown>
[:material-arrow-left: LLM06:2026 Unbounded Consumption](llm06.md){ .md-button } [:material-view-grid-outline: All LLM Top 10 (2026)](index.md){ .md-button } [LLM08:2026 Hidden Context Exposure :material-arrow-right:](llm08.md){ .md-button }
</div>

!!! quote "Source"
    Extracted from **[OWASP Top 10 for LLM Applications 2026](https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/)**, pages 43–45 ([PDF](https://genai.owasp.org/download/56857/#page=43)) — OWASP GenAI Security Project, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Text was extracted automatically; consult the original for figures and tables.
