---
title: OWASP Top 10 for LLM Applications 2026
description: The flagship ranked list of the most critical security risks in applications built on large language models.
---

# OWASP Top 10 for LLM Applications 2026

<div class="meta-row" style="--accent:#6f42c1"><span class="pill">LLM Top 10</span><span class="pill pill--ghost">v2026</span><span class="pill pill--ghost">Published 2026-08-03</span><span class="pill pill--ghost">122 pages</span><span class="pill pill--ghost">30,011 words</span></div>

[:material-file-pdf-box: Download PDF](https://genai.owasp.org/download/56857/){ .md-button .md-button--primary } [:material-open-in-new: Report page](https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/){ .md-button }

??? info "Letter from the Project Leads"
    Stop trying to build a model that cannot be fooled. Build the system around it, so that when the model is fooled, and it will be, nothing important breaks. That posture runs through all ten entries here. This year, for the first time, we can show you the evidence instead of asking you to take it on faith. Every version of this list before now was built on judgment. Hundreds of practitioners weighed in on what matters most. That vote is still the spine of the list, and it belongs there. This year, we did something the project has never done. We tested the vote against a record of what has actually gone wrong. We pulled together a corpus of 7,714 real incidents from public vulnerability databases and an AI-harm database, and we built classifiers that read them and placed the 6,639 that carried enough detail to sort. Then we asked one blunt question.

??? info "What's New in the 2026 Top 10"
    Figure 1: Rank migration from the 2025 to the final 2026 OWASP GenAI/LLM Top 10, color-coded by movement (steady, escalated, deprioritized, or renamed/re-scoped). The order moved more than in past years, and the moves track that gap between belief and evidence. Excessive Agency climbed to third, the most consequential move on the list, because the vote and the record agree that agentic deployments are where the damage is landing.

??? info "Moving Forward"
    You can trust this list and act on it today. It brings together the judgment of the practitioners who attack and defend these systems along with the record of what has actually gone wrong in the field, each checked against the other. That grounding is what earlier versions could only promise. Work all ten, start at the top, and build each of them for the day the model is turned against you. Do that, and you are covering both what the field fears most and what it has already been burned by.

## :material-view-grid-outline: The list at a glance

<div class="grid cards risk-grid" markdown>

-   <span class="rank" style="--accent:#6f42c1">01</span> __[Prompt Injection](llm01.md)__

    <small class="risk-id">LLM01:2026</small>

    ---

    A prompt-injection vulnerability occurs when input to a large language model (LLM), whether direct user input, retrieved content, tool output, image, audio, or video content, intermediate reasoning, or persistent memory, alters the model's behavior in ways the application developer did not intend.

-   <span class="rank" style="--accent:#6f42c1">02</span> __[Sensitive Information Disclosure](llm02.md)__

    <small class="risk-id">LLM02:2026</small>

    ---

    Sensitive information disclosure occurs when an LLM-integrated system exposes confidential, regulated, privileged, or proprietary data through a channel the data subject, controller, or system owner did not authorize.

-   <span class="rank" style="--accent:#6f42c1">03</span> __[Excessive Agency](llm03.md)__

    <small class="risk-id">LLM03:2026</small>

    ---

    An LLM-based system is often granted a degree of agency by its developer: the ability to call functions or interface with other systems via tools (also called extensions, plugins, or skills by different vendors) to undertake actions in response to a prompt.

-   <span class="rank" style="--accent:#6f42c1">04</span> __[Supply Chain](llm04.md)__

    <small class="risk-id">LLM04:2026</small>

    ---

    LLM supply chains are susceptible to vulnerabilities that affect the integrity of training data, models, adapters, conversion pipelines, and deployment platforms, resulting in biased outputs, security breaches, or system failures.

-   <span class="rank" style="--accent:#6f42c1">05</span> __[Data and Model Poisoning](llm05.md)__

    <small class="risk-id">LLM05:2026</small>

    ---

    Data and Model Poisoning describes a class of attacks and failures where an adversary (or unsafe process) manipulates data or model artifacts to embed harmful behavior, bias, or exploitable weaknesses into an AI system. In modern GenAI environments, poisoning is not limited to "training data" in the traditional sense.

-   <span class="rank" style="--accent:#6f42c1">06</span> __[Unbounded Consumption](llm06.md)__

    <small class="risk-id">LLM06:2026</small>

    ---

    Unbounded Consumption occurs when an LLM application allows excessive and uncontrolled inferences, enabling attackers to disrupt service availability, inflict unsustainable financial costs, or steal intellectual property through model cloning, all by exploiting a common class of vulnerability: the absence of adequate…

-   <span class="rank" style="--accent:#6f42c1">07</span> __[Misinformation](llm07.md)__

    <small class="risk-id">LLM07:2026</small>

    ---

    Misinformation occurs when an LLM or LLM-enabled application produces incorrect, incomplete, unsupported, or misleading information that appears credible enough to influence a human decision, an automated workflow, or an agent action. The core risk is that the incorrect output is trusted and acted upon.

-   <span class="rank" style="--accent:#6f42c1">08</span> __[Hidden Context Exposure](llm08.md)__

    <small class="risk-id">LLM08:2026</small>

    ---

    Hidden Context Exposure is the unauthorized extraction, inference, or reconstruction of hidden, non-user-facing system instructions or operational context placed in a model's context.

-   <span class="rank" style="--accent:#6f42c1">09</span> __[Vector and Embedding Weaknesses](llm09.md)__

    <small class="risk-id">LLM09:2026</small>

    ---

    Vector and embedding weaknesses present security risks in any LLM application that converts text, images, code, or audio into numerical representations and uses similarity search to decide what the model sees.

-   <span class="rank" style="--accent:#6f42c1">10</span> __[Improper Output Handling](llm10.md)__

    <small class="risk-id">LLM10:2026</small>

    ---

    Improper Output Handling refers specifically to insufficient validation, sanitization, and handling of the outputs generated by large language models before they are passed downstream to other components and systems.

</div>

## :material-chart-bar: Depth of guidance per risk

Number of items the report gives for each risk (bars are relative to the largest value in the column).

| # | Risk | Examples | Mitigations | Scenarios |
|---|---|---|---|---|
| 1 | [LLM01:2026 Prompt Injection](llm01.md) | <span class="bar-num">8</span><span class="bar"><span style="width:89%;background:#6f42c1"></span></span> | <span class="bar-num">11</span><span class="bar"><span style="width:58%;background:#6f42c1"></span></span> | <span class="bar-num">9</span><span class="bar"><span style="width:90%;background:#6f42c1"></span></span> |
| 2 | [LLM02:2026 Sensitive Information Disclosure](llm02.md) | <span class="bar-num">7</span><span class="bar"><span style="width:78%;background:#6f42c1"></span></span> | <span class="bar-num">19</span><span class="bar"><span style="width:100%;background:#6f42c1"></span></span> | <span class="bar-num">10</span><span class="bar"><span style="width:100%;background:#6f42c1"></span></span> |
| 3 | [LLM03:2026 Excessive Agency](llm03.md) | <span class="bar-num">6</span><span class="bar"><span style="width:67%;background:#6f42c1"></span></span> | <span class="bar-num">9</span><span class="bar"><span style="width:47%;background:#6f42c1"></span></span> | <span class="bar-num">1</span><span class="bar"><span style="width:10%;background:#6f42c1"></span></span> |
| 4 | [LLM04:2026 Supply Chain](llm04.md) | <span class="bar-num">7</span><span class="bar"><span style="width:78%;background:#6f42c1"></span></span> | <span class="bar-num">7</span><span class="bar"><span style="width:37%;background:#6f42c1"></span></span> | <span class="bar-num">8</span><span class="bar"><span style="width:80%;background:#6f42c1"></span></span> |
| 5 | [LLM05:2026 Data and Model Poisoning](llm05.md) | <span class="bar-num">9</span><span class="bar"><span style="width:100%;background:#6f42c1"></span></span> | <span class="bar-num">12</span><span class="bar"><span style="width:63%;background:#6f42c1"></span></span> | <span class="bar-num">9</span><span class="bar"><span style="width:90%;background:#6f42c1"></span></span> |
| 6 | [LLM06:2026 Unbounded Consumption](llm06.md) | <span class="bar-num">9</span><span class="bar"><span style="width:100%;background:#6f42c1"></span></span> | <span class="bar-num">10</span><span class="bar"><span style="width:53%;background:#6f42c1"></span></span> | <span class="bar-num">8</span><span class="bar"><span style="width:80%;background:#6f42c1"></span></span> |
| 7 | [LLM07:2026 Misinformation](llm07.md) | <span class="bar-num">7</span><span class="bar"><span style="width:78%;background:#6f42c1"></span></span> | <span class="bar-num">10</span><span class="bar"><span style="width:53%;background:#6f42c1"></span></span> | <span class="bar-num">7</span><span class="bar"><span style="width:70%;background:#6f42c1"></span></span> |
| 8 | [LLM08:2026 Hidden Context Exposure](llm08.md) | <span class="bar-num">5</span><span class="bar"><span style="width:56%;background:#6f42c1"></span></span> | <span class="bar-num">3</span><span class="bar"><span style="width:16%;background:#6f42c1"></span></span> | <span class="bar-num">3</span><span class="bar"><span style="width:30%;background:#6f42c1"></span></span> |
| 9 | [LLM09:2026 Vector and Embedding Weaknesses](llm09.md) | <span class="bar-num">7</span><span class="bar"><span style="width:78%;background:#6f42c1"></span></span> | <span class="bar-num">6</span><span class="bar"><span style="width:32%;background:#6f42c1"></span></span> | <span class="bar-num">3</span><span class="bar"><span style="width:30%;background:#6f42c1"></span></span> |
| 10 | [LLM10:2026 Improper Output Handling](llm10.md) | <span class="bar-num">7</span><span class="bar"><span style="width:78%;background:#6f42c1"></span></span> | <span class="bar-num">9</span><span class="bar"><span style="width:47%;background:#6f42c1"></span></span> | <span class="bar-num">6</span><span class="bar"><span style="width:60%;background:#6f42c1"></span></span> |

!!! quote "Source"
    Extracted from **[OWASP Top 10 for LLM Applications 2026](https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/)** ([PDF](https://genai.owasp.org/download/56857/)) — OWASP GenAI Security Project, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Text was extracted automatically; consult the original for figures and tables.
