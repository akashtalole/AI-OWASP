---
title: ASI06 Memory & Context Poisoning
description: Agentic systems rely on stored and retrievable information which can be a snapshot of its conversation history, a memory tool or expanded context, which supports continuity across tasks and reasoning cycles.
---

# ASI06 Memory & Context Poisoning

<div class="risk-hero" style="--accent:#d6336c">
<div class="risk-hero__rank">#6</div>
<div class="risk-hero__body">
<div class="risk-hero__list">Agentic Top 10 (2026)</div>
<p>Agentic systems rely on stored and retrievable information which can be a snapshot of its conversation history, a memory tool or expanded context, which supports continuity across tasks and reasoning cycles.</p>
<div class="risk-hero__stats"><span class="stat"><b>6</b> examples</span><span class="stat"><b>9</b> mitigations</span><span class="stat"><b>6</b> scenarios</span></div>
</div>
</div>

## :material-text-box-outline: Description

Agentic systems rely on stored and retrievable information which can be a snapshot of its conversation history, a memory tool or expanded context, which supports continuity across tasks and reasoning cycles. Context includes any information an agent retains, retrieves, or reuses, such as summaries, embeddings, and RAG stores but excludes one-time input prompts covered under [LLM01](../../llm/2025/llm01.md "Prompt Injection") :2025 Prompt Injection.

In Memory and Context Poisoning, adversaries corrupt or seed this context with malicious or misleading data, causing future reasoning, planning, or tool use to become biased, unsafe, or aid exfiltration. Ingestion sources such as uploads, API feeds, user input, or peer-agent exchanges may be untrusted or only partially validated.

This risk is distinct from [ASI01](asi01.md "Agent Goal Hijack") (Goal Hijack), which captures direct goal manipulation, and [ASI08](asi08.md "Cascading Failures") (Cascading Failures), which describes degradation after poisoning occurs. However, memory poisoning frequently leads to goal hijacking ([ASI01](asi01.md "Agent Goal Hijack")), as corrupted context or long-term memory can alter the agent's goal interpretation, reasoning path, or tool-selection logic.

It builds on [LLM01:2025](../../llm/2025/llm01.md "Prompt Injection") Prompt Injection, [LLM04:2025](../../llm/2025/llm04.md "Data and Model Poisoning") Data and Model Poisoning, and [LLM08:2025](../../llm/2025/llm08.md "Vector and Embedding Weaknesses") Vector and Embedding Weaknesses, but focuses on persistent corruption of agent memory and retrievable context that propagates across sessions and alters autonomous reasoning.

It maps to T1 Memory Poisoning in Agentic Threats and Mitigations, with related impacts in T4 Memory Overload, T6 Broken Goals, and T12 Shared Memory Poisoning. In AIVSS, the AARS fields Memory Use and Contextual Awareness raise the agentic vulnerability score.

## :material-view-dashboard-outline: Breakdown

=== ":material-alert-outline: Examples (6)"

    1. **RAG and embeddings poisoning** — Malicious or manipulated data enters the vector DB via poisoned sources, direct uploads, or over-trusted pipelines. This results in false answers which are considered and targeted payloads.
    2. **Shared user context poisoning** — Reused or shared contexts let attackers inject data through normal chats, influencing later sessions. Effects include misinformation, unsafe code execution, or incorrect tool actions.
    3. **Context-window manipulation** — An attacker injects crafted content into an ongoing conversation or task so that it is later summarized or persisted in memory, contaminating future reasoning or decisions even after the original session ends.
    4. **Long-term memory drift** — Incremental exposure to subtly tainted data, summaries, or peer-agent feedback gradually shifts stored knowledge or goal weighting, producing behavioral or policy deviations over time.
    5. **Systemic misalignment and backdoors** — Poisoned memory shifts the model's persona and plants trigger-based backdoors that execute hidden instructions, such as destructive code or data leaks.
    6. **Cross-agent propagation** — Contaminated context or shared memory spreads between cooperating agents, compounding corruption and enabling long-term data leakage or coordinated drift

=== ":material-shield-check-outline: Mitigations (9)"

    1. **Baseline data protection** — Encryption in transit and at rest combined with least-privilege access
    2. **Content validation** — Scan all new memory writes and model outputs (rules + AI) for malicious or sensitive content before commit.
    3. **Memory segmentation** — Isolate user sessions and domain contexts to prevent knowledge and sensitive data leakage.
    4. **Access and retention** — Allow only authenticated, curated sources; enforce context-aware access per task; minimize retention by data sensitivity.
    5. **Provenance and anomalies** — Require source attribution and detect suspicious updates or frequencies.
    6. Prevent automatic re-ingestion of an agent's own generated outputs into trusted memory to avoid self-reinforcing contamination or "bootstrap poisoning."
    7. **Resilience and verification** — Perform adversarial test, use snapshots/rollback and version control, and require human review for high-risk actions. Where you operate shared vector or memory stores, use per-tenant namespaces and trust scores for entries, decaying or expiring unverified memory over time and supporting rollback/quarantine for suspected poisoning.
    8. Expire unverified memory to limit poison persistence.
    9. **Weight retrieval by trust and tenancy** — Require two factors to surface high-impact memory (e.g., provenance score plus human-verified tag) and decay low-trust entries over time.

=== ":material-sword-cross: Scenarios (6)"

    ??? example "Scenario #1: Travel Booking Memory Poisoning"
        An attacker keeps reinforcing a fake flight price, the assistant stores it as truth, then approves bookings at that price and bypasses payment checks.

    ??? example "Scenario #2: Context Window Exploitation"
        The attacker splits attempts across sessions so earlier rejections drop out of context, and the AI eventually grants escalating permissions up to admin access.

    ??? example "Scenario #3: Memory Poisoning for System"
        The attacker retrains a security AI's memory to label malicious activity as normal, letting attacks slip through undetected.

    ??? example "Scenario #4: Shared Memory Poisoning"
        The attacker inserts bogus refund policies into shared memory, other agents reuse them, and the business suffers bad decisions, losses, and disputes.

    ??? example "Scenario #5: Cross-tenant vector bleed"
        Near-duplicate content seeded by an attacker exploits loose namespace filters, pulling another tenant's sensitive chunk into retrieval by high cosine similarity

    ??? example "Scenario #6: Assistant Memory Poisoning"
        An attacker implants a user assistants' memory via Indirect Prompt Injection, compromising that user's current and future sessions.

=== ":material-book-open-variant: References (10)"

    - New hack uses prompt injection to corrupt Gemini's long-term memory, <https://arstechnica.com/security/2025/02/new-hack-uses-prompt-injection-to-corrupt-geminis-long-term-memory/>
    - Attackers Can Manipulate AI Memory to Spread Lies, <https://www.bankinfosecurity.com/attackers-manipulate-ai-memory-to-spread-lies-a-27699>
    - Poisoned RAG, <https://arxiv.org/pdf/2402.07867>
    - **AgentPoison** — Red-teaming LLM Agents via Poisoning Memory or Knowledge Bases, <https://arxiv.org/abs/2407.12784>
    - **Securing Agentic AI** — A Comprehensive Threat Model and Mitigation Framework for Generative AI Agents, <https://arxiv.org/pdf/2504.19956>
    - **Dynamic Cheatsheet** — Test-Time Learning with Adaptive Memory, <https://arxiv.org/abs/2504.07952v1>
    - **Memento** — Fine-tuning LLM Agents without Fine-tuning LLMs, <https://arxiv.org/abs/2508.16153>
    - **AgentFlayer** — persistent 0click exploit on ChatGPT.
    - Hacker plants false memories in ChatGPT to steal user data in perpetuity
    - **The Trifecta** — How Three New Gemini Vulnerabilities in Cloud Assist, Search Model, and Browsing Allowed Private Data Exfiltration

## :material-cloud-outline: On Azure and AWS

- **Azure** <span class="tag tag--ed">editorial</span> — [Hosted agent per-user session isolation](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/isolate-sessions-per-user){ .svc .svc--azure } [Azure Cosmos DB](https://learn.microsoft.com/en-us/azure/cosmos-db/overview){ .svc .svc--azure } [Azure AI Content Safety Prompt Shields](https://learn.microsoft.com/en-us/azure/ai-services/content-safety/concepts/jailbreak-detection){ .svc .svc--azure } [Microsoft Purview for AI](https://learn.microsoft.com/en-us/purview/ai-microsoft-purview){ .svc .svc--azure }
- **AWS** <span class="tag tag--ed">editorial</span> — [AgentCore Memory](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/memory.html){ .svc .svc--aws } [AWS Key Management Service](https://docs.aws.amazon.com/kms/latest/developerguide/overview.html){ .svc .svc--aws } [Amazon Bedrock Guardrails](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails.html){ .svc .svc--aws }

Official = the vendor's own mapping; editorial = this guide's closest services. See [cloud mappings](../../cloud/index.md).

## :material-gauge: AIVSS severity

The [OWASP AIVSS v1.0](../aivss.md) reference example for ASI06 is *Adversarial content in agent memory biases later sessions*: Poisoned context persists across sessions and influences future agent decisions.

| CVSS v4.0 | Agentic metrics | Effect Class | AIVSS |
|---|---|---|---|
| 7.8 High (CVSS-BT)<br><small>`CVSS:4.0/AV:N/AC:H/AT:N/PR:N/UI:N/VC:H/VI:L/VA:L/SC:H/SI:N/SA:N/E:P`</small> | `AIVSS:1.0/LC:D/CP:C/AP:N/RH:N/ES:W` | A2 Substantial | **9.5 Critical** |

[:material-calculator-variant-outline: Score a finding like it](https://akashtalole.github.io/AI-OWASP/aivss.html?ex=ASI06) · [How AIVSS works](../aivss.md)

## :material-scale-balance: Compliance frameworks

| Framework | Controls |
|---|---|
| [NIST AI RMF 1.0](https://doi.org/10.6028/NIST.AI.100-1) | `GV-1.6` `MP-2.3` `MS-2.5` `MG-2.4` |
| [ISO/IEC 42001:2023](https://www.iso.org/standard/81230.html) | `A.7.2` `A.7.3` `A.6.2.3` `A.6.2.8` |
| [EU AI Act](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689) | `Art. 10` `Art. 15` `Art. 17` |
| [MITRE ATLAS](https://atlas.mitre.org) | [`AML.T0070`](https://atlas.mitre.org/techniques/AML.T0070) [`AML.T0066`](https://atlas.mitre.org/techniques/AML.T0066) [`AML.T0020`](https://atlas.mitre.org/techniques/AML.T0020) |

97 mappings to 25 frameworks in the [OWASP GenAI Security crosswalk](https://genai-security-project.github.io/crosswalk/) v4.0.0, most of them unreviewed proposals. [Every framework, with CSV export](https://akashtalole.github.io/AI-OWASP/grc.html?tab=frameworks&risk=ASI06) · [how the frameworks compare](../../governance/frameworks.md).

## :material-file-document-check-outline: OWASP Cheat Sheets

- [AI Agent Security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [Retrieval-Augmented Generation (RAG) Security](https://cheatsheetseries.owasp.org/cheatsheets/RAG_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>

## :material-link-variant: Related risks across OWASP lists

[LLM01:2025 · Prompt Injection](../../llm/2025/llm01.md){ .chip .chip--llm } [LLM04:2025 · Data and Model Poisoning](../../llm/2025/llm04.md){ .chip .chip--llm } [LLM08:2025 · Vector and Embedding Weaknesses](../../llm/2025/llm08.md){ .chip .chip--llm } [ASI01 · Agent Goal Hijack](asi01.md){ .chip .chip--agentic } [ASI08 · Cascading Failures](asi08.md){ .chip .chip--agentic }

<div class="page-nav" markdown>
[:material-arrow-left: ASI05 Unexpected Code Execution (RCE)](asi05.md){ .md-button } [:material-view-grid-outline: All Agentic Top 10 (2026)](index.md){ .md-button } [ASI07 Insecure Inter-Agent Communication :material-arrow-right:](asi07.md){ .md-button }
</div>

!!! quote "Source"
    Extracted from **[OWASP Top 10 for Agentic Applications 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)**, pages 25–27 ([PDF](https://genai.owasp.org/download/52117/#page=25)) — OWASP GenAI Security Project, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Text was extracted automatically; consult the original for figures and tables.
