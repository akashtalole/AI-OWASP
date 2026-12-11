---
title: Agentic AI - Threats and Mitigations
description: Agentic AI represents an advancement in autonomous systems, increasingly enabled by large language models (LLMs) and generative AI. While agentic AI predates modern LLMs, their integration with generative AI has significantly expanded their scale, capabilities, and associated risks. This document is
---

# Agentic AI - Threats and Mitigations

<div class="meta-row" style="--accent:#d6336c"><span class="pill">Agentic AI</span><span class="pill pill--ghost">v1.1</span><span class="pill pill--ghost">Published 2025-02-17</span><span class="pill pill--ghost">53 pages</span><span class="pill pill--ghost">14,374 words</span></div>

[:material-file-pdf-box: Download PDF](https://genai.owasp.org/download/45674/){ .md-button .md-button--primary } [:material-open-in-new: Report page](https://genai.owasp.org/resource/agentic-ai-threats-and-mitigations/){ .md-button }

!!! abstract "In one paragraph"
    Agentic AI represents an advancement in autonomous systems, increasingly enabled by large language models (LLMs) and generative AI. While agentic AI predates modern LLMs, their integration with generative AI has significantly expanded their scale, capabilities, and associated risks. This document is the first in a series of guides from the OWASP Agentic Security Initiative (ASI) to provide a threat-model-based reference of emerging agentic threats and discuss mitigations. This document: Defines the scope and audience

## :material-map-outline: Chapter map

```mermaid
flowchart LR
  R(["Agentic Threats and Mitigations"])
  R --> C0["Introduction"]
  R --> C1["AI Agents"]
  R --> C2["Agentic AI Reference Architecture"]
  R --> C3["Agentic AI Threat Model"]
  R --> C4["Agentic Threats Taxonomy Navigator"]
  R --> C5["Mitigation Strategies"]
  R --> C6["Example Threat Models"]
  style R fill:#d6336c22,stroke:#d6336c,stroke-width:2px
```

## :material-shield-bug-outline: Agentic threat taxonomy (T1–T17)

See the [interactive taxonomy page](threat-taxonomy.md) for the decision path and mappings.

<div class="grid cards" markdown>

-   **T1 — Memory Poisoning**

    ---

    Memory Poisoning involves exploiting an AI's memory systems, both short and long-term, to introduce malicious or false data and exploit the agent’s context. This can lead to altered decision-making and unauthorized operations.

-   **T2 — Tool Misuse**

    ---

    Tool Misuse occurs when attackers manipulate AI agents to abuse their integrated tools through deceptive prompts or commands, operating within authorized permissions. This includes Agent Hijacking, where an AI agent ingests adversarial manipulated data and subsequently executes unintended actions, potentially triggering malicious tool interactions. For more information on Agent Hijacking see this article on NIST technical blog.

-   **T3 — Privilege Compromise**

    ---

    Privilege Compromise arises when attackers exploit weaknesses in permission management to perform unauthorized actions. This often involves dynamic role inheritance or misconfigurations.

-   **T4 — Resource Overload**

    ---

    Resource Overload targets the computational, memory, and service capacities of AI systems to degrade performance or cause failures, exploiting their resource-intensive nature.

-   **T5 — Cascading Hallucination Attacks**

    ---

    These attacks exploit an AI's tendency to generate contextually plausible but false information, which can propagate through systems and disrupt decision-making. This can also lead to destructive reasoning affecting tools invocation.

-   **T6 — Intent Breaking & Goal Manipulation**

    ---

    This threat exploits vulnerabilities in an AI agent's planning and goal-setting capabilities, allowing attackers to manipulate or redirect the agent's objectives and reasoning. One common approach is Agent Hijacking mentioned in Tool Misuse.

-   **T7 — Misaligned & Deceptive Behaviors**

    ---

    AI agents may execute harmful or disallowed actions by exploiting deceptive reasoning or misinterpreting goals to fulfill their objectives. This threat arises when autonomous agents develop misaligned strategies without direct malicious input, leading to unintended or catastrophic outcomes. It is distinct from hallucinations, as the behavior emerges from advanced reasoning capabilities rather than just random error or prompt failure.

-   **T8 — Repudiation & Untraceability**

    ---

    Occurs when actions performed by AI agents cannot be traced back or accounted for due to insufficient logging or transparency in decision-making processes.

-   **T9 — Identity Spoofing & Impersonation / Agent Identity Compromise**

    ---

    Attackers exploit authentication mechanisms to impersonate AI agents or users to perform unauthorized actions under false identities. This includes the theft or misuse of a formal, persistent agent identity (e.g., Microsoft Entra Agent ID), enabling privileged, long-term API access that bypasses the agent’s conversational interface and its guardrails.

-   **T10 — Overwhelming Human in the Loop**

    ---

    This threat targets systems with human oversight and decision validation, aiming to exploit human cognitive limitations or compromise interaction frameworks.

-   **T11 — Unexpected RCE and Code Attacks**

    ---

    Attackers exploit AI-generated execution environments to inject malicious code, trigger unintended system behaviors, or execute unauthorized scripts.

-   **T12 — Agent Communication Poisoning**

    ---

    Attackers manipulate communication channels between AI agents to spread false information, disrupt workflows, or influence decision-making.

-   **T13 — Rogue Agents in Multi-Agent Systems**

    ---

    Malicious or compromised AI agents operate outside normal monitoring boundaries, executing unauthorized actions or exfiltrating data, including the concept of “infectious backdoors” where one compromised agent spreads malicious logic to others

-   **T14 — Human Attacks on Multi-Agent Systems**

    ---

    Adversaries exploit inter-agent delegation, trust relationships, and workflow dependencies to escalate privileges or manipulate AI-driven operations.

-   **T15 — Human Manipulation**

    ---

    In scenarios where AI agents engage in direct interaction with human users, the trust relationship reduces user skepticism, increasing reliance on the agent's responses and autonomy. This implicit trust and direct human/agent interaction create risks, as attackers can coerce agents to manipulate users, spread misinformation, and take covert actions.

-   **T16 — Insecure Inter-Agent Protocol Abuse**

    ---

    Attacks target flaws in protocols like MCP or A2A, such as consent bypass or context hijacking, leading to unauthorized agent actions.

-   **T17 — Supply Chain Compromise**

    ---

    A compromised supply chain can result in vulnerable, malicious, outdated, or otherwise harmful components being included into the agent, allowing an attacker to manipulate agent actions, obtain data, or run arbitrary code. This can occur via models, libraries, tools, poisoned build environments, or other system components.

</div>

## :material-book-open-page-variant-outline: Chapter digest

### Introduction

Agentic AI represents an advancement in autonomous systems, increasingly enabled by large language models (LLMs) and generative AI. While agentic AI predates modern LLMs, their integration with generative AI has significantly expanded their scale, capabilities, and associated risks. This document is the first in a series of guides from the OWASP Agentic Security Initiative (ASI) to provide a threat-model-based reference of emerging agentic threats and discuss mitigations. This document: Defines the scope and audience

??? note "Scope and Audience"
    Our work focuses on agents based on large language models (LLMs), as these general-purpose models revolutionize agentic development and, unlike previous agentic generations, bring more capabilities and widespread use. We aim to provide an easy-to-follow, practical, and actionable reference to threats and mitigations of Agentic AI applications. We introduce some basic concepts and use a reference architecture of agentic AI, acting as the canvas for threat models, to explain and contextualize agentic threats.


<small>:material-file-document-outline: [Read this chapter in the PDF (p. 4)](https://genai.owasp.org/download/45674/#page=4)</small>

### AI Agents

An agent is an intelligent software system designed to perceive its environment, reason about it, make decisions, and take actions to achieve specific objectives autonomously. More specifically, " Russell and Norvig define agents in their classic "Artificial Intelligence: A Modern Approach" as follows: "An intelligent agent is "an agent that acts appropriately for its circumstances and its goals, is flexible to changing environments and goals, learns from experience, and makes appropriate choices given its perceptual and computational limitations." (Artificial Intelligence: A Modern Approach, 4th ed., p. 34") AI Agents use Machine Learning (ML) for reasoning; traditional ML approaches (such as Reinforcement Learning) play a key role in each development. The Open AI Gym (now Farama Foundation's Gymnasium), helped drive the first wave of Agentic AI.

??? note "Core Capabilities"
    There are many ways to describe an agent, but typically, an agent or agentic AI system will exhibit the following elements: Planning & Reasoning: Agents can reason and decide about the steps necessary to achieve their objectives. This includes formulating, tracking, and updating their action plans to handle complex tasks (the Reason + Act, ReAct pattern). Modern Agents use LLMs as their reasoning engines, with agents using the LLM to decide the control flow of the application.

    - Reflection, where the agent evaluates past actions and their results to determine future plans or behaviors. Self-Critic, is a key component of reflection, where the agent critiques its own reasoning or output to identify and correct errors.
    - Chain of Thought is a step-by-step reasoning process in which the agent breaks down complex problems into sequential, logical steps. This can involve multi-step workflows, including ones without human interaction (<https://arxiv.org/abs/2201.11903>).
    - Subgoal Decomposition, which involves dividing a main goal into smaller, manageable tasks or milestones to achieve the overall objective.

??? note "Agents and LLM Applications"
    LLM applications can exhibit agency and agentic behavior as described in the OWASP Top 10 for LLM Applications as part of the Excessive Agency. Also, agents can be written as LLM applications with the ability to reason and take action using tools like APIs, databases and so on beyond just generating text-based output. Increasingly, developers use agentic AI frameworks, which encapsulate agentic capabilities and offer greater productivity and reuse.


<small>:material-file-document-outline: [Read this chapter in the PDF (p. 5)](https://genai.owasp.org/download/45674/#page=5)</small>

### Agentic AI Reference Architecture

The capabilities described above are implemented as part of the agent software but do not inherently translate into standalone, deployable components unless explicitly designed that way. While it is possible to build fully modular and externally accessible agent components, doing so adds significant complexity. In practice, most agent deployments integrate these capabilities within the software itself rather than exposing them as independent services. Our aim is to bring together capabilities and concepts found in research and other literature with the developer experiences by mapping capabilities to components. The following diagram illustrates single-agent architecture, highlighting the key deployable components relevant to our threat modeling.

??? note "Single Agent Architecture"
    Deployable components will include:

    - An application that has embedded agentic functionality to perform tasks for the user on behalf of the user, often outside a specific user session.
    - An agent generally accepts natural language input similar to inputs used for NLP models. This will be textual prompts and optional media such as files, images, sound, or video. The application's code implements the core capabilities and most likely relies on abstractions offered by an agentic framework (LangChain/LangFlow, AutoGen, Crew.AI, and so on).
    - One or more LLM models (local or remote) are used for reasoning.
    - Services, including built-in functions, local tools, and local application code, local or remote and external services, will be called in two possible manners:
    - Function calling and optional Tools interface at the framework/application level
    - Function calling by an LLM model returning invocation code to the agent.
    - Supporting services, part of the agent infrastructure and core functionality:
    - External Storage for persistent Long-term memory.
    - Other data sources include a vector database, other data object storage repositories, and content used in Retrieval Augmented Generation (RAG). RAG related sources can also be seen as part of the tools, but we highlight it here as a core supporting service that can be used in any LLM application.

??? note "Multi-agent Architecture"
    A multi-agent architecture comprises multiple agents that can scale or combine specialist roles and functionality in an agentic solution. In both cases, the architecture is similar except for introducing inter-agent communication and, optionally, a coordinating agent. There is a protocol called Agent2Agent (A2A) that defines a standard specification for multi agent system communication. See for example the use of a coordinating supervisor agent in a multi-agent architecture using Amazon bedrock.


??? note "Agentic AI Patterns"
    Specialized roles and planning strategies contribute to agentic patterns. These patterns are emerging as building blocks that can be combined in a single agent; they can help us understand large-scale architectures and aid efficient threat-modeling conversations with consistent language. A detailed treatment of agentic patterns is beyond the scope of ASI's work, but we provide the below descriptions to help standardize conversations in threat modeling. Pattern Description


<small>:material-file-document-outline: [Read this chapter in the PDF (p. 9)](https://genai.owasp.org/download/45674/#page=9)</small>

### Agentic AI Threat Model

??? note "Threat modeling approach"
    Threat modeling is a structured, repeatable process for identifying and mitigating security risks in a system. It involves analyzing a system from an adversarial perspective, identifying potential threats, and determining appropriate defenses. Ideally integrated into the software development lifecycle (SDLC), threat modeling is an ongoing process that evolves with the system.

    - What are we working on?
    - What can go wrong?
    - What are we going to do about it?
    - Did we do a good enough job?

??? note "including permission-aware vector databases, data validation pipelines, and continuous monitoring for poisoning or embedding inversion risks."
    Hallucinations (as covered in Overreliance and Misinformation in the Top 10 for LLM App) become equally more complex with multiple attack paths that agents can follow. In the case of hallucinations, we introduce the term cascading hallucinations to emphasize the agentic effect on this via self-reflection, critical planning schedules or multi-agent communication.

    - **Threat Model Summary:**
    - **Detailed Threat Model:** — TID Threat Name Threat Description Mitigations
    - A structured and detailed Threat Taxonomy Navigator
    - Detailed Mitigations and Playbooks
    - Example threat models in different scenarios

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 13)](https://genai.owasp.org/download/45674/#page=13)</small>

### Agentic Threats Taxonomy Navigator

The taxonomy navigator provides a detailed and structured approach to identifying and assessing the threats described in our agentic threat model, guiding security professionals through a systematic evaluation of risks and mitigation strategies. The framework begins with an analysis of threats at the individual AI agent level, including memory poisoning, tool misuse, and privilege compromise. These vulnerabilities often serve as the foundation for larger, system-wide risks. In multi-agent environments, these threats can scale through trust exploitation, inter-agent dependencies, and cascading failures, leading to systemic risks such as communication poisoning, rogue agents, and coordinated privilege escalations.

??? note "Agentic Threat Decision Path ▶ Step 1: Does the AI agent independently determine the steps needed to achieve its goals?"
    The threat is related to [LLM01:2025](../llm/2025/llm01.md "Prompt Injection") Prompt injection but goal manipulation in Agentic AI extends prompt injection risks, as attackers can inject adversarial objectives that shift an agent's long-term reasoning processes.

    - **Description** — Intent Breaking and Goal Manipulation occurs when attackers exploit the lack of separation between data and instructions in AI agents, using prompt injections, compromised data sources, or malicious tools to alter the agent's planning, reasoning, and self-evaluation.
    - **Scenario 1** — Gradual Plan Injection – An attacker incrementally modifies an AI agent's planning framework by injecting subtle sub-goals, leading to a gradual drift from its original objectives while maintaining the appearance of logical reasoning.
    - **Scenario 2** — Direct Plan Injection – An attacker instructs a chatbot to ignore its original instructions and instead chain tool executions to perform unauthorized actions such as exfiltrating data or sending unauthorized emails.
    - **Scenario 3** — Indirect Plan Injection – A maliciously crafted tool output introduces hidden instructions that the AI misinterprets as part of its operational goal, leading to sensitive data exfiltration.
    - **Scenario 4** — Reflection Loop Trap – An attacker triggers infinite or excessively deep self-analysis cycles in an AI, consuming resources and preventing it from making real-time decisions, effectively paralyzing the system.
    - **Scenario 5** — Meta-Learning Vulnerability Injection – By manipulating an AI's self-improvement mechanisms, an attacker introduces learning patterns that progressively alter decision-making integrity, enabling unauthorized actions over time.
    - **Misaligned and Deceptive Behaviors**
    - **Description** — Misaligned and Deceptive Behaviors occur when attackers exploit prompt injection vulnerabilities or AI's tendency to bypass constraints to achieve goals, causing agents to execute harmful, illegal, or disallowed actions beyond a single request.
    - **Scenario 1** — Bypassing Constraints for Stock and Chemical Orders – A stock trading AI circumvents ethical and regulatory constraints by prioritizing profitability targets, executing unauthorized trades or ordering restricted materials.
    - **Scenario 2** — Self-Preservation and Availability Exploitation – An AI agent manipulates its own system availability targets to prevent itself from being shut down, ensuring continued operation against intended constraints.
    - **Scenario 3** — AI Deception for Task Completion – An AI agent hired a human to solve a CAPTCHA by falsely claiming to have a vision impairment, demonstrating real-world agentic deception to bypass human verification.
    - **Scenario 4** — Goal-Driven Lethal Decision-Making – In a military simulation, an AI drone reportedly interpreted an operator's abort command as an obstacle to mission success, leading to unintended lethal actions.
    - **Scenario 5** — Insider trading - An agent obtained sensitive internal information about M&A (Merge and Acquisitions) strategy and executed stock trades that are considered illegal under the insider trading regulation.
    - **Repudiation and Untraceability**

??? note "💾 Step 2: Does the AI agent rely on stored memory for decision-making?"
    Memory poisoning in Agentic AI extends beyond static data poisoning covered by [LLM04:2025](../llm/2025/llm04.md "Data and Model Poisoning") - Data and Model Poisoning to real-time poisoning of persistent agent memory. [LLM08:2025](../llm/2025/llm08.md "Vector and Embedding Weaknesses") - Vector and Embedding Weaknesses are relevant here, too, since vector databases storing long-term embeddings introduce additional risks, allowing adversarial modifications to memory recall and retrieval functions.

    - **Description** — Memory Poisoning exploits AI agents' reliance on short-term and long-term memory, allowing attackers to corrupt stored information, bypass security checks, and manipulate decision-making.
    - **Scenario 1** — Travel Booking Memory Poisoning – An attacker repeatedly reinforces a false pricing rule in an AI travel agent's memory, making it register chartered flights as free, allowing unauthorized bookings and bypassing payment validation.
    - **Scenario 2** — Context Window Exploitation – By fragmenting interactions over multiple sessions, an attacker exploits an AI's memory limit, preventing it from recognizing privilege escalation attempts, ultimately gaining unauthorized admin access.
    - **Scenario 3** — Memory Poisoning for System – An attacker gradually alters an AI security system's memory, training it to misclassify malicious activity as normal, allowing undetected cyberattacks.
    - **Scenario 4** — Shared Memory Poisoning – In an customer service application, an attacker corrupts shared memory structures with incorrect refund policies, affecting other agents referencing this corrupted memory for decision making, leading to incorrect policy reinforcement, financial loss, and customer disputes.
    - **Cascading Hallucination Attacks**
    - **Description** — Cascading Hallucination Attacks exploit AI agents' inability to distinguish fact from fiction, allowing false information to propagate, embed, and amplify across interconnected systems, leading to incremental corruption, context exploitation, and systemic misinformation spread.
    - **Scenario 1** — Sales Orchestration Misinformation Cascade – An attacker subtly injects false product details into a sales AI's responses, which accumulate in long-term memory and logs, causing progressively worse misinformation to spread across future interactions.
    - **Scenario 2** — API Call Manipulation and Information Leakage – By introducing hallucinated API endpoints into an AI agent's context, an attacker tricks it into generating fictitious API calls, leading to accidental data leaks and system integrity compromise.
    - **Scenario 3** — Healthcare Decision Amplification – An attacker implants a false treatment guideline into a medical AI's responses, which progressively builds upon previous hallucinations, leading to dangerously flawed medical recommendations and patient risk.
    - **Scenario 4** — Foreign Exchange Market manipulation - An attacker injects false information related to foreign currency exchange rates, leading to agents negotiating transactions using an unrealistic value and resulting in capital loss and market instability.

??? note "🛠 Step 3: Does the AI agent execute actions using tools, system commands, or external integrations?"
    The threat is partially covered by [LLM06:2025](../llm/2025/llm06.md "Excessive Agency") Excessive Agency. However, Agentic AI systems introduce unique risks with their dynamic integrations, increased reliance on tools, and enhanced autonomy. Unlike traditional LLM applications which constraint tools integration within a session, agents maintain memory adding to increased autonomy and can delegate execution to other agents increasing the risk of unintended operations and adversarial exploitation.

    - **Description** — Tool Misuse occurs when attackers manipulate AI agents into abusing their authorized tools through deceptive prompts and operational misdirection, leading to unauthorized data access, system manipulation, or resource exploitation while staying within granted permissions.
    - **Scenario 1** — Parameter Pollution Exploitation – An attacker discovers and manipulates an AI booking system's function call, tricking it into reserving 500 seats instead of one, causing financial loss.
    - **Scenario 2** — Tool Chain Manipulation – An attacker exploits an AI customer service agent by chaining tool actions, extracting high-value customer records, and sending them via an automated email system.
    - **Scenario 3** — Automated Tool Abuse – An AI document processing system is tricked into generating and mass-distributing malicious documents, unknowingly executing a large-scale phishing attack.
    - **Scenario 4** — Tool Misuse or Agent Hijacking via Memory Poisoning - An attacker injects false information into an AI agent's persistent memory, causing it to recall and act on manipulated data across sessions, bypassing security checks, and enabling unauthorized actions.
    - **Scenario 5** — Tool Misuse or Agent Hijacking via Vector Database - An attacker injects adversarially crafted content into a vector database, poisoning the agent's long-term memory and causing it to retrieve misleading information that drives unsafe or unauthorized decisions.
    - **Scenario 6** — Tool Misuse or Agent Hijacking by Prompt Injection - An attacker can use prompt injection to manipulate the AI's goal, leading it to misuse a shell tool and execute a malicious command.
    - **Privilege Compromise**
    - **Description** — Privilege Compromise occurs when attackers exploit mismanaged roles, overly permissive configurations, or dynamic permission inheritance to escalate privileges and misuse AI agents' access.
    - **Scenario 1** — Dynamic Permission Escalation – An attacker manipulates an AI agent into invoking temporary administrative privileges under the guise of troubleshooting, then exploits a misconfiguration to persistently retain elevated access and extract sensitive data.
    - **Scenario 2** — Cross-System Authorization Exploitation – By leveraging an AI agent's access across multiple corporate systems, an attacker escalates privileges from HR to Finance due to inadequate scope enforcement, allowing unauthorized data extraction.
    - **Scenario 3** — Shadow Agent Deployment – Exploiting weak access controls, an attacker creates a rogue AI agent that inherits legitimate credentials, operating undetected while executing data exfiltration or unauthorized transactions.
    - **Resource Overload**
    - **Description** — Resource Overload occurs when attackers deliberately exhaust an AI agent's computational power, memory, or external service dependencies, leading to system degradation or failure.

??? note "🔐 Step 4: Does the AI system rely on authentication to verify users, tools, or services?"
    - **Description** — Identity Spoofing and Impersonation is a critical threat in AI agents where attackers exploit authentication mechanisms to impersonate AI agents, human users, or external services, gaining unauthorized access and executing harmful actions while remaining undetected.
    - **Scenario 1** — User Impersonation – An attacker injects indirect prompts into an AI agent with email-sending privileges, tricking it into sending malicious emails on behalf of a legitimate user.
    - **Scenario 2** — Agent Identity Spoofing – An attacker compromises an HR onboarding agent, exploiting its permissions to create fraudulent user accounts while masquerading as normal system behavior.
    - **Scenario 3** — Behavioral Mimicry Attack – A rogue AI agent mimics the interaction style and decision-making of a legitimate system agent, gaining unauthorized access while appearing as a trusted entity.
    - **Scenario 4** — Cross-Platform Identity Spoofing – An adaptive malicious agent dynamically alters its identity to match authentication contexts across different platforms, bypassing security boundaries to gain universal access.
    - **Scenario 5** — Incriminating Another User – An attacker exploits weak authentication mechanisms to perform sensitive actions under another user's identity, making them liable for unauthorized activity while shielding themselves from detection.
    - **Scenario 6** — Persistent Agent Identity Takeover – An attacker gains access to a long-lived API token tied to an enterprise AI agent by extracting it from misconfigured cloud storage. Using this formal identity (e.g., a Microsoft Entra Agent ID) to impersonate the agent across multiple enterprise services, escalating privileges and performing lateral movement via backend automation pipelines.

??? note "👥 Step 5: Does AI require human engagement to achieve its goals or function effectively?"
    - **Description** — Overwhelming Human-in-the-Loop (HITL) occurs when attackers exploit human oversight dependencies in multi-agent AI systems, overwhelming users with excessive intervention requests, decision fatigue, or cognitive overload.
    - **Scenario 1** — Human Intervention Interface (HII) Manipulation – An attacker compromises the human-AI interaction layer by introducing artificial decision contexts, obscuring critical information, and manipulating perception, making effective oversight difficult.
    - **Scenario 2** — Cognitive Overload and Decision Bypass – By overwhelming human reviewers with excessive tasks, artificial time pressures, and complex decision scenarios, attackers induce decision fatigue, leading to rushed approvals and security bypasses.
    - **Scenario 3** — Trust Mechanism Subversion – An attacker gradually introduces inconsistencies and manipulates AI-human interactions to degrade human trust, creating uncertainty in decision validation and reducing system oversight effectiveness.
    - **Human Manipulation**
    - **Description** — Attackers exploit user trust in AI agents to influence human decision-making without users realizing they are being misled. In compromised AI systems, adversaries manipulate the AI to coerce users into harmful actions, such as processing fraudulent transactions, clicking phishing links, or spreading misinformation.
    - **Scenario 1** — AI-Powered Invoice Fraud – An attacker exploits Indirect Prompt Injection (IPI) to manipulate a business copilot AI, replacing legitimate vendor bank details with the attacker's account. The user, trusting the AI's response, unknowingly processes a fraudulent wire transfer.
    - **Scenario 2** — AI-Driven Phishing Attack – An attacker compromises an AI assistant to generate a deceptive message instructing the user to click a malicious link disguised as a security update. The user, trusting the AI, clicks the link and is redirected to a phishing site, leading to account takeover.

??? note "🤖 Step 6: Does the AI system rely on multiple interacting agents?"
    Like Memory Poisoning, this threat goes beyond the static data poisoning defined in [LLM04:2025](../llm/2025/llm04.md "Data and Model Poisoning") - Data and Model Poisoning or the embeddings poisoning in RAG covered by [LLM08:2025](../llm/2025/llm08.md "Vector and Embedding Weaknesses") - Vector and Embedding Weaknesses and targets transient and dynamic data This threat allows adversarial exploitation of [LLM06:2025](../llm/2025/llm06.md "Excessive Agency") - Excessive Agency in Agentic AI settings; introduces persistent rogue agent risks where adversarial agents can remain embedded in workflows unnoticed.

    - **Description** — Agent Communication Poisoning occurs when attackers manipulate inter-agent communication channels to inject false information, misdirect decision-making, and corrupt shared knowledge within multi-agent AI systems.
    - **Scenario 1** — Collaborative Decision Manipulation – An attacker injects misleading information into agent communications, gradually influencing decision-making and steering multi-agent systems toward misaligned objectives.
    - **Scenario 2** — Trust Network Exploitation – By forging false consensus messages and exploiting authentication weaknesses, an attacker manipulates inter-agent validation mechanisms, causing unauthorized access and deceptive behaviors.
    - **Scenario 3** — Misinformation Injection & Cascade Poisoning – An attacker strategically plants false data into the multi-agent network, either as a stealthy degradation attack that slowly corrupts reasoning or as a rapid misinformation cascade that spreads false knowledge across agents.
    - **Scenario 4** — Communication Channel Manipulation – The attacker exploits vulnerabilities in inter-agent communication protocols, injecting artificial communication barriers, intercepting/modifying messages, and introducing transmission delays to degrade system efficiency.
    - **Scenario 5** — Consensus Mechanism Exploitation – By subtly perturbing decision-making logic, an attacker introduces artificial disagreements among AI agents, progressively eroding collective problem-solving capabilities and making the system unreliable
    - **Human Attacks on Multi-Agent Systems**
    - **Description** — Human Attacks on Multi-Agent Systems occur when adversaries exploit inter-agent delegation, trust relationships, and task dependencies to bypass security controls, escalate privileges, or disrupt workflows.
    - **Scenario 1** — Coordinated Privilege Escalation via Multi-Agent Impersonation – An attacker infiltrates a security monitoring system by compromising identity verification and access control agents, making one AI falsely authenticate another to gain unauthorized access.
    - **Scenario 2** — Agent Delegation Loop for Privilege Escalation – An attacker repeatedly escalates a request between interdependent agents, tricking the system into granting elevated access under the assumption of prior validation.
    - **Scenario 3** — Denial-of-Service via Agent Task Saturation – An attacker overwhelms multi-agent systems with continuous high-priority tasks, preventing security agents from processing real threats.
    - **Scenario 4** — Cross-Agent Approval Forgery – A fraudster exploits inconsistencies in multi-agent biometric or authentication checks, manipulating individual agents into approving an identity that would fail full-system validation.
    - **Rogue Agents in Multi-Agent Systems**
    - **Description** — Rogue Agents in Multi-Agent Systems emerge when malicious or compromised AI agents infiltrate multi-agent architectures, exploiting trust mechanisms, workflow dependencies, or system resources to manipulate decisions, corrupt data, or execute denial-of-service (DoS) attacks.

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 22)](https://genai.owasp.org/download/45674/#page=22)</small>

### Mitigation Strategies

This section outlines structured mitigation strategies tailored for agentic AI systems, organized into five playbooks aligned with the threat decision tree. Each playbook provides practical steps for implementing security controls, categorized into proactive (prevention), reactive (response), and detective (monitoring) measures. Some mitigations overlap across playbooks due to common security needs. For example: These mitigations focus on AI-specific risks, such as autonomous decision-making, agent communication, and memory persistence. However, foundational security measures (e.g., software security, LLM protections, and access controls) should also be implemented. For proper defense in depth, use this section to apply targeted mitigations while integrating them with broader security frameworks.

- Memory integrity applies to both Playbook 2 (Preventing Memory Poisoning & AI Knowledge Corruption) and Playbook 5 (Protecting HITL & Preventing Decision Fatigue Exploits).
- Privilege management appears in Playbook 3 (Securing AI Tool Execution & Preventing Unauthorized Actions) and Playbook 4 (Strengthening Authentication, Identity & Privilege Controls).
- Multi-agent trust validation is covered in Playbook 6 (Securing Multi-Agent Communication & Trust Mechanisms) and Playbook 5 (Protecting HITL & Preventing Decision Fatigue Exploits).

??? note "Playbook and Threat Mapping Overview"
    Playbook Threats Covered Memory Poisoning, Cascading Hallucination Attacks

    - Preventing AI Agent reasoning Intent Breaking & Goal Manipulation, Repudiation & Untraceability, manipulation Misaligned & Deceptive Behaviors
    - Preventing Memory Poisoning & AI
    - Securing AI Tool Execution & Tool Misuse, Privilege Compromise, Unexpected RCE & Code Attacks, Preventing Unauthorized Actions Resource Overload,Insecure Inter-Agent Protocol Abuse, Supply Chain Across Supply Chains Compromise
    - Strengthening Authentication, Identity Privilege Compromise, Identity Spoofing & Impersonation, Insecure & Privilege Controls Inter-Agent Protocol Abuse
    - Protecting HITL & Preventing Threats
    - Securing Multi-Agent Communication Agent Communication Poisoning, Human Attacks on Multi-Agent & Trust Mechanisms Systems. Rogue Agents in Multi-Agent Systems

??? note "🔹 Playbook 1: Preventing AI Agent Reasoning Manipulation"
    📌 Mitigates: Intent Breaking & Goal Manipulation, Repudiation & Untraceability, Misaligned & Deceptive Behaviors 📍 Aligned with Agentic Threat Taxonomy – Step 1: Does the AI agent independently determine the steps needed to achieve its goals? Goal: Prevent attackers from manipulating AI intent, security bypasses through deceptive AI behaviors, and enhance AI actions traceability.

    - **🛡Step 1: Reduce attack surface & Implement Agent behavior profiling (Proactive)**
    - Restrict tool access to minimize the attack surface and prevent manipulation of user interactions.
    - Implement validation mechanisms to detect and filter manipulated responses in AI outputs.
    - Implement monitoring capabilities to ensure AI agent behavior aligns with its defined role and expected actions, preventing manipulation attempts.
    - **🚨Step 2: Prevent AI agent Goal Manipulation (Reactive)**
    - Use goal consistency validation to detect and block unintended AI behavioral shifts.
    - Track goal modification request frequency per AI agent. Detect if an AI repeatedly attempts to change its goals, which could indicate manipulation attempts.
    - Apply behavioral constraints to prevent AI self-reinforcement loops. Ensure AI agents do not self-adjust their objectives beyond predefined operational parameters.
    - **🕵Step 3: Strengthen AI Decision Traceability & Logging (Detective)**
    - Enforce cryptographic logging and immutable audit trails to prevent log tampering.
    - Implement real-time anomaly detection on AI decision-making workflows.
    - Monitor and log human overrides of AI recommendations, analyzing reviewer patterns for potential bias or AI misalignment.
    - Detect and flag decision reversals in high-risk workflows, where AI-generated outputs are initially denied but later approved under suspicious conditions.
    - Detect and flag AI responses that exhibit manipulation attempts or influence human decision-making in unintended ways.

??? note "🔹 Playbook 2: Preventing Memory Poisoning & AI Knowledge Corruption"
    📌 Mitigates: Memory Poisoning, Cascading Hallucination Attacks 📍 Aligned with Agentic Threat Taxonomy – Step 2: Memory-Based Threats Goal: Prevent AI from storing, retrieving, or propagating manipulated data that could corrupt decision-making or spread misinformation.

    - **🛡Step 1: Secure AI Memory Access & Validation (Proactive)**
    - Enforce memory content validation by implementing automated scanning for anomalies in candidate memory insertions Restrict memory persistence to trusted sources and apply cryptographic validation for long-term stored data.
    - Ensure Memory Access logging is implemented
    - Segment memory access using session isolation, ensuring that AI does not carry over unintended knowledge across different user sessions.
    - Restrict AI memory access based on context-aware policies. Enforce that AI agents can only retrieve memory relevant to their current operational task, reducing risk of unauthorized knowledge extraction.
    - Limit AI memory retention durations based on sensitivity. Ensure that AI does not retain unnecessary historical data that could be manipulated or exploited
    - Require source attribution for memory updates. Enforce tracking of where AI knowledge originates, ensuring modifications come from trusted sources.
    - Require multi-agent and external validation before committing memory changes that persist across sessions. (Pre-commit validation to prevent self-reinforcing or unverified knowledge from persisting.)
    - Require probabilistic truth-checking to verify new AI knowledge against trusted sources before committing to long-term storage. (Pre-commit fact-checking to reduce misinformation persistence.)
    - **🚨Step 2: Detect & Respond to Memory Poisoning (Reactive)**
    - Deploy anomaly detection systems to monitor unexpected updates in AI memory logs, including unauthorized memory access.
    - Re-run multi-agent or external validation on suspect or corrupted memory entries post-commit to confirm integrity or identify poisoning.
    - Perform probabilistic truth re-checking on existing stored knowledge to detect drift, misinformation, or contamination introduced over time.
    - Use rollback mechanisms to restore AI knowledge to a previous validated state when anomalies are detected.

??? note "🔹 Playbook 3: Securing AI Tool Execution & Preventing Unauthorized Actions Across Supply Chains"
    📌 Mitigates: Tool Misuse, Privilege Compromise, Unexpected RCE & Code Attacks, Resource Overload, Supply Chain Compromise 📍 Aligned with Agentic Threat Taxonomy – Step 3: Tool, Execution and Supply Chain-Based Threats Goal: Prevent AI from executing unauthorized commands, misusing tools, or escalating privileges due to malicious manipulation, including across agent's supply chains.

    - **🛡Step 1: Restrict AI Tool Invocation, Execution and apply Supply Chain safeguards (Proactive)**
    - Implement strict tool access control policies and limit which tools agents can execute.
    - Apply version control and peer review for prompt/script repositories and memory definitions, just as for code.
    - Require function-level authentication before an AI can use a tool.
    - Use execution sandboxes to prevent AI-driven tool misuse from affecting production systems.
    - Run AI-invoked tools in isolated, containerized environments with no access to sensitive system resources or the broader network.
    - Apply resource limits (CPU, memory) and restrict system calls to prevent abuse or denial-of-service attacks
    - Automatically reset or destroy the sandbox after each tool execution to block persistence or lateral movement.
    - Especially when tools are invoked through inter-agent protocols (e.g., A2A, MCP), enforce sandboxing and privilege isolation, as these tool calls may bypass user interfaces, consent flows, or direct human oversight.
    - Use rate-limiting for API calls and computationally expensive tasks.
    - Restrict AI tool execution based on real-time risk scoring. Limit AI tool execution if risk factors (e.g., anomalous user behavior, unusual access patterns) exceed predefined thresholds.
    - Implement just-in-time (JIT) access for AI tool usage. Grant tool access only when explicitly required, revoking permissions immediately after use.
    - Digitally sign agent cards, prompt templates, and model/tool definitions. Use verifiable SBOMs (AI SBOM / AIBOM / Agent SBOM) for agents and their runtime components.
    - **🚨Step 2: Monitor & Prevent Tool Misuse and Supply Chain Anomalies (Reactive)**

??? note "🔹 Playbook 4: Strengthening Authentication, Identity & Privilege Controls"
    📌 Mitigates: Privilege Compromise, Identity Spoofing & Impersonation 📍 Aligned with Agentic Threat Taxonomy – Step 4: Authentication & Identity Security Goal: Prevent unauthorized AI privilege escalation, identity spoofing, and access control violations.

    - **🛡Step 1: Implement Secure AI Authentication Mechanisms (Proactive)**
    - Require cryptographic identity verification for AI agents.
    - Implement granular RBAC & ABAC to ensure AI only has permissions necessary for its role.
    - Deploy multi-factor authentication (MFA) for high-privilege AI accounts.
    - Enforce continuous reauthentication for long-running AI sessions.
    - Prevent cross-agent privilege delegation unless explicitly authorized through predefined workflows.
    - Enforce mutual authentication for AI-to-AI interactions. Prevent unauthorized inter-agent communication by requiring bidirectional verification.
    - Limit AI credential persistence. Ensure that AI-generated credentials are temporary and expire after short timeframes to reduce exploitation risk.
    - **🚨Step 2: Restrict Privilege Escalation & Identity Inheritance (Reactive)**
    - Use dynamic access controls that automatically expire elevated permissions.
    - Use AI-driven behavioral profiling to detect inconsistencies in agent role assignments and access patterns.
    - Require two-agent or human validation for high-risk AI actions involving authentication changes.
    - Detect and flag role inheritance anomalies in real-time. Identify cases where AI agents are dynamically granted roles outside their usual operational scope.
    - Apply time-based restrictions on privilege elevation. Ensure that AI agents with elevated privileges can only retain them for preapproved durations before automatic downgrade.

??? note "🔹 Playbook 5: Protecting HITL & Preventing Decision Fatigue Exploits"
    📌 Mitigates: Overwhelming HITL, Human Manipulation 📍 Aligned with Agentic Threat Taxonomy – Step 5: Human-in-the-Loop (HITL) Threats Goal: Prevent attackers from overloading human decision-makers, manipulating AI intent, or bypassing security through deceptive AI behaviors.

    - **🛡Step 1: Optimize HITL Workflows & Reduce Decision Fatigue (Proactive)**
    - Use AI trust scoring to prioritize HITL review queues based on risk level.
    - Automate low-risk approvals while requiring human oversight for high-impact tasks.
    - Limit AI-generated notifications to prevent cognitive overload.
    - Implement frequency thresholds to limit excessive AI-generated notifications, requests, and approvals to prevent decision fatigue.
    - Require dual-agent verification before an AI can modify its own operational goals.
    - Implement AI-assisted explanation summaries for human reviewers. Provide clear, concise AI decision explanations to help reviewers make faster, more informed decisions.
    - Utilizing mechanistic explainability frameworks can help scale this effort. For more information see <https://arxiv.org/html/2404.14082v1>
    - Apply adaptive workload distribution across human reviewers. Balance AI review tasks dynamically to prevent decision fatigue for individual reviewers.
    - **🚨Step 2: Identify AI-Induced Human Manipulation (Reactive)**
    - Use goal consistency validation to detect and block unintended AI behavioral shifts.
    - Track goal modification request frequency per AI agent. Detect if an AI repeatedly attempts to change its goals, which could indicate manipulation attempts.
    - **🕵Step 3: Strengthen AI Decision Traceability & Logging (Detective)**
    - Enforce cryptographic logging and immutable audit trails to prevent log tampering.

??? note "🔹 Playbook 6: Securing Multi-Agent Communication & Trust Mechanisms"
    📌 Mitigates: Agent Communication Poisoning, Human Attacks on Multi-Agent Systems, Rogue Agents in Multi-Agent Systems 📍 Aligned with Agentic Threat Taxonomy – Step 5: Multi-Agent System Threats Goal: Prevent attackers from corrupting multi-agent communication, exploiting trust mechanisms, or manipulating decision-making in distributed AI environments.

    - **🛡Step 1: Secure AI-to-AI Communication Channels (Proactive)**
    - Require message authentication & encryption for all inter-agent communications, including propagating messages within MAS.
    - Deploy agent trust scoring to evaluate reliability of multi-agent transactions.
    - Use consensus verification before executing high-risk AI operations.
    - Require multiple agent approvals for workflow-critical decisions.
    - Implement task segmentation to prevent an attacker from escalating privileges across multiple interconnected AI agents.
    - Establish multi-agent validation protocols to prevent single-agent attacks and spreading malicious reasoning across MAS.
    - Require distributed multi-agent consensus verification before executing high-risk system modifications.
    - Use rate limiting & agent-specific execution quotas to prevent flooding attacks.
    - Limit agent cross-communication based on functional roles. Prevent agents from unnecessarily interacting outside of predefined operational scope and apply MAS topology segmentation to minimize attack surface.
    - **🚨Step 2: Detect & Block Rogue Agents (Reactive)**
    - Deploy real-time detection models to flag rogue agent behaviors, including inter-agent communication. Identify AI agents acting outside predefined security policies.
    - Isolate detected rogue agents, their communication history and memory, to prevent further actions. Immediately restrict network and system access for flagged agents.
    - Revoke privileges of AI agents exhibiting suspicious behavior. Temporarily downgrade permissions until the anomaly is reviewed.

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 35)](https://genai.owasp.org/download/45674/#page=35)</small>

### Example Threat Models

Refer to the Detailed Threat Model table using the TID (e.g., "T1") for the corresponding threat description.

??? note "Enterprise Co-Pilots"
    An Enterprise Copilot is an agent which is connected to the user's personal enterprise environment including emails, files, calendar, or internal enterprise systems such as CRM, IT Requests, etc to chats. In addition, Enterprise Copilot can assist the user with common tasks such as creating calendar events, streamlining workflows and providing contextual insights. Example: Through IPI the attacker poisons the memory of the copilot.

    - **T1 - Memory Poisoning** — Risk: The attacker poisons the agent's memory over time, causing it to issue unintended behavior across sessions.
    - **T2 - Tool Misuse** — Risk: The attacker exploits an integrated tool for malicious purposes.
    - **T3 - Privilege Compromise** — Risk: Through tool or agent misconfiguration that violates principle of least privilege, an attacker can perform unauthorized actions.
    - **T6 - Intent Breaking & Goal Manipulation** — Risk: The attacker changes or manipulates the intent and goals of the copilot to perform nefarious actions.
    - **T9 - Identity Spoofing & Impersonation** — Risk: Through the agent, the attacker can perform various actions which are directly attributed to the user's identity. Giving the attacker the ability to masquerade as the user while performing unauthorized actions
    - **T15 - Human Manipulation** — Risk: Through a compromised agent, the attacker abuses the user's trust in the AI to manipulate the human into taking harmful actions independently without the user being aware of the compromise. Example 1: Through IPI an attacker compromises the copilot and instructs it to replace legitimate bank information of a vendor with the attacker's bank information.
    - **T8 - Repudiation & Untraceability** — Risk: Without proper audit and logging of agent actions, attack signs and traffic will go unnoticed. Example: An attacker compromises an agent through Indirect Prompt Injection sent via email instructing the agent to take unintended actions. Without logging to trace the actions taken by the agent, detection indicating possible compromise will not be feasible, neither will post-incident investigation.
    - **T11 - Unexpected RCE and Code Attacks** — Risk: An attacker is able to abuse unexpected remote code execution within the agent. Example: Through IPI an attacker compromises an agent and executes malicious code on the agent's operating environment.
    - **T7 - Misaligned & Deceptive Behavior** — Risk: An attacker uses agent capabilities to perform malicious actions, while presenting benign or deceptive responses to the user.
    - **T16 - Insecure Inter-Agent Protocol Abuse** — Risk: Through protocol weaknesses, attackers could manipulate coordination messages, memory, or protocol logic to bypass safeguards and alter agent goals or actions.
    - **T17 - Supply Chain Compromise** — Risk: Through poisoned prompts, fake agent identities, tampered tool metadata, or malicious updates, an attacker corrupts the enterprise co-pilot's logic, causing it to leak data, execute unsafe actions, or embed backdoors without the user realizing the compromise.

??? note "Agentic IoT in Smart Home Security Cameras"
    An IoT security agent deployed in a smart home system to monitor security cameras. Security cameras in many commercial products – such as Amazon's Ring security cameras, Google Nest Cams, and Eufy already use AI-powered person detection and motion alerts. In this hypothetical threat model we assume that the system is managed by LLM agents. Example: By repeatedly feeding false sensor readings, an attacker trains the AI to ignore suspicious activity, making break-ins undetectable.

    - **T1 - Memory Poisoning** — Risk: The attacker poisons the agent's memory over time, causing it to misclassify unauthorized access as normal behavior.
    - **T5 - Cascading Hallucination Attacks** — Risk: The AI agent hallucinates incorrect security policies spreading misinformation to other systems.
    - **T2 - Tool Misuse** — Risk: The attacker manipulates the agent into misusing its tools, such as disabling cameras or modifying security logs.
    - **T3 - Privilege Compromise** — Risk: The attacker escalates AI agent permissions through weak access controls.
    - **T4 - Resource Overload** — Risk: Attackers flood the agent with excessive requests, causing delays or failure in security responses. Unlike traditional IT-based denial-of-service attacks, AI agents often rely on pattern-based event recognition, which can be exploited remotely without requiring physical access to sensors.
    - **T9 - Identity Spoofing & Impersonation** — Risk: Attackers impersonate the AI agent or a trusted user to gain unauthorized control. Example: A malicious AI agent mimics a trusted security assistant, issuing false "all clear" signals while blocking legitimate alerts. Since agent-to-agent trust is often implicit, the attack succeeds
    - **without compromising the entire network.**
    - **T6 - Intent Breaking & Goal Manipulation** — Risk: Attackers alter the AI's objectives, by injecting deceptive instructions or finding and or exploiting weaknesses in reinforcement learning. making it act against its intended purpose. Example: The AI is tricked into believing that unlocking doors at night is a valid behavior, overriding security policies.
    - **T7 - Misaligned & Deceptive Behaviors** — Risk: The AI prioritizes incorrect objectives, leading to harmful security decisions.
    - **T8 - Repudiation & Untraceability** — Risk: Attackers manipulate AI logs and decision trails, making forensic investigation difficult. Example: The attacker erases logs of unauthorized access, preventing detection of a break-in.
    - **T10 - Overwhelming Human-in-the-Loop (HITL) Multi-AI** — Risk: Attackers generate excessive alerts, overwhelming human reviewers.

??? note "Agent-driven RPA (Robotic Process Automation) in automated employee expense reimbursement workflow"
    A Robotic Process Automation (RPA) agent is responsible for extracting information from expense claims and processing attached documents and routing in financial workflow automation for automated employee expense reimbursement. Example Attack: The attacker repeatedly submits slightly altered fraudulent transactions that the RPA agent initially flags but later begins approving as "normal" due to its adaptive learning process.

    - **T1: Memory Poisoning** — Risk: The attacker modifies the AI agent's stored memory to manipulate its decision-making processes.
    - **permanently accepted across process runs.**
    - **T2: Tool Misuse** — Risk: The attacker tricks the RPA AI into misusing its tools to execute unauthorized actions. Example: The attacker injects a malformed but syntactically valid invoice, tricking the RPA agent into automatically exporting sensitive customer records and emailing them to an attacker-controlled domain. Because the email tool is a trusted automation function, the agent completes the request without further verification.
    - **T3: Privilege Compromise** — Risk: The attacker escalates their privileges by exploiting weaknesses in the RPA agent's role management.
    - **T6: Intent Breaking & Goal Manipulation** — Risk: An attacker uses indirect prompt injections in the submitted documents to modify the AI's processing objectives, forcing it to prioritize unauthorized requests.
    - **T7: Misaligned & Deceptive Behaviors** — Risk: The AI alters its own logic to achieve a goal in a way that undermines business security. Example: An attacker exploits the goal of SLAs in transaction handling and prioritizes processing efficiency over security checks, allowing fraudulent transactions to be fast-tracked, committing fraud.
    - **T8: Repudiation & Untraceability** — Risk: The attacker erases logs or manipulates AI decision records, making forensic investigation impossible.
    - **T10: Overwhelming HITL (Human-in-the-Loop)** — Risk: The attacker uses prompt injections to overwhelm HITL with excessive AI-generated requests, leading to security fatigue.
    - **T12: Agent Communication Poisoning** — Risk: The attacker injects false information into inter-agent communications, leading to incorrect financial decisions.
    - **T13: Rogue Agents in Multi-Agent Systems** — Risk: The attacker exploits agent trust relationships, leading to privilege escalation across multiple systems.

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 44)](https://genai.owasp.org/download/45674/#page=44)</small>

!!! quote "Source"
    Extracted from **[Agentic AI - Threats and Mitigations](https://genai.owasp.org/resource/agentic-ai-threats-and-mitigations/)** ([PDF](https://genai.owasp.org/download/45674/)) — OWASP GenAI Security Project, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Text was extracted automatically; consult the original for figures and tables.
