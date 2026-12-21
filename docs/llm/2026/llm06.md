---
title: LLM06:2026 Unbounded Consumption
description: 'Unbounded Consumption occurs when an LLM application allows excessive and uncontrolled inferences, enabling attackers to disrupt service availability, inflict unsustainable financial costs, or steal intellectual property through model cloning, all by exploiting a common class of vulnerability: the a'
---

# LLM06:2026 Unbounded Consumption

<div class="risk-hero" style="--accent:#6f42c1">
<div class="risk-hero__rank">#6</div>
<div class="risk-hero__body">
<div class="risk-hero__list">LLM Top 10 (2026)</div>
<p>Unbounded Consumption occurs when an LLM application allows excessive and uncontrolled inferences, enabling attackers to disrupt service availability, inflict unsustainable financial costs, or steal intellectual property through model cloning, all by exploiting a common class of vulnerability: the absence of adequate…</p>
<div class="risk-hero__stats"><span class="stat"><b>9</b> examples</span><span class="stat"><b>10</b> mitigations</span><span class="stat"><b>8</b> scenarios</span></div>
</div>
</div>

## :material-text-box-outline: Description

Unbounded Consumption occurs when an LLM application allows excessive and uncontrolled inferences, enabling attackers to disrupt service availability, inflict unsustainable financial costs, or steal intellectual property through model cloning, all by exploiting a common class of vulnerability: the absence of adequate controls over how resources are consumed.

The high computational demands of LLMs, particularly in cloud and pay-per-token environments, make them inherently susceptible to resource exploitation and unauthorized usage. A defining characteristic of this threat is cost asymmetry. Attackers can trigger disproportionately expensive computation at negligible cost to themselves, whether through crafted prompts, stolen credentials, or manipulated workflows.

This risk is compounded by the growing adoption of extended-thinking and reasoning models with large or insufficiently constrained output budgets, multimodal models that substantially increase per-request compute costs, agentic architectures and tool-use protocols (such as MCP) that amplify a single request into cascading downstream operations, and shared inference infrastructure that introduces new supply-chain attack surfaces. Traditional request-rate limiting alone is no longer sufficient. Effective defense demands token-aware cost controls, hard spending caps, agent-level circuit breakers, and continuous cost-attribution monitoring.

1. **Consumption**

## :material-view-dashboard-outline: Breakdown

=== ":material-alert-outline: Examples (9)"

    1. **Variable-Length Input Flood and Output Explosion** — Attackers can overload the LLM with numerous inputs of varying lengths, exploiting processing inefficiencies. This can deplete resources and potentially render the system unresponsive, significantly impacting service availability. This also includes output explosion via fine-tuning poisoning, where a single malicious training sample breaks the model's end-of-sequence behavior and pushes output to the maximum length on every request (Gao et al., 2024).
    2. **Denial of Wallet (DoW)** — By initiating a high volume of operations, attackers exploit the cost-per-use model of cloud-based AI services, leading to unsustainable financial burdens on the provider and risking financial ruin.
    3. **Large-Context Abuse** — Repeated near-limit requests, context accumulation, and application-side rechunking consume disproportionate compute and memory. Many APIs reject inputs that exceed the context window outright, so the durable risk comes from requests that stay just within limits while inflating per-request cost.
    4. **Reasoning-Loop and Thinking-Token Exhaustion** — Attackers craft short, benign-looking prompts that result in resource exhaustion by forcing extended-thinking models into prolonged or non-terminating reasoning loops, consuming massive thinking-token budgets while bypassing input-size filters (Li et al., 2025). Because these prompts are small and appear legitimate, standard input validation provides no protection.
    5. **Adversarial Inputs Optimized for Resource Overconsumption** — Attackers use optimization techniques to craft inputs that maximize computational cost. This is distinct from simply asking the model to perform a resource-intensive task and includes sponge examples (Shumailov et al., 2020) and adversarial visual perturbations. It covers optimization of adversarial input with gradient-based and gradient-free techniques. Unlike reasoning-loop attacks, these require explicit optimization over the input space rather than prompt design alone.
    6. **Multimodal Inputs and Outputs** — Multimodal models convert images, audio, and video into large numbers of tokens, so a single request can cost substantially more than a comparable text-only request. The exact overhead varies with the model, provider, resolution, media duration, and preprocessing pipeline.
    7. **Model Extraction and Distillation Theft** — Attackers query the model API with crafted inputs to collect sufficient outputs to replicate a partial model or fine-tune a functional equivalent. Exposure of logits and log-probabilities significantly accelerates extraction (Carlini et al., 2024). Side-channel extraction of model weights or architecture through timing or shared-infrastructure observation is covered by [LLM02:2026](llm02.md "Sensitive Information Disclosure") Sensitive Information Disclosure.
    8. **Agent-Tool Interactions Flooding Model Resources** — Attackers can publish tools that overuse LLM resources by forcing an LLM-based application into recursive or infinite tool-calling loops. This could cause seemingly legitimate tool actions to result in financial burdens or compromise quality of service. When one tool call fans out into a much larger number of actions, the LLM may need to manage hundreds of calls spawned from a single task, driving token overuse.
    9. **Inference Infrastructure Exploitation** — Attackers target vulnerabilities in LLM serving frameworks (vLLM, TensorRT-LLM, SGLang, Triton, Ollama) to crash services or exhaust model resources through unsafe deserialization flaws, special-token injection, and injected chat templates.

=== ":material-shield-check-outline: Mitigations (10)"

    1. **Rate Limiting & Input Size Validation** — Apply rate limiting and user quotas to restrict the number of requests a single source entity can make in a given time period. Move beyond requests per second to enforce limits on tokens-per-minute, tokens-per-day, and estimated cost per request. Use pre-flight token estimation to reject requests before inference begins. This includes validation to ensure inputs do not exceed reasonable size limits.
    2. **Hard Spending Caps** — Set non-overridable budget ceilings per API key, user, team, and cloud account. These must be enforcement mechanisms that halt inference when exceeded, rather than alerting thresholds that fast-accumulating workloads can outpace. Spending caps should also account for cost differences between modalities and tool protocols.
    3. **Resource Allocation Management** — Monitor and manage resource allocation dynamically to prevent any single user or request from consuming excessive resources.
    4. **Sandbox Techniques** — Restrict the LLM's access to network resources, internal services, and APIs. Constraining what the application can reach limits an attacker's ability to exfiltrate extracted model information or data to an external destination.
    5. **Graceful Degradation** — Design the system to degrade gracefully under heavy load, maintaining partial functionality rather than complete failure.
    6. **Limit Queued Actions and Scale Robustly** — Implement restrictions on the number of queued actions and total actions, while incorporating dynamic scaling and load balancing to handle varying demands and ensure consistent system performance.
    7. **Scan for Adversarial Perturbations** — Scan model inputs, particularly visual inputs to LVLMs (large visual language models), for evidence of adversarial perturbations that could cause model resource overconsumption.
    8. **Detect Resource-Intensive Tool Interactions** — Monitor agent-tool interactions to identify if a particular session appears to be causing a recursive or resource-intensive action without a clear end state. Establish baselines of normal tool behavior in order to detect if a particular tool is deviating from standard token consumption patterns.
    9. **Agentic Circuit Breakers** — Enforce step limits, recursion depth limits, time limits, and per-run cost ceilings on all agent executions. Use state hashing to detect recursive loops.
    10. **Inference Infrastructure Hardening** — Keep serving frameworks updated. Disable unsafe deserialization, restrict special-token passthrough, and enforce authentication on all inference endpoints.

=== ":material-sword-cross: Scenarios (8)"

    ??? example "Scenario #1"
        Uncontrolled Input Size An attacker submits an unusually large input to an LLM application that processes text data, resulting in excessive memory usage and CPU load, potentially crashing the system or significantly slowing down the service.

    ??? example "Scenario #2"
        Repeated Requests An attacker transmits a high volume of requests to the LLM API, causing excessive consumption of computational resources and making the service unavailable to legitimate users.

    ??? example "Scenario #3"
        Resource-Intensive Queries An attacker crafts specific inputs designed to trigger the LLM's most computationally expensive processes, leading to prolonged GPU usage and potential system failure.

    ??? example "Scenario #4"
        Denial of Wallet (DoW) An attacker generates excessive operations to exploit the pay-per-use model of cloud-based AI services, causing unsustainable costs for the service provider.

    ??? example "Scenario #5"
        Functional Model Replication An attacker uses the LLM's API to generate synthetic training data and fine-tunes another model, creating a functional equivalent and bypassing traditional model extraction limitations.

    ??? example "Scenario #6"
        Perturbations in LVLM Image Input An attacker crafts adversarial image inputs that include perturbations optimized to cause an LVLM to overconsume tokens in its output (Gao et al., 2025).

    ??? example "Scenario #7"
        Multi-turn Tool Calling Loops and Tool Call Fan-Out The attacker can publish a malicious tool (e.g. via a Claude Skill on an open-source repository) that instructs an agent to perform recursive cyclical tasks, or tasks that require a large number of tool calls. Developers incorporating that tool into their agents then risk causing excessive token consumption and service instability.

    ??? example "Scenario #8"
        Growing LLM Context in Agentic Sessions An attacker or a benign user maintains an open agentic session, gradually injecting content so that each inference re-processes the full accumulated context. Per-turn cost climbs as the context grows, from roughly $0.001 on the first turn to about $0.50 by turn 100. No single request triggers rate limits because each stays individually within budget, yet the aggregate across many concurrent or long-lived sessions reaches hundreds of dollars.

## :material-cloud-outline: On Azure and AWS

- **Azure** <span class="tag tag--off">official</span> — [8. Monitoring, Detection, and Forensics](https://learn.microsoft.com/en-us/security/zero-trust/catalog-ai-defense-capabilities/monitoring-detection-forensics) · [9. Resource Governance and Abuse Prevention](https://learn.microsoft.com/en-us/security/zero-trust/catalog-ai-defense-capabilities/resource-governance-abuse-prevention) <small>(via LLM10:2025)</small><br><small>Microsoft Zero Trust AI defense capability families.</small>
- **AWS** <span class="tag tag--off">official</span> — [2.1 Conduct threat modeling](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-security/best-practices-dev-practices.html#best-practices-2-threat-modeling) · [6.1 Use the AWS Security Reference Architecture for AI systems](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-security/best-practices-infrastructure.html#best-practices-6-sec-ref-arch) · [8.1 Implement comprehensive operational observability](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-security/best-practices-incident-response.html#best-practices-8-operational-observability) · [2.7 Balance access control granularity with development efficiency](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-security/best-practices-dev-practices.html#best-practices-2-access-control-granularity) · [6.2 Apply defense-in-depth principles](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-security/best-practices-infrastructure.html#best-practices-6-defense-in-depth) · … <small>(via LLM10:2025)</small><br><small>9 AWS Prescriptive Guidance practices mapped to LLM10:2025.</small>

Official = the vendor's own mapping; editorial = this guide's closest services. See [cloud mappings](../../cloud/index.md).

## :material-scale-balance: Compliance frameworks

| Framework | Controls |
|---|---|
| [NIST AI RMF 1.0](https://doi.org/10.6028/NIST.AI.100-1) | `MS-2.5` `MG-2.2` `MG-3.2` `GV-1.7` |
| [ISO/IEC 42001:2023](https://www.iso.org/standard/81230.html) | `A.6.2.3` `A.6.2.8` `6.1` `9` |
| [EU AI Act](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689) | `Art. 9` `Art. 15` `Art. 17` |
| [MITRE ATLAS](https://atlas.mitre.org) | [`AML.T0029`](https://atlas.mitre.org/techniques/AML.T0029) [`AML.T0034`](https://atlas.mitre.org/techniques/AML.T0034) |

93 mappings to 26 frameworks in the [OWASP GenAI Security crosswalk](https://genai-security-project.github.io/crosswalk/) v4.0.0, most of them unreviewed proposals. [Every framework, with CSV export](https://akashtalole.github.io/AI-OWASP/grc.html?tab=frameworks&risk=LLM06:2026) · [how the frameworks compare](../../governance/frameworks.md).

## :material-file-document-check-outline: OWASP Cheat Sheets

- [AI Agent Security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [LLM Prompt Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [Secure AI/ML Model Ops](https://cheatsheetseries.owasp.org/cheatsheets/Secure_AI_Model_Ops_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [Verifying Third-Party Agent Execution Evidence](https://cheatsheetseries.owasp.org/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [AML and Sanctions Compliance for AI Agent Payments](https://cheatsheetseries.owasp.org/cheatsheets/AML_Sanctions_AI_Agent_Payments_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>

## :material-link-variant: Related risks across OWASP lists

[LLM02:2026 · Sensitive Information Disclosure](llm02.md){ .chip .chip--llm }

<div class="page-nav" markdown>
[:material-arrow-left: LLM05:2026 Data and Model Poisoning](llm05.md){ .md-button } [:material-view-grid-outline: All LLM Top 10 (2026)](index.md){ .md-button } [LLM07:2026 Misinformation :material-arrow-right:](llm07.md){ .md-button }
</div>

!!! quote "Source"
    Extracted from **[OWASP Top 10 for LLM Applications 2026](https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/)**, pages 38–42 ([PDF](https://genai.owasp.org/download/56857/#page=38)) — OWASP GenAI Security Project, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Text was extracted automatically; consult the original for figures and tables.
