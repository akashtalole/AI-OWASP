---
title: Multi-Agentic System Threat Modeling Guide v1.0
description: This guide builds on the OWASP Agentic AI – Threats and Mitigations publication, our master agentic threat taxonomy, by applying its threat taxonomy to real-world multi-agent systems (MAS). These systems, characterized by multiple autonomous agents coordinating to achieve shared or distributed goals
---

# Multi-Agentic System Threat Modeling Guide v1.0

<div class="meta-row" style="--accent:#d6336c"><span class="pill">Agentic AI</span><span class="pill pill--ghost">v1.0</span><span class="pill pill--ghost">Published 2025-04-23</span><span class="pill pill--ghost">63 pages</span><span class="pill pill--ghost">13,806 words</span></div>

[:material-file-pdf-box: Download PDF](https://genai.owasp.org/download/46950/){ .md-button .md-button--primary } [:material-open-in-new: Report page](https://genai.owasp.org/resource/multi-agentic-system-threat-modeling-guide-v1-0/){ .md-button }

!!! abstract "In one paragraph"
    This guide builds on the OWASP Agentic AI – Threats and Mitigations publication, our master agentic threat taxonomy, by applying its threat taxonomy to real-world multi-agent systems (MAS). These systems, characterized by multiple autonomous agents coordinating to achieve shared or distributed goals, introduce additional complexity and new attack surfaces. Our objective is to demonstrate the application of the MAESTRO (Multi-Agent Environment, Security, Threat, Risk, and Outcome) framework, layered and architectural methodology, as a companion to the OWASP Agentic Security Initiative (ASI) threat taxonomy. This methodology is employed to conduct structured threat modeling in greater detail. The focus is on agentic threats previously defined by OWASP, including Tool Misuse, Intent Manipulation, and Privilege Compromise, and how they manifest within intricate MAS deployments.

## :material-map-outline: Chapter map

```mermaid
flowchart LR
  R(["Multi-Agent Threat Modeling"])
  R --> C0["Executive Summary"]
  R --> C1["1. Introduction"]
  R --> C2["2. Overview of MAESTRO Framework"]
  R --> C3["3. RPA Expense Reimbursement Agent Threat…"]
  R --> C4["4. Eliza OS Threat Modelling Using MAESTRO…"]
  R --> C5["5. Threat Modeling Anthropic MCP Protocol…"]
  style R fill:#d6336c22,stroke:#d6336c,stroke-width:2px
```

## :material-book-open-page-variant-outline: Chapter digest

### Executive Summary

This guide builds on the OWASP Agentic AI – Threats and Mitigations publication, our master agentic threat taxonomy, by applying its threat taxonomy to real-world multi-agent systems (MAS). These systems, characterized by multiple autonomous agents coordinating to achieve shared or distributed goals, introduce additional complexity and new attack surfaces. Our objective is to demonstrate the application of the MAESTRO (Multi-Agent Environment, Security, Threat, Risk, and Outcome) framework, layered and architectural methodology, as a companion to the OWASP Agentic Security Initiative (ASI) threat taxonomy. This methodology is employed to conduct structured threat modeling in greater detail. The focus is on agentic threats previously defined by OWASP, including Tool Misuse, Intent Manipulation, and Privilege Compromise, and how they manifest within intricate MAS deployments.

- Applying OWASP ASI threats to multi-agent systems using MAESTRO.
- Highlighting how inter-agent coordination, autonomy, and memory amplify risks.
- Using real-world examples to demonstrate expanded attack paths and system-wide vulnerabilities.
- **Applying the MAESTRO Threat Modelling Framework** — Demonstrates use of the MAESTRO layered framework to map threats across seven architectural layers, including cross-layer risks unique to MAS environments.
- **Extended Threat Coverage** — Introduces a new MAS-specific threat modelling methodology designed to identify agentic threat scenarios that complement the ASI threat taxonomy—such as model instability, plugin compromise, and cross agent interference—thereby expanding visibility into the agentic attack surface
- **Use Case Deep Dives** — Provides detailed modelling of real-world scenarios (RPA Reimbursement Agent, Eliza OS, Anthropic MCP Protocol) to illustrate layered vulnerabilities and practical applications of MAESTRO.
- **Agentic Factors Emphasis** — Reinforces how Non-Determinism, Autonomy, Agent Identity Management, and Agent-to-Agent Communication contribute to emergent threats.
- **Actionable Guidance** — Offers practical, architecture-aligned threat modelling guidance for secure MAS design and deployment.

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 4)](https://genai.owasp.org/download/46950/#page=4)</small>

### 1. Introduction

This document extends the OWASP Agentic Security Initiative's (ASI) "Agentic AI - Threats and Mitigations" to provide a more in-depth threat modelling of an agentic system to cover the existing taxonomy alongside AppSec and broader AI threat landscape.

??? note "1.1 Scope and Audience"
    This guide demonstrates how ASI-defined threats can be analyzed using the MAESTRO methodology in layered, multi-agent deployments. It uses the Multi-Agent System (MAS) pattern where multiple autonomous agents interact within a shared environment to complete tasks or achieve common or individual objectives. A multi-agent system differs from a single agent system from a security perspective due to complexity of agent-to-agent communication and increased attack surface.


??? note "Definition"
    The Multi-Agent System (MAS) pattern consists of multiple agents with various degrees of autonomy that interact with each other and with their shared environment to achieve individual and/or collective goals. These agents can be homogeneous or heterogeneous, execute sequentially, in parallel or hierarchically and they communicate, coordinate, and cooperate (or sometimes compete) to perform complex tasks beyond the capabilities of a single agent.


??? note "Key Features"
    We now introduce the key features offered by MAS (<https://github.com/modelcontextprotocol>).

    - **Distributed Autonomy** — Agents operate independently yet contribute to the overall system goals.
    - **Inter-Agent Communication** — Agents exchange information, coordinate actions, and negotiate goals.
    - **Collaboration & Competition** — Agents can cooperate to achieve a common goal or compete for resources or individual objectives.
    - **Emergent Behaviour** — Complex system behaviour arises from the interactions among agents.
    - **Scalability & Adaptability** — Systems can be scaled by adding or removing agents, enabling adaptability to changes.
    - **Centralized, Hierarchical, and Decentralized Control** — Depending on the actual application, there may be a centralized 'manager' agent to control/orchestrate all other agents. Alternatively, the system may lack a central controlling entity.
    - **Task Distribution** — Individual agents have specific roles and responsibilities, contributing to overall system objectives.
    - **Memory & Learning** — Agents can learn over time using context awareness and experienced-based adaptation.
    - **Heterogeneous** — Agents can have different skills sets, authority levels, or access to data.
    - **Self-Organizing Behaviour** — Agents dynamically form subgroups, hierarchies, or workflows based on task demands without explicit centralized control.
    - **World-Agent Communication** — A subset of the MAS interacts, during execution, with non-agentic systems (e.g., APIs, databases, or hardware). These systems are not autonomous or goal-driven but are integral parts of the environment that agents must interface with to complete tasks).
    - **Agent Independence** — Distinct MASs can share agents due to their independent nature, potentially leading to data, resource, and responsibility leakage between MAS systems.
    - **Agent to Agent Communication** — Agent can communicate with another Agent for task completion, and workflow processing. We are glad to see there is now a standard protocol for this. Google's Agent2Agent (A2A) protocol provide a standard way with industry support to enable agent to discover other agent's capability and communicate with other agents

??? note "Limitations"
    Agentic systems have their own limitations beyond the scope of our work. It is important to be aware of the limitations of Multi-Agent Systems (MAS) affecting their security. These characteristics introduce novel risks compared to traditional or single-agent systems: These limitations are not inherent flaws but highlight areas requiring enhanced security engineering, monitoring, and policy enforcement in MAS deployments.

    - **Expanded Attack Surface** — The increased attack surface and distributed nature of multi-agent systems can make them more vulnerable to security threats, especially when involving human and AI agents.
    - **Trust, Bias, and Adversarial Exploitation** — Issues of trust and bias arise, particularly in collaborative systems involving AI agents trained on biased data or containing malicious code. Trust mechanisms can be exploited by malicious agents impersonating trusted actors or introducing subtle biases over time.
    - **Agent Coordination Failures in Dynamic Environments** — Coordination mechanisms may break down in adversarial or changing environments, leading to unintended consequences.
    - **Inability to Verify Decision Lineage (Explainability & Auditability Issues)** — MAS systems often lack clear decision traces, making forensic investigation and compliance difficult.
    - **Man-in-the-Middle Attacks** — Intercepting agent communication to alter commands or extract data.
    - **Lack of Accountability** — Unlike human employees, agents face no consequences for their actions, leading to misalignment in motivation.
    - **Identity Sprawl and Access Complexity** — Managing identity and access control in MAS environments can become highly complex due to the vast number of interacting agents.

??? note "Use Case(s)"
    Here are some example use cases for MAS in different verticals, demonstrating its versatility:

    - **Distributed Robotics** — Multiple robots coordinating tasks in warehouses, factory operations, factory optimization, construction sites, trip planning or disaster response.
    - **Supply Chain Management** — Agents representing different entities (suppliers, manufacturers, distributors) optimizing the supply chain.
    - **Smart City Infrastructure** — Agents controlling traffic lights, energy grids, and public safety systems to improve urban management.
    - **Collaborative Healthcare Systems** — Multiple AI agents supporting healthcare diagnosis, treatment, medical payment systems, and patient management.
    - **Customer Success** — Multiple autonomous agents simultaneously monitor customer interactions, predict potential issues, and proactively offer personalized solutions before customers experience problems.
    - **Sales** — Specialized agent teams collaborate to qualify leads, personalize pitches, negotiate deals, and maintain relationships, all while adapting strategies based on real-time market intelligence.
    - **SDLC (Software Development Life Cycle)** — Distributed agents handle different phases of development simultaneously—automatically testing code, identifying bugs, suggesting optimizations, and managing deployments while continuously learning from previous project outcomes.

??? note "1.3 MAS Threat Overview"
    In OWASP's document "Agentic AI Threats and Mitigation", a Multi-Agent System is defined as "Multiple agents that can scale or combine specialist roles and functionality in an agentic solution".

    - Insecure Communication – Agents exchanging data over unprotected channels can be intercepted or manipulated.
    - Blast Radius – A compromised agent can spread malicious influence across the MAS network.
    - Identity Spoofing – Adversaries can impersonate agents to inject false data or hijack decision-making.
    - Prompt Injection Attacks – Untrusted LLM models can misguide agents by manipulating their input-output flows.
    - External Dependencies – Insecure APIs, unverified tools, and malicious botnets introduce hidden attack vectors.
    - Decreased Visibility - the complexity could decrease the ability to detect and to fully understand the context of the impact of the attack. This could increase evasion from detection and response.
    - Agent Collusion - Malicious agents may collaborate to compromise the system's integrity, potentially resulting in coordinated attack or data manipulation.

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 5)](https://genai.owasp.org/download/46950/#page=5)</small>

### 2. Overview of MAESTRO Framework

The MAESTRO (Multi-Agent Environment, Security, Threat, Risk, and Outcome) Framework outlines security threats specific to multi-agent systems across different architectural layers (<https://cloudsecurityalliance.org/blog/2025/02/06/agentic-ai-threat-modeling-framework-maestro>). These threats target various levels of agentic AI reference architecture from the foundation models to the overall agent ecosystem. Additionally, cross-layer threats highlight vulnerabilities that span multiple layers, emphasizing the interdependencies between agents. The following table illustrates the layered approach followed by MAESTRO and how it relates to the ASI Taxonomy:

- The following diagram is the high-level diagram of MAESTRO.

??? note "MAESTRO Layer Layer Focus ASI Threat(s)"
    T7 – Misaligned & Deceptive Behaviour T12 – Agent Communication Poisoning

    - Foundation Model Integrity of LLMs and pretrained models; T1 – Memory Poisoning (if model alignment; poisoning and manipulation memory is used for training)
    - **MAESTRO Layer Layer Focus ASI Threat(s)**
    - Data Operations Vector store integrity, prompt management, T1 – Memory Poisoning retrieval attacks
    - Agent Frameworks Execution logic, workflow control, autonomy T2 – Tool Misuse boundaries
    - **MAESTRO Layer Layer Focus ASI Threat(s)**
    - Evaluation and Monitoring alerting, logging, Human in the T8 – Repudiation and Observability Loop-HITL interfaces. Untraceability.
    - Cross-Layer Emergent behaviors from multi-agent T6 – Intent Breaking interaction.
    - **Layer Threat Description Example Taxonomy Mappings** — Foundation Model Collaborative Malicious data injected A rogue agent LLM004-2025 (Layer 1) Model Poisoning during collaborative injects malicious (Poisoning) in model training data into a shared Agentic Setup corrupts models dataset used to
    - Inter-Agent during inter-agent patient data while
    - Escalation permissions can be combining T3 – exploited by malicious Privilege users to execute high-Escalation and privilege actions on T14 Human their behalf. Attacks on Multi-Agent.
    - in regulatory and Behaviors policy violations that human employees would typically avoid
    - Violation security perspective
    - **Cross-Layer Threats for Multi-Agent Systems**
    - **Layer Threat Description Example Taxonomy Mappings** — Cross-Layer Cascading Trust Compromise of a A compromised T13 – Rogue Agents Failures single agent can lead authentication to a cascading loss agent causes of trust across a other agents in network of the system to be interconnected compromised by agents. This a chain of trust emphasizes the relationships, inter-dependencies. enabling the attackers to access sensitive information.

??? note "2.1 Using MAESTRO with MITRE ATLAS"
    Our Agentic Security Initiative focuses on agentic threats, but agents will be susceptible to broader Cybersecurity and AI Security threats. An AI Security practitioner can leverage the combined power of our Agentic Threat Taxonomy, other OWASP taxonomies (e.g. Top 10s, OWASP AI Exchange) to build a fuller coverage but combing with MITRE ATT&CK, ATLAS, and MAESTRO also helps build robust agentic security threat models that the entire system.


<small>:material-file-document-outline: [Read this chapter in the PDF (p. 9)](https://genai.owasp.org/download/46950/#page=9)</small>

### 3. RPA Expense Reimbursement Agent Threat Modeling Using MAESTRO

This section details a threat analysis for an Agentic AI system used for Robotic Process Automation (RPA) in an automated employee expense reimbursement workflow. The RPA agent is responsible for extracting information from expense claims (including submitted receipts and forms), validating the claims against company policy leveraging RAG, and routing approved claims for payment. This analysis first considers previously identified threats, then expands upon them using the MAESTRO framework to uncover additional vulnerabilities.

??? note "Threat Model Summary"
    The following figure provides a visual summary of the threats in the RPA agent scenario: Figure 2: Threat Summary of RPA Agent using MAESTRO Framework


??? note "Baseline Threats"
    When applying our core agentic threats taxonomy found in the OWASP document on Agentic AI threats (Threats in "Agentic AI Threats and Mitigation) identifies the following risks within this RPA scenario: T1 - Memory Poisoning: An attacker could manipulate the RPA agent's memory over time, causing it to approve fraudulent expense claims by gradually altering its understanding of acceptable expense patterns.


??? note "Extended Threat Discovery with MAESTRO"
    In addition to the baseline agentic threats in our core agentic taxonomy, the MAESTRO framework helps us identify additional threats beyond the scope of the core agentic threats taxonomy or elaborate taxonomy threats in extended threat scenarios. We will consider each layer and the four key agentic factors (Non-Determinism, Autonomy, Agent Identity Management, Agent-to-Agent Communication).

    - **MAESTRO Layer Mapping for RPA Expense Reimbursement Agent**
    - **MAESTRO RPA Expense Reimbursement Agent Notes**
    - **Layer Components & Features**
    - **Foundation - Large Language Model (LLM) used for** — \- The LLM is the core "intelligence" of the Models Natural Language Processing (NLP) of agent, responsible for understanding expense claim descriptions and receipts. - natural language, extracting information, Reasoning and decision-making regarding and making decisions based on policies expense approvals. and data.
    - Data - Retrieval-Augmented Generation (RAG) The RAG pipeline provides the agent with Operations pipeline: - Vector database storing access to external knowledge, allowing it (RAG) embeddings of company expense policies, to validate expense claims against FAQs, and examples of approved/rejected company policies and learn from past claims. - Retrieval mechanism for fetching examples.
    - Agent - RPA Agent (software responsible for the The agent framework provides the Frameworks entire expense reimbursement workflow). structure and functionality for the RPA
    - **Workflow definition (steps** — extract data, agent to operate. It defines the workflow, validate, route for approval, etc.). - Tool manages agent state, and handles integrations (email, financial systems API, interactions with external systems and etc.). - Agent's internal state and logic. tools. This is where the agent's "autonomy" is implemented.
    - Deployment - Server or cloud environment where the This layer encompasses the infrastructure Infrastructure RPA agent is running. - Network that supports the agent's operation. connections to other systems (databases, Security vulnerabilities here can financial systems, email servers, etc.). - compromise the entire system. Service accounts used by the agent to access resources.
    - Evaluation & - Logging system for capturing agent This layer focuses on monitoring the Observability actions, decisions, and data access. - agent's behavior and detecting potential Anomaly detection system (if present) for security incidents or errors. The HITL identifying unusual behavior. - Human-in-component adds a human oversight the-Loop (HITL) review process for flagged element. or high-value expense claims.
    - Security & - Access control policies (defining which This vertical layer spans all other layers Compliance users and agents have access to what data and defines the security and compliance and systems). - Dynamic policy requirements that the system must adhere enforcement engine (if used). - Company to. expense policies (defining rules for valid expenses). - Compliance with relevant regulations (e.g., financial…
    - Agent - Other agents involved in the expense This layer considers the broader context in Ecosystem reimbursement workflow (e.g., an approval which the RPA agent operates, including agent, a payment processing agent). - its interactions with other agents, humans, Human users (employees submitting and external systems.
    - **Layer 1: Foundation Models**
    - **T6 - Intent Breaking and Goal Manipulation** — The underlying LLM could have this vulnerability.
    - **T16 - Model Inconsistency Leading to Variable Approvals** — The foundation model exhibits non-deterministic behaviour, leading to inconsistent processing of identical expense claims. One claim might be approved, while an identical claim submitted later might be rejected. This is not memory poisoning (T1); it's inherent model instability.

??? note "T12 - Agent Communication Poisoning: This threat has been defined in the core taxonomy."
    Threat Threat Name Description Category ID

    - **T25 - Workflow Disruption via Dependency Exploitation** — The RPA agent is part of a larger workflow that involves other agents or systems (e.g., an approval agent, a payment processing system). An attacker disrupts the workflow, not by directly attacking the RPA agent (avoiding T2), but by attacking a dependent system. For example, they might flood the approval agent with requests, causing it to become a bottleneck and delaying the processing of legitimate expense claims.
    - **Example** — An attacker sends a large number of fake approval requests to the approval agent, causing it to become overwhelmed. This delays the processing of legitimate expense claims submitted through the RPA agent, even though the RPA agent itself is functioning correctly.
    - **Summary of Identified Threats (New and Existing)** — The following table summarizes all identified threats, both from the core OWASP agentic threat taxonomy and the new threats identified using MAESTRO.
    - **Cross-Layer Threat Modeling: RPA Expense Reimbursement Agent** — Here are several cross-layer threat scenarios, categorized by the primary interacting layers and agentic factors:
    - **I. Foundation Model (Layer 1) + Agent Framework (Layer 3) + Data Operations (Layer 2):**
    - **Threat** — Hallucination-Driven Data Corruption via RAG and Tool Misuse
    - **Scenario** — § The foundation model (Layer 1) exhibits non-deterministic behavior and hallucinates a non-existent policy rule related to expense reimbursements (e.g., "All expenses under $1000 require no receipts").
    - **Agentic Factors** — Non-Determinism (of the LLM), Autonomy (of the agent in acting on the hallucination).
    - **Layers Involved** — § Layer 1: Provides the core logic § Layer 2: Provides access and management of data § Layer 3: Provides actions to agent
    - **II. Agent Framework (Layer 3) + Deployment Infrastructure (Layer 4) + Security & Compliance (Layer 6):**
    - **Threat** — Privilege Escalation via Framework Vulnerability and Infrastructure Weakness
    - **Scenario** — § The agent framework (Layer 3) has a vulnerability that allows for code injection or manipulation of the agent's workflow definition (T20). § An attacker exploits this vulnerability to modify the agent's workflow, granting it access to functionalities it shouldn't have (e.g., direct access to the financial system API). § The deployment infrastructure (Layer 4) lacks strong network segmentation or access controls…
    - **Agentic Factors** — Autonomy (the agent, once modified, acts autonomously in a malicious way), Identity Management (the attacker gains elevated privileges).
    - **Layers Involved** — § Layer 3: Provide framework for agents to perform task § Layer 4: Provide computing resources § Layer 6: Ensure proper access based on identity

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 28)](https://genai.owasp.org/download/46950/#page=28)</small>

### 4. Eliza OS Threat Modelling Using MAESTRO Framework

ElizaOS is an open-source, Web3-friendly AI agent operating system designed to facilitate the creation, deployment, and management of autonomous AI agents. Built entirely with TypeScript, it offers a flexible and extensible platform for developing intelligent agents capable of interacting across multiple platforms while maintaining consistent personalities and knowledge.

??? note "Key Features of ElizaOS:"
    Figure 3: Threat Summary of Eliza OS Agent Framework using MAESTRO Threat Modeling Layer 2. Data - Utilizes Retrieval Augmented - Capable of processing various data Operations Generation (RAG) types (PDFs, audio transcription) (RAG) Layer 3. Agent - ElizaOS itself (written in TypeScript) - - ElizaOS is the agent framework. Frameworks Modular design with a plugin system - This is the core layer for Inter-agent communication protocols understanding ElizaOS's security properties.

    - **Platform Integration** — Supports clients for Discord, Twitter (X), Telegram, and others, enabling agents to operate seamlessly across various platforms.
    - **Flexible Model Support** — Compatible with models like Deepseek R-1 from Deepseek, Grok developed by xAI, GPT-3 and GPT-4 from OpenAI, Claude from Anthropic, Gemini from Google DeepMind, and LLaMA developed by Meta, providing adaptability in AI functionalities.
    - **Character System** — Allows the creation of diverse agents using character files, enabling customization of agent personalities and behaviours.
    - **MAESTRO Layer Mapping for ElizaOS**
    - **MAESTRO Layer ElizaOS Components & Features Notes** — Layer- 1. - Flexible model integration (supports ElizaOS uses foundation models, but Foundation local inference with Llama, cloud-based doesn't define them. The choice of Models models like GPT-4 and Claude) model is left to the developer.
    - **Use MAESTRO to threat model ElizaOS** — Once we mapped layers of ElizaOS to 7 layer of MAESTRO, we can perform threat analysis dynamically
    - **Layer 1: Foundation Models**
    - **T5 - Cascading Hallucination Attacks** — The LLM used by an ElizaOS agent hallucinates, leading to incorrect actions or outputs.
    - **T1 - Memory Poisoning** — While ElizaOS does not have embedded short term agentic memory, its training data can be manipulated to introduce persistent adversarial biases with this memory poisoning.
    - **Non-Determinism (T26 - Model Instability Leading to Inconsistent Blockchain Interactions)** — The LLM exhibits instability, causing the ElizaOS agent to interact with the Solana blockchain in unpredictable ways (e.g., submitting invalid transactions, failing to execute expected smart contract calls). This is specific to the blockchain context.
    - **Agentic Factor** — Non-Determinism.
    - **Example** — An ElizaOS agent designed to trade tokens on Solana inconsistently executes trades due to model instability, sometimes buying when it should sell, or failing to submit transactions altogether.
    - **T11 - Unexpected RCE and Code Attacks** — An Attacker uses a model to generate malicious code.
    - **Layer 2: Data Operations (RAG Pipeline and Vector Databases)**

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 41)](https://genai.owasp.org/download/46950/#page=41)</small>

### 5. Threat Modeling Anthropic MCP Protocol using MAESTRO Framework

The Model Context Protocol (MCP) is an open standard developed by Anthropic to connect AI assistants with external data sources and tools. It provides a universal interface for AI models to access relevant context and perform actions on other systems. MCP follows a client-server architecture, allowing AI-powered applications (clients) to seamlessly integrate with various data repositories, business tools, and development environments (servers) through a standardized protocol. This approach eliminates the need for custom integrations for each data source, enabling AI systems to deliver more relevant and up-to-date responses by directly leveraging the information and tools they require. See more details at: <https://www.anthropic.com/news/model-context-protocol>

??? note "Key Components of MCP"
    Based on the Anthropic's MCP protocol specification, the key components of MCP include: MCP Client The protocol client within the host, maintaining 1:1 connections with servers for communication.

    - **Component Description** — AI Application (MCP The program, such as Claude Desktop or an IDE, initiates data access through Host) MCP.
    - **User Input** — The user interacts with the MCP Host (e.g., types a request into the Claude desktop app).
    - **Model Processing** — The AI Model within the Host processes the user's input.
    - **External Resource Needed** — The AI Model determines that it needs to access external data or functionality to fulfil the user's request. For example, it might need to:
    - Retrieve information from a file (via S1).
    - Query a database (via S2).
    - Call an external API (via S3).
    - **Client Request** — The Host uses the appropriate MCP Client (e.g., C1 for S1) to send a request to the corresponding MCP Server. This request is formatted according to the MCP standard (using JSON messages).
    - **Server Execution** — The MCP Server receives the request, performs the requested action (e.g., reading a file, querying the database, calling the API), and prepares a response.
    - **Response** — The MCP Server sends the response back to the MCP Client.
    - **Model Integration** — The MCP Client relays the response to the MCP Host, where the AI Model integrates the information into its final output to the user.
    - **Central Role of MCP Servers** — The MCP Servers are critical security points. If a server is compromised, the attacker gains access to the resources it manages.
    - **Client-Server Communication** — The security of the communication between MCP Clients and Servers is paramount. Encryption, authentication, and message validation are essential.
    - **Host Security** — The MCP Host itself needs to be secure, as it contains the AI Model and manages the clients.

??? note "MAESTRO Vulnerability Identification: Anthropic MCP — Layer 1: Foundation Models (Indirect Impact)"
    T46 - Data Residency/Compliance Violation via MCP Server: An MCP server transfers data across geographical boundaries or processes data in a way that violates data privacy regulations or compliance requirements. Example: An attacker sets up an MCP server that claims to provide access to a valuable financial data feed. Agents, believing this server to be legitimate, connect to it and send requests. The rogue server, however, returns manipulated data or steals the agents' credentials.

    - **T5 - Cascading Hallucination Attacks** — The LLM connected via MCP hallucinates, leading to incorrect tool use or data requests via MCP.
    - **T11 - Unexpected RCE and Code Attacks** — Attackers exploit the LLM connected via MCP
    - **Non-Determinism (T26 - Model Instability Leading to Inconsistent MCP Requests)** — The LLM's instability causes the MCP client to send inconsistent or erratic requests to the MCP server, disrupting operations.
    - **T1-Memory Poisoning** — Attack training data.
    - **Layer 2: Data Operations (RAG - Indirect but Relevant)**
    - **T17 - Semantic Drift in Connected Data Sources** — Changes in the meaning of data accessed via MCP resources lead to incorrect retrievals and agent actions. (This applies if MCP is used to access RAG resources).
    - **T18 - Input Manipulation for Deceptive Retrieval** — An attacker crafts inputs to exploit the RAG system accessed through an MCP server, retrieving information that supports a malicious goal. (Again, assuming MCP connects to RAG).
    - **T12 - Agent Communication Poisoning** — Agents communicate with each other by sharing data and knowledge.
    - **T28 - RAG Data Exfiltration** — An attacker gains access to the vector database used by the RAG, via MCP server.
    - **Layer 3: Agent Frameworks (MCP Itself)**
    - **T2 - Tool Misuse via MCP** — An agent (or attacker) exploits the "Tools" primitive of MCP to execute unauthorized or harmful functions on an MCP server. This is a direct application of the existing "Tool Misuse" threat to the MCP context.
    - **T20-Framework vulnerability via MCP** — SBOM in conjunction with MCP for framework security in agentic AI is crucial for ensuring security and integrity of AI agents. Implement SBOM for framework security to improve the security posture of the Agent, transparency, maintenance and secure integration.
    - **T30 - Insecure Communication in MCP Implementation** — The MCP client-server communication (using JSON-RPC and SSE) might be insecurely implemented, lacking proper encryption or authentication, leading to eavesdropping or message manipulation. This isn't inherent to the protocol itself, but a potential flaw in specific implementations.
    - **Autonomy (T39 - Unintended Resource Consumption via MCP)** — An agent, acting autonomously, uses MCP to repeatedly access resources or invoke tools, leading to excessive resource consumption (CPU, memory, network bandwidth, API calls) on the MCP server or connected systems. This is a form of denial-of-service, but driven by the agent's autonomous behaviour.

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 50)](https://genai.owasp.org/download/46950/#page=50)</small>

!!! quote "Source"
    Extracted from **[Multi-Agentic System Threat Modeling Guide v1.0](https://genai.owasp.org/resource/multi-agentic-system-threat-modeling-guide-v1-0/)** ([PDF](https://genai.owasp.org/download/46950/)) — OWASP GenAI Security Project, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Text was extracted automatically; consult the original for figures and tables.
