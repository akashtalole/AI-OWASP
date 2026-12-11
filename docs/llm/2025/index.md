---
title: OWASP Top 10 for LLM Applications 2025
description: The flagship ranked list of the most critical security risks in applications built on large language models.
---

# OWASP Top 10 for LLM Applications 2025

<div class="meta-row" style="--accent:#6f42c1"><span class="pill">LLM Top 10</span><span class="pill pill--ghost">v2025</span><span class="pill pill--ghost">Published 2024-11-17</span><span class="pill pill--ghost">45 pages</span><span class="pill pill--ghost">15,058 words</span></div>

[:material-file-pdf-box: Download PDF](https://genai.owasp.org/download/43299/){ .md-button .md-button--primary } [:material-open-in-new: Report page](https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/){ .md-button }

??? info "Letter from the Project Leads"
    The OWASP Top 10 for Large Language Model Applications started in 2023 as a community-driven effort to highlight and address security issues specific to AI applications. Since then, the technology has continued to spread across industries and applications, and so have the associated risks. As LLMs are embedded more deeply in everything from customer interactions to internal operations, developers and security professionals are discovering new vulnerabilities—and ways to counter them. The 2023 list was a big success in raising awareness and building a foundation for secure LLM usage, but we've learned even more since then. In this new 2025 version, we've worked with a larger, more diverse group of contributors worldwide who have all helped shape this list.

??? info "What's New in the 2025 Top 10"
    The 2025 list reflects a better understanding of existing risks and introduces critical updates on how LLMs are used in real-world applications today. For instance, Unbounded Consumption expands on what was previously Denial of Service to include risks around resource management and unexpected costs—a pressing issue in large-scale LLM deployments. The Vector and Embeddings entry responds to the community's requests for guidance on securing Retrieval-Augmented Generation (RAG) and other embedding-based methods, now core practices for grounding model outputs. We've also added System Prompt Leakage to address an area with real-world exploits that were highly requested by the community. Many applications assumed prompts were securely isolated, but recent incidents have shown that developers cannot safely assume that information in these prompts remains secret.

??? info "Moving Forward"
    Like the technology itself, this list is a product of the open-source community's insights and experiences. It has been shaped by contributions from developers, data scientists, and security experts across sectors, all committed to building safer AI applications. We're proud to share this 2025 version with you, and we hope it provides you with the tools and knowledge to secure LLMs effectively. Thank you to everyone who helped bring this together and those who continue to use and improve it. We're grateful to be part of this work with you.

## :material-view-grid-outline: The list at a glance

<div class="grid cards risk-grid" markdown>

-   <span class="rank" style="--accent:#6f42c1">01</span> __[Prompt Injection](llm01.md)__

    <small class="risk-id">LLM01:2025</small>

    ---

    A Prompt Injection Vulnerability occurs when user prompts alter the LLM's behavior or output in unintended ways. These inputs can affect the model even if they are imperceptible to humans, therefore prompt injections do not need to be human-visible/readable, as long as the content is parsed by the model.

-   <span class="rank" style="--accent:#6f42c1">02</span> __[Sensitive Information Disclosure](llm02.md)__

    <small class="risk-id">LLM02:2025</small>

    ---

    Sensitive information can affect both the LLM and its application context. This includes personal identifiable information (PII), financial details, health records, confidential business data, security credentials, and legal documents.

-   <span class="rank" style="--accent:#6f42c1">03</span> __[Supply Chain](llm03.md)__

    <small class="risk-id">LLM03:2025</small>

    ---

    LLM supply chains are susceptible to various vulnerabilities, which can affect the integrity of training data, models, and deployment platforms. These risks can result in biased outputs, security breaches, or system failures.

-   <span class="rank" style="--accent:#6f42c1">04</span> __[Data and Model Poisoning](llm04.md)__

    <small class="risk-id">LLM04:2025</small>

    ---

    Data poisoning occurs when pre-training, fine-tuning, or embedding data is manipulated to introduce vulnerabilities, backdoors, or biases. This manipulation can compromise model security, performance, or ethical behavior, leading to harmful outputs or impaired capabilities.

-   <span class="rank" style="--accent:#6f42c1">05</span> __[Improper Output Handling](llm05.md)__

    <small class="risk-id">LLM05:2025</small>

    ---

    Improper Output Handling refers specifically to insufficient validation, sanitization, and handling of the outputs generated by large language models before they are passed downstream to other components and systems.

-   <span class="rank" style="--accent:#6f42c1">06</span> __[Excessive Agency](llm06.md)__

    <small class="risk-id">LLM06:2025</small>

    ---

    An LLM-based system is often granted a degree of agency by its developer - the ability to call functions or interface with other systems via extensions (sometimes referred to as tools, skills or plugins by different vendors) to undertake actions in response to a prompt.

-   <span class="rank" style="--accent:#6f42c1">07</span> __[System Prompt Leakage](llm07.md)__

    <small class="risk-id">LLM07:2025</small>

    ---

    The system prompt leakage vulnerability in LLMs refers to the risk that the system prompts or instructions used to steer the behavior of the model can also contain sensitive information that was not intended to be discovered.

-   <span class="rank" style="--accent:#6f42c1">08</span> __[Vector and Embedding Weaknesses](llm08.md)__

    <small class="risk-id">LLM08:2025</small>

    ---

    Vectors and embeddings vulnerabilities present significant security risks in systems utilizing Retrieval Augmented Generation (RAG) with Large Language Models (LLMs).

-   <span class="rank" style="--accent:#6f42c1">09</span> __[Misinformation](llm09.md)__

    <small class="risk-id">LLM09:2025</small>

    ---

    Misinformation from LLMs poses a core vulnerability for applications relying on these models. Misinformation occurs when LLMs produce false or misleading information that appears credible. This vulnerability can lead to security breaches, reputational damage, and legal liability.

-   <span class="rank" style="--accent:#6f42c1">10</span> __[Unbounded Consumption](llm10.md)__

    <small class="risk-id">LLM10:2025</small>

    ---

    Unbounded Consumption refers to the process where a Large Language Model (LLM) generates outputs based on input queries or prompts. Inference is a critical function of LLMs, involving the application of learned patterns and knowledge to produce relevant responses or predictions.

</div>

## :material-chart-bar: Depth of guidance per risk

Number of items the report gives for each risk (bars are relative to the largest value in the column).

| # | Risk | Examples | Mitigations | Scenarios |
|---|---|---|---|---|
| 1 | [LLM01:2025 Prompt Injection](llm01.md) | <span class="bar-num">0</span><span class="bar"><span style="width:0%;background:#6f42c1"></span></span> | <span class="bar-num">7</span><span class="bar"><span style="width:27%;background:#6f42c1"></span></span> | <span class="bar-num">9</span><span class="bar"><span style="width:100%;background:#6f42c1"></span></span> |
| 2 | [LLM02:2025 Sensitive Information Disclosure](llm02.md) | <span class="bar-num">3</span><span class="bar"><span style="width:33%;background:#6f42c1"></span></span> | <span class="bar-num">18</span><span class="bar"><span style="width:69%;background:#6f42c1"></span></span> | <span class="bar-num">3</span><span class="bar"><span style="width:33%;background:#6f42c1"></span></span> |
| 3 | [LLM03:2025 Supply Chain](llm03.md) | <span class="bar-num">9</span><span class="bar"><span style="width:100%;background:#6f42c1"></span></span> | <span class="bar-num">26</span><span class="bar"><span style="width:100%;background:#6f42c1"></span></span> | <span class="bar-num">0</span><span class="bar"><span style="width:0%;background:#6f42c1"></span></span> |
| 4 | [LLM04:2025 Data and Model Poisoning](llm04.md) | <span class="bar-num">7</span><span class="bar"><span style="width:78%;background:#6f42c1"></span></span> | <span class="bar-num">10</span><span class="bar"><span style="width:38%;background:#6f42c1"></span></span> | <span class="bar-num">5</span><span class="bar"><span style="width:56%;background:#6f42c1"></span></span> |
| 5 | [LLM05:2025 Improper Output Handling](llm05.md) | <span class="bar-num">5</span><span class="bar"><span style="width:56%;background:#6f42c1"></span></span> | <span class="bar-num">7</span><span class="bar"><span style="width:27%;background:#6f42c1"></span></span> | <span class="bar-num">6</span><span class="bar"><span style="width:67%;background:#6f42c1"></span></span> |
| 6 | [LLM06:2025 Excessive Agency](llm06.md) | <span class="bar-num">6</span><span class="bar"><span style="width:67%;background:#6f42c1"></span></span> | <span class="bar-num">8</span><span class="bar"><span style="width:31%;background:#6f42c1"></span></span> | <span class="bar-num">4</span><span class="bar"><span style="width:44%;background:#6f42c1"></span></span> |
| 7 | [LLM07:2025 System Prompt Leakage](llm07.md) | <span class="bar-num">4</span><span class="bar"><span style="width:44%;background:#6f42c1"></span></span> | <span class="bar-num">4</span><span class="bar"><span style="width:15%;background:#6f42c1"></span></span> | <span class="bar-num">2</span><span class="bar"><span style="width:22%;background:#6f42c1"></span></span> |
| 8 | [LLM08:2025 Vector and Embedding Weaknesses](llm08.md) | <span class="bar-num">5</span><span class="bar"><span style="width:56%;background:#6f42c1"></span></span> | <span class="bar-num">4</span><span class="bar"><span style="width:15%;background:#6f42c1"></span></span> | <span class="bar-num">6</span><span class="bar"><span style="width:67%;background:#6f42c1"></span></span> |
| 9 | [LLM09:2025 Misinformation](llm09.md) | <span class="bar-num">4</span><span class="bar"><span style="width:44%;background:#6f42c1"></span></span> | <span class="bar-num">8</span><span class="bar"><span style="width:31%;background:#6f42c1"></span></span> | <span class="bar-num">2</span><span class="bar"><span style="width:22%;background:#6f42c1"></span></span> |
| 10 | [LLM10:2025 Unbounded Consumption](llm10.md) | <span class="bar-num">7</span><span class="bar"><span style="width:78%;background:#6f42c1"></span></span> | <span class="bar-num">15</span><span class="bar"><span style="width:58%;background:#6f42c1"></span></span> | <span class="bar-num">6</span><span class="bar"><span style="width:67%;background:#6f42c1"></span></span> |

!!! quote "Source"
    Extracted from **[OWASP Top 10 for LLM Applications 2025](https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/)** ([PDF](https://genai.owasp.org/download/43299/)) — OWASP GenAI Security Project, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Text was extracted automatically; consult the original for figures and tables.
