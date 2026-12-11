---
title: OWASP Top 10 for Agentic Applications 2026
description: Risks, threat models and secure-build guidance for autonomous, tool-using AI agents and multi-agent systems.
---

# OWASP Top 10 for Agentic Applications 2026

<div class="meta-row" style="--accent:#d6336c"><span class="pill">Agentic AI</span><span class="pill pill--ghost">v2026</span><span class="pill pill--ghost">Published 2025-12-09</span><span class="pill pill--ghost">57 pages</span><span class="pill pill--ghost">13,570 words</span></div>

[:material-file-pdf-box: Download PDF](https://genai.owasp.org/download/52117/){ .md-button .md-button--primary } [:material-open-in-new: Report page](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/){ .md-button }

??? info "Letter from The Agentic Top 10 Leaders"
    Agentic AI systems are moving quickly from pilots to production across finance, healthcare, defense, critical infrastructure, and the public sector. Unlike task-specific automations, agents plan, decide, and act across multiple steps and systems, often on behalf of users and teams. The Agentic Security Initiative has already begun defining safeguards for Agentic applications but publishing a set of guidelines spanning across the lifecycle. Our core taxonomy (Agentic AI - Threats and Mitigations) provides a baseline definition of agents, their relationship to LLM applications, the role of autonomy, and a detailed treatment of threats and mitigations.

## :material-view-grid-outline: The list at a glance

<div class="grid cards risk-grid" markdown>

-   <span class="rank" style="--accent:#d6336c">01</span> __[Agent Goal Hijack](asi01.md)__

    <small class="risk-id">ASI01</small>

    ---

    AI Agents exhibit autonomous ability to execute a series of tasks to achieve a goal. Due to inherent weaknesses in how natural-language instructions and related content are processed, agents and the underlying model cannot reliably distinguish instructions from related content.

-   <span class="rank" style="--accent:#d6336c">02</span> __[Tool Misuse and Exploitation](asi02.md)__

    <small class="risk-id">ASI02</small>

    ---

    Agents can misuse legitimate tools due to prompt injection, misalignment, or unsafe delegation or ambiguous instruction - leading to data exfiltration, tool output manipulation or workflow hijacking.

-   <span class="rank" style="--accent:#d6336c">03</span> __[Identity and Privilege Abuse](asi03.md)__

    <small class="risk-id">ASI03</small>

    ---

    Identity & Privilege Abuse exploits dynamic trust and delegation in agents to escalate access and bypass controls by manipulating delegation chains, role inheritance, control flows, and agent context; context includes cached credentials or conversation history across interconnected systems.

-   <span class="rank" style="--accent:#d6336c">04</span> __[Agentic Supply Chain Vulnerabilities](asi04.md)__

    <small class="risk-id">ASI04</small>

    ---

    Agentic Supply Chain Vulnerabilities arise when agents, tools, and related artefacts they work with are provided by third parties and may be malicious, compromised, or tampered with in transit.

-   <span class="rank" style="--accent:#d6336c">05</span> __[Unexpected Code Execution (RCE)](asi05.md)__

    <small class="risk-id">ASI05</small>

    ---

    Agentic systems - including popular vibe coding tools - often generate and execute code. Attackers exploit code-generation features or embedded tool access to escalate actions into remote code execution (RCE), local misuse, or exploitation of internal systems.

-   <span class="rank" style="--accent:#d6336c">06</span> __[Memory & Context Poisoning](asi06.md)__

    <small class="risk-id">ASI06</small>

    ---

    Agentic systems rely on stored and retrievable information which can be a snapshot of its conversation history, a memory tool or expanded context, which supports continuity across tasks and reasoning cycles.

-   <span class="rank" style="--accent:#d6336c">07</span> __[Insecure Inter-Agent Communication](asi07.md)__

    <small class="risk-id">ASI07</small>

    ---

    Multi agent systems depend on continuous communication between autonomous agents that coordinate via APIs, message buses, and shared memory, significantly expanding the attack surface. Decentralized architecture, varying autonomy, and uneven trust make perimeter-based security models ineffective.

-   <span class="rank" style="--accent:#d6336c">08</span> __[Cascading Failures](asi08.md)__

    <small class="risk-id">ASI08</small>

    ---

    Agentic cascading failures occur when a single fault (hallucination, malicious input, corrupted tool, or poisoned memory) propagates across autonomous agents, compounding into system-wide harm.

-   <span class="rank" style="--accent:#d6336c">09</span> __[Human-Agent Trust Exploitation](asi09.md)__

    <small class="risk-id">ASI09</small>

    ---

    Intelligent agents can establish strong trust with human users through their natural language fluency, emotional intelligence, and perceived expertise, known as anthropomorphism.

-   <span class="rank" style="--accent:#d6336c">10</span> __[Rogue Agents](asi10.md)__

    <small class="risk-id">ASI10</small>

    ---

    Rogue Agents are malicious or compromised AI Agents that deviate from their intended function or authorized scope, acting harmfully, deceptively, or parasitically within multi-agent or human-agent ecosystems.

</div>

## :material-chart-bar: Depth of guidance per risk

Number of items the report gives for each risk (bars are relative to the largest value in the column).

| # | Risk | Examples | Mitigations | Scenarios |
|---|---|---|---|---|
| 1 | [ASI01 Agent Goal Hijack](asi01.md) | <span class="bar-num">4</span><span class="bar"><span style="width:57%;background:#d6336c"></span></span> | <span class="bar-num">9</span><span class="bar"><span style="width:90%;background:#d6336c"></span></span> | <span class="bar-num">4</span><span class="bar"><span style="width:50%;background:#d6336c"></span></span> |
| 2 | [ASI02 Tool Misuse and Exploitation](asi02.md) | <span class="bar-num">6</span><span class="bar"><span style="width:86%;background:#d6336c"></span></span> | <span class="bar-num">8</span><span class="bar"><span style="width:80%;background:#d6336c"></span></span> | <span class="bar-num">7</span><span class="bar"><span style="width:88%;background:#d6336c"></span></span> |
| 3 | [ASI03 Identity and Privilege Abuse](asi03.md) | <span class="bar-num">5</span><span class="bar"><span style="width:71%;background:#d6336c"></span></span> | <span class="bar-num">9</span><span class="bar"><span style="width:90%;background:#d6336c"></span></span> | <span class="bar-num">7</span><span class="bar"><span style="width:88%;background:#d6336c"></span></span> |
| 4 | [ASI04 Agentic Supply Chain Vulnerabilities](asi04.md) | <span class="bar-num">6</span><span class="bar"><span style="width:86%;background:#d6336c"></span></span> | <span class="bar-num">9</span><span class="bar"><span style="width:90%;background:#d6336c"></span></span> | <span class="bar-num">6</span><span class="bar"><span style="width:75%;background:#d6336c"></span></span> |
| 5 | [ASI05 Unexpected Code Execution (RCE)](asi05.md) | <span class="bar-num">6</span><span class="bar"><span style="width:86%;background:#d6336c"></span></span> | <span class="bar-num">7</span><span class="bar"><span style="width:70%;background:#d6336c"></span></span> | <span class="bar-num">8</span><span class="bar"><span style="width:100%;background:#d6336c"></span></span> |
| 6 | [ASI06 Memory & Context Poisoning](asi06.md) | <span class="bar-num">6</span><span class="bar"><span style="width:86%;background:#d6336c"></span></span> | <span class="bar-num">9</span><span class="bar"><span style="width:90%;background:#d6336c"></span></span> | <span class="bar-num">6</span><span class="bar"><span style="width:75%;background:#d6336c"></span></span> |
| 7 | [ASI07 Insecure Inter-Agent Communication](asi07.md) | <span class="bar-num">6</span><span class="bar"><span style="width:86%;background:#d6336c"></span></span> | <span class="bar-num">9</span><span class="bar"><span style="width:90%;background:#d6336c"></span></span> | <span class="bar-num">7</span><span class="bar"><span style="width:88%;background:#d6336c"></span></span> |
| 8 | [ASI08 Cascading Failures](asi08.md) | <span class="bar-num">7</span><span class="bar"><span style="width:100%;background:#d6336c"></span></span> | <span class="bar-num">10</span><span class="bar"><span style="width:100%;background:#d6336c"></span></span> | <span class="bar-num">8</span><span class="bar"><span style="width:100%;background:#d6336c"></span></span> |
| 9 | [ASI09 Human-Agent Trust Exploitation](asi09.md) | <span class="bar-num">4</span><span class="bar"><span style="width:57%;background:#d6336c"></span></span> | <span class="bar-num">9</span><span class="bar"><span style="width:90%;background:#d6336c"></span></span> | <span class="bar-num">8</span><span class="bar"><span style="width:100%;background:#d6336c"></span></span> |
| 10 | [ASI10 Rogue Agents](asi10.md) | <span class="bar-num">4</span><span class="bar"><span style="width:57%;background:#d6336c"></span></span> | <span class="bar-num">7</span><span class="bar"><span style="width:70%;background:#d6336c"></span></span> | <span class="bar-num">4</span><span class="bar"><span style="width:50%;background:#d6336c"></span></span> |

!!! quote "Source"
    Extracted from **[OWASP Top 10 for Agentic Applications 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)** ([PDF](https://genai.owasp.org/download/52117/)) — OWASP GenAI Security Project, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Text was extracted automatically; consult the original for figures and tables.
