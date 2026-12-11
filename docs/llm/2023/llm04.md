---
title: LLM04:2023 Model Denial of Service
description: An attacker interacts with an LLM in a method that consumes an exceptionally high amount of resources, which results in a decline in the quality of service for them and other users, as well as potentially incurring high resource costs.
---

# LLM04:2023 Model Denial of Service

<div class="risk-hero" style="--accent:#6f42c1">
<div class="risk-hero__rank">#4</div>
<div class="risk-hero__body">
<div class="risk-hero__list">LLM Top 10 (2023/24)</div>
<p>An attacker interacts with an LLM in a method that consumes an exceptionally high amount of resources, which results in a decline in the quality of service for them and other users, as well as potentially incurring high resource costs.</p>
<div class="risk-hero__stats"><span class="stat"><b>6</b> examples</span><span class="stat"><b>7</b> mitigations</span><span class="stat"><b>5</b> scenarios</span></div>
</div>
</div>

## :material-text-box-outline: Description

An attacker interacts with an LLM in a method that consumes an exceptionally high amount of resources, which results in a decline in the quality of service for them and other users, as well as potentially incurring high resource costs. Furthermore, an emerging major security concern is the possibility of an attacker interfering with or manipulating the context window of an LLM. This issue is becoming more critical due to the increasing use of LLMs in various applications, their intensive resource utilization, the unpredictability of user input, and a general unawareness among developers regarding this vulnerability. In LLMs, the context window represents the maximum length of text the model can manage, covering both input and output. It's a crucial characteristic of LLMs as it dictates the complexity of language patterns the model can understand and the size of the text it can process at any given time. The size of the context window is defined by the model's architecture and can differ between models.

## :material-view-dashboard-outline: Breakdown

=== ":material-alert-outline: Examples (6)"

    1. Posing queries that lead to recurring resource usage through high-volume generation of tasks in a queue, e.g. with LangChain or AutoGPT
    2. Sending unusually resource-consuming queries that use unusual orthography or sequences
    3. **Continuous input overflow** — An attacker sends a stream of input to the LLM that exceeds its context window, causing the model to consume excessive computational resources
    4. **Repetitive long inputs** — The attacker repeatedly sends long inputs to the LLM, each exceeding the context window
    5. **Recursive context expansion** — The attacker constructs input that triggers recursive context expansion, forcing the LLM to repeatedly expand and process the context window
    6. **Variable-length input flood** — The attacker floods the LLM with a large volume of variable-length inputs, where each input is carefully crafted to just reach the limit of the context window. This technique aims to exploit any inefficiencies in processing variable-length inputs, straining the LLM and potentially causing it to become unresponsive.

=== ":material-shield-check-outline: Mitigations (7)"

    1. Implement input validation and sanitization to ensure user input adheres to defined limits and filters out any malicious content
    2. Cap resource use per request or step, so that requests involving complex parts execute more slowly
    3. Enforce API rate limits to restrict the number of requests an individual user or IP address can make within a specific timeframe
    4. Limit the number of queued actions and the number of total actions in a system reacting to LLM responses
    5. Continuously monitor the resource utilization of the LLM to identify abnormal spikes or patterns that may indicate a DoS attack
    6. Set strict input limits based on the LLM's context window to prevent overload and resource exhaustion
    7. Promote awareness among developers about potential DoS vulnerabilities in LLMs and provide guidelines for secure LLM implementation.

=== ":material-sword-cross: Scenarios (5)"

    ??? example "Scenario #1"
        An attacker repeatedly sends multiple difficult and costly requests to a hosted model leading to worse service for other users and increased resource bills for the host A piece of text on a webpage is encountered while an LLM-driven tool is collecting information to respond to a benign query. This leads to the tool making many more web page requests, resulting in large amounts of resource consumption

    ??? example "Scenario #2"
        An attacker continuously bombards the LLM with input that exceeds its context window. The attacker may use automated scripts or tools to send a high volume of input, overwhelming the LLM's processing capabilities. As a result, the LLM consumes excessive computational resources, leading to a significant slowdown or complete unresponsiveness of the system

    ??? example "Scenario #3"
        An attacker sends a series of sequential inputs to the LLM, with each input designed to be just below the context window's limit. By repeatedly submitting these inputs, the attacker aims to exhaust the available context window capacity. As the LLM struggles to process each input within its context window, system resources become strained, potentially resulting in degraded performance or a complete denial of service An attacker leverages the LLM's recursive mechanisms to trigger context expansion repeatedly. By crafting input that exploits the recursive behavior of the LLM, the attacker forces the model to repeatedly expand and process the context window, consuming significant computational resources. This attack strains the system and may lead to a DoS condition, making the LLM unresponsive or causing it to crash.

    ??? example "Scenario #4"
        An attacker floods the LLM with a large volume of variable-length inputs, carefully crafted to approach or reach the context window's limit. By overwhelming the LLM with inputs of varying lengths, the attacker aims to exploit any inefficiencies in processing variable-length inputs. This flood of inputs puts an excessive load on the LLM's resources, potentially causing performance degradation and hindering the system's ability to respond to legitimate requests

    ??? example "Scenario #5"
        While DoS attacks commonly aim to overwhelm system resources, they can also exploit other aspects of system behavior, such as API limitations. For example, in a recent Sourcegraph security incident, the malicious actor employed a leaked admin access token to alter API rate limits, thereby potentially causing service disruptions by enabling abnormal levels of request volumes.

=== ":material-book-open-variant: References (4)"

    - **LangChain max\_iterations** — hwchase17 on Twitte
    - **Sponge Examples** — Energy-Latency Attacks on Neural Networks: Arxiv White Pape OWASP DOS Attack: OWAS
    - **Learning From Machines** — Know Thy Context: Luke Bechte
    - **Sourcegraph Security Incident on API Limits Manipulation and DoS Attack** — Sourcegraph

## :material-file-document-check-outline: OWASP Cheat Sheets

- [LLM Prompt Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [Secure AI/ML Model Ops](https://cheatsheetseries.owasp.org/cheatsheets/Secure_AI_Model_Ops_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [AI-Powered Advertising Systems Security](https://cheatsheetseries.owasp.org/cheatsheets/AI-Powered_Advertising_Systems_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>

<div class="page-nav" markdown>
[:material-arrow-left: LLM03:2023 Training Data Poisoning](llm03.md){ .md-button } [:material-view-grid-outline: All LLM Top 10 (2023/24)](index.md){ .md-button } [LLM05:2023 Supply Chain Vulnerabilities :material-arrow-right:](llm05.md){ .md-button }
</div>

!!! quote "Source"
    Extracted from **[OWASP Top 10 for LLM Applications v1.1 (2023/24)](https://genai.owasp.org/llm-top-10-2023-24/)**, pages 14–16 ([PDF](https://owasp.org/www-project-top-10-for-large-language-model-applications/assets/PDF/OWASP-Top-10-for-LLMs-2023-v1_1.pdf#page=14)) — OWASP GenAI Security Project, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Text was extracted automatically; consult the original for figures and tables.
