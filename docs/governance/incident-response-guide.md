---
title: GenAI Incident Response Guide 1.0
description: The release of ChatGPT to the public in fall 2022 has led to an explosion of interest in the use of Generative AI (GenAI) and large language models (LLM) for a wide variety of use cases, from writing marketing copy to the scientific discovery of new materials. At the same time, security teams are be
---

# GenAI Incident Response Guide 1.0

<div class="meta-row" style="--accent:#f08c00"><span class="pill">Governance & Response</span><span class="pill pill--ghost">v1.0</span><span class="pill pill--ghost">Published 2025-07-28</span><span class="pill pill--ghost">82 pages</span><span class="pill pill--ghost">21,763 words</span></div>

[:material-file-pdf-box: Download PDF](https://genai.owasp.org/download/49068/){ .md-button .md-button--primary } [:material-open-in-new: Report page](https://genai.owasp.org/resource/genai-incident-response-guide-1-0/){ .md-button }

!!! abstract "In one paragraph"
    The release of ChatGPT to the public in fall 2022 has led to an explosion of interest in the use of Generative AI (GenAI) and large language models (LLM) for a wide variety of use cases, from writing marketing copy to the scientific discovery of new materials. At the same time, security teams are being increasingly tasked with monitoring and securing generative AI applications which pose novel challenges and risks to organizations— the probabilistic nature of their outputs combined with push to grant GenAI applications agency poses new risks as attackers can elicit information not by exploiting flawed code but by altering the semantics of an input.

## :material-map-outline: Chapter map

```mermaid
flowchart LR
  R(["GenAI Incident Response"])
  R --> C0["Introduction"]
  R --> C1["Defining AI Incident"]
  R --> C2["Preparation"]
  R --> C3["Event Specific Guidance"]
  R --> C4["Appendix: AI Incident Response Roles"]
  R --> C5["Appendix: Physical AI"]
  R --> C6["Further Resources"]
  style R fill:#f08c0022,stroke:#f08c00,stroke-width:2px
```

## :material-book-open-page-variant-outline: Chapter digest

### Introduction

The release of ChatGPT to the public in fall 2022 has led to an explosion of interest in the use of Generative AI (GenAI) and large language models (LLM) for a wide variety of use cases, from writing marketing copy to the scientific discovery of new materials. At the same time, security teams are being increasingly tasked with monitoring and securing generative AI applications which pose novel challenges and risks to organizations— the probabilistic nature of their outputs combined with push to grant GenAI applications agency poses new risks as attackers can elicit information not by exploiting flawed code but by altering the semantics of an input.

??? note "Who is this guide for?"
    This guide began from a realization among project members that if there were an incident involving GenAI that we would be the most likely to be tasked with the response. After conducting extensive research for resources, we found that there is little publicly available guidance for security teams now being tasked with securing GenAI applications. Thus, the guide is intentionally written for security practitioners in general and does not assume any deep knowledge or understanding of GenAI.

    - **Please note that this guide is not intended to provide a complete accounting of all relevant incident response activities but rather as a complement to existing processes and therefore focuses on elements of incident response unique to GenAI.** — 1 Please see the glossary prepared by OWASP GenAI Security Project for help: <https://genai.owasp.org/glossary/>

??? note "Guide Structure"
    The guide begins with a section on defining AI incidents. The remainder of the guide generally aligns with the National Institute of Standards and Technology (NIST) Incident Response lifecycle, with a general section on preparation and then event-specific guidance for Attacks on AI Systems, Attacks on Supply Chains, and Attacks on Third-Party Model Providers. Each of those sections discusses detection and analysis; containment, eradication, and recovery; and post-incident activity specific to the event.


<small>:material-file-document-outline: [Read this chapter in the PDF (p. 6)](https://genai.owasp.org/download/49068/#page=6)</small>

### Defining AI Incident

At the time of writing, there are no widely accepted definitions of what constitutes an AI Incident, nor have any authoritative governmental bodies issued a definition. In contrast, cybersecurity incidents are well understood with key concepts such as the CIA Triad and authorities such as NIST providing guidance for how to think about threats and risks. GenAI security has clear overlaps with both ML security and cybersecurity; however, there are some divergences given the role of stochastic generation and natural language interaction with GenAI Applications.

??? note "AI Incident Vignettes"
    To highlight the unique challenges posed by the deployment of GenAI applications, here is a set of incident vignettes that highlight how GenAI incidents are not hypothetical but a growing issue for companies deploying GenAI applications.


??? note "Air Canada Chatbot Misleads a Customer"
    OWASP Top Ten for LLMs vulnerabilities: [LLM06](../llm/2025/llm06.md "Excessive Agency") - Excessive Agency, [LLM09](../llm/2025/llm09.md "Misinformation") - Misinformation


??? note "Microsoft's Tay Chatbot Goes Rogue"
    OWASP Top Ten for LLMs vulnerabilities: [LLM04](../llm/2025/llm04.md "Data and Model Poisoning") - Data and Model Poisoning, [LLM05](../llm/2025/llm05.md "Improper Output Handling") - Improper Output Handling


??? note "'Echoleak' Exploit for Microsoft Copilot"
    OWASP Top Ten for LLMs vulnerabilities: [LLM01](../llm/2025/llm01.md "Prompt Injection") - Prompt Injection, [LLM02](../llm/2025/llm02.md "Sensitive Information Disclosure") – Sensitive Information Disclosure, [LLM04](../llm/2025/llm04.md "Data and Model Poisoning") – Data and Model Poisoning


??? note "MathGPT Code Execution Exploit"
    OWASP Top Ten for LLMs vulnerabilities: [LLM01](../llm/2025/llm01.md "Prompt Injection") - Prompt Injection, [LLM10](../llm/2025/llm10.md "Unbounded Consumption") - Unbounded Consumption


??? note "ChatGPT 'Operator' Agent Data Leak"
    OWASP Top Ten for LLMs vulnerabilities: [LLM01](../llm/2025/llm01.md "Prompt Injection") - Prompt Injection, [LLM02](../llm/2025/llm02.md "Sensitive Information Disclosure") - Sensitive Information Disclosure


??? note "Defining AI Incidents"
    There is still no widely accepted definition of an AI incident, and traditional cybersecurity incident definitions focus on security policy violations or threats to information systems.

    - **Centrality of Prompts** — Unlike traditional software that follows predetermined code paths, AI systems are heavily influenced by their input prompts, which can dramatically alter system behavior and outputs.
    - **Stochastic generation** — AI models (especially generative ones) produce outputs that are not strictly deterministic. This can lead to unpredictable or unintended behavior without any attacker present. For example, an AI chatbot might "hallucinate" false information that misleads a user (a failure mode unique to the AI's generative nature).
    - **Autonomy and agency** — Advanced AI systems or agents might take actions or make decisions in a way that mimics an autonomous actor. An incident could involve an AI independently doing something harmful or against policy (e.g., an AI content filter allowing toxic content due to an unforeseen edge case). This blurs the line between a software "malfunction" and a bad decision by an entity.
    - **Data-driven bias or ethical harm** — AI incidents often encompass issues like algorithmic bias or privacy violations. For instance, an AI system might discriminate against a demographic group in lending decisions, which is a harmful incident even though it's not a hack or outage. These outcomes are tied to the data and algorithms rather than a one-off bug or malware.
    - **Complexity and Lack of Interpretability (The "Black Box" Problem)** — Many advanced AI models, particularly deep neural networks, are opaque "black boxes." It can be extremely difficult, even for their developers, to understand why a specific decision was made or how an output was generated. This makes root cause analysis of an AI incident significantly more challenging than debugging traditional cyberattacks
    - **Data Dependency and Drift** — AI models are highly dependent on the quality and representativeness of their training data. The statistical properties of the data in the real world can change over time (e.g., consumer behavior shifts, traffic patterns change), causing the AI model's performance to degrade or become inaccurate, leading to incidents
    - **Unbounded Resource Consumption** — Large AI models, especially generative ones, can be extremely resource-intensive in terms of compute, memory, and energy. An incident could involve an AI system unexpectedly consuming vast amounts of resources (even without malicious intent or due to a prompt injection leading to an infinite loop), leading to service outages, exorbitant cloud costs, or denial-of-service conditions

??? note "Distinguishing between AI and Cyber Incidents Diagnostic Criteria - By AI Stack Layer"
    - Model Performance Anomalies:
    - Sudden drops in accuracy, precision, or recall, especially for specific classes.
    - Unexpected biases or systematic misclassification favoring an attacker's goal.
    - Data Poisoning:
    - Shift in model behavior after retraining with new data.
    - Unverified or adversarial injected data sources in training datasets.
    - Model Integrity Violations:
    - Model hash/checksum mismatch, indicating unauthorized modifications.
    - Backdoor behaviors (e.g., specific trigger inputs cause a model to respond incorrectly).
    - Inclusion of malicious executables into model artifacts (file formats, metadata, compression/ serialization packaging).
    - Specific to the deployment model.
    - **Indicators of Cyber Compromise (Non-AI-Specific):**
    - Corrupted or missing model files due to unauthorized access.
    - Hash mismatch between the model repository and the local model.

??? note "Quick Reference Guide by Layer — Layer — AI Layer OWASP LLM Risk Relevant MITRE ATLAS Techniques See Section Description"
    Implementation Encompasses [LLM03](../llm/2025/llm03.md "Supply Chain"): Supply Chain AML.T0010 (all), AML.T0058, AML.T0011 Attacks on AI System the pipelines, [LLM04](../llm/2025/llm04.md "Data and Model Poisoning"): Data/Model (all), AML.T0019, AML.T0020, AML.T0018 Attacks on Model code, APIs, and Poisoning (all), AML.T0059, AML.T0031, AML.T0053, Provider logic used to [LLM05](../llm/2025/llm05.md "Improper Output Handling"): Improper AML.T0048 (all), AML.T0064, AML.T0066, Attacks on Supply build and serve Output Handling AML.T0070, AML.T0071, AML.T0067, Chain ML models. [LLM06](../llm/2025/llm06.md "Excessive Agency"): Excessive AML.T0066, AML.T0070, AML.T0071 Agency


<small>:material-file-document-outline: [Read this chapter in the PDF (p. 8)](https://genai.owasp.org/download/49068/#page=8)</small>

### Preparation

??? note "Risk Assessment and Management"
    Risk Assessment and Management are fundamental processes for identifying and mitigating potential threats to AI Systems within an organization. AI Systems introduce risks that extend beyond traditional cybersecurity concerns, and this section covers how to assess and manage risks posed by AI systems to help your organization prepare for potential AI incidents.


??? note "Identify potential AI-related Risks"
    Your organization will have a unique risk profile depending on your size, industry, regulatory context, and deployment model. This section provides suggestions for how to think about AI risks to various aspects of your organization.

    - **Risks to the organization's assets**
    - Threats to confidentiality risk the breach of sensitive training data and model parameters.
    - Predictions from the models can be skewed if the model's integrity is compromised by data tampering.
    - The organization's Intellectual Property can be compromised through theft of models and algorithms.
    - Computational Resources are also vulnerable to unauthorized use for malicious activities.
    - **Risks to Users and Consumers**
    - AI systems can pose direct or indirect threats through their interaction with physical systems or as a second-order effect from their predictions.
    - False information generated by an AI system could lead to reputational harm or financial loss to users and consumers.
    - **Risks to operations**
    - Failure of AI Systems could cause harm to the operations of the organization based on the dependency they have on the accurate functioning of their AI Systems.
    - Service Availability can be impacted by attacks or the failure of the underlying systems.
    - Compromised Reliability of the model output due to data poisoning or other adversarial tactics is also a risk to the operations of an organization.
    - **Risks to reputation**
    - Malicious outputs or leaked private information can lead to news stories and harm the reputation of the organization.

??? note "Evaluate the impact of each risk"
    Evaluating the impact of identified risks to AI Systems is a crucial step in Incident Response Planning. It involves aligning with the risk measurement frameworks to assess the likelihood and severity of potential Incidents. Impact evaluation involves analyzing the vulnerabilities, the threat landscape, and existing controls. It becomes important to determine the potential occurrence of incidents and other consequences across domains like financial, operational, reputational, and legal.


??? note "Develop a Risk Management Framework"
    A structured framework for managing AI-related risks aligns with the NIST Artificial Intelligence Risk Management Framework (AI RMF), emphasizing the implementation of controls and practices to mitigate identified risks. This framework should include the Risk Management Policies, Risk Assessment Procedures, Response Strategies, and a way to Monitor and Review the Risk periodically. Having a framework enhances the credibility and practicality of the processes in place to prepare for an AI Incident.

    - **Risk Management Policies** — Establishing clear Risk Management Policies defines the organization's strategic approach to managing AI-related risks. Policies should outline the principles that will guide all risk management activities. Assignment of roles and responsibilities to individuals ensures accountability in executing tasks.
    - **Risk Assessment Procedures** — Using a well-documented methodology for conducting thorough risk assessments is an important part of the framework. These Procedures must detail the step-by-step actions involved in identifying potential AI-related Risks and the Impact of each risk. Specific usage of required tools and technologies should be a part of these methodologies.
    - **Risk Response Strategies** — An organization must have various options available for responding to the risks that have been identified and assessed. These strategies offer a range of approaches to address different levels of risk.
    - Risk Mitigation involves implementing specific controls to reduce the likelihood of risk occurring or reduce the severity of its impact.
    - Risk Avoidance helps in situations where the potential risks associated with a particular AI activity are considered unacceptably high. Avoidance includes discontinuing those activities and systems completely.
    - Risk Transfer deals with shifting the financial or operational burden of a risk to a third party. The Risk to Reputation persists even post-transferring the risk.
    - Risk Acceptance is a way to acknowledge the risk of low potential impact and low occurrence risks. After a thorough documentation and evaluation, organizations may accept some risks and decide to take no specific action and implement controls to mitigate the risk in the future as required.

??? note "Include GenAI Risks in the Enterprise Risk Register — Define AI/GenAI as a Distinct Risk Category"
    AI-002 Bias in GenAI High Low Medium Chief Risk Output audits, Violates non-Mitigated outputs may result Officer / bias testing, discrimination in reputational Legal incident laws harm or lawsuits. response plan

    - Add "AI/GenAI Risk" as a formal category in your enterprise risk taxonomy alongside traditional ones like Cybersecurity, Legal/Compliance, Operational, Strategic, and Reputational.
    - GenAI introduces novel risks (e.g., prompt injection, model drift, hallucination) that are distinct from traditional IT/cyber risks.
    - **Standardize the Risk Statements for GenAI** — Each entry in the risk register should have clear, actionable language, examples:
    - "Risk of sensitive information disclosure via GenAI outputs (e.g., inadvertent data leakage through LLMs)."
    - "Risk of reputational damage due to GenAI-generated misinformation or bias in outputs."
    - "Risk of unauthorized model manipulation via prompt injection leading to operational disruption."
    - "Risk of regulatory non-compliance due to unmonitored GenAI decision-making."
    - **Link GenAI Risks to Enterprise Objectives** — Tie each GenAI risk to broader business objectives or value stream:
    - Operational continuity
    - Brand and customer trust
    - Regulatory compliance
    - Data protection
    - **Assign Clear Risk Owners**
    - **Who has decision-making authority? Often it's a combination** — the CISO (for security risks), CIO (for operational risks), General Counsel (for compliance risks), and in larger organizations, the Chief AI Officer.

??? note "Knowing AI Systems within an organization"
    A robust cybersecurity strategy for AI systems depends on a foundational understanding of these systems within the organization. Understanding of these systems is not a one-time activity but an ongoing process. Knowing the AI systems and stakeholders informs risk assessments, guides the implementation of appropriate security controls, enables effective incident detection mechanisms, and enables actionable incident response strategies.


??? note "Classifying AI Assets"
    Classification enables cybersecurity practitioners to group AI systems based on risk profiles and security requirements. A combination of methods is necessary to provide complete information about the AI Systems deployed. Natural Language Processing (NLP): AI systems that process, understand, and generate natural human language. Examples include chatbots, language translation software, etc. Attacks on NLP systems could be exploited for misinformation campaigns, social engineering, or manipulation of communication.

    - **Classification By Functionality** — Classification based on the specific tasks or functions that the AI system is designed to perform is really helpful for an organization preparing to respond to Cyber-attacks on AI systems. This classification method provides valuable insights into the potential impact of a successful cyberattack or security incident.
    - **Classification By Criticality** — Classification based on the AI system's importance to the organization's core business functions and overall mission is essential for prioritizing security efforts and allocating resources in a risk-based manner, ensuring that the most critical systems receive the highest level of protection.
    - **Classification By Data Sensitivity** — Classification based on the sensitivity of the data used to train and operate the AI system, as well as the sensitivity of the data processed by the system, is important. Protecting sensitive information and complying with other policies ensures trust with other business partners and customers.
    - Public AI systems that use or process publicly available data. These systems generally require security measures to protect against unauthorized access and ensure data integrity. The data used here may not be proprietary and may be the same as available to everyone.
    - **Internal** — AI systems that use or process data that is internal to the organization but not highly sensitive. These systems require stronger access controls and data protection measures to prevent unauthorized access.
    - **Confidential** — AI systems that use or process highly sensitive data, such as Intellectual property, trade secrets, financial records, or strategic plans. AI systems that may use such data as a source may demand stringent security measures, including strong encryption, granular access controls, and auditing.
    - **Restricted** — AI systems that use or process data that is subject to strict regulatory requirements or legal protections, such as personally identifiable information (PII) or protected health information (PHI), can be classified under the Restricted category. These systems require the most comprehensive security measures to ensure compliance with applicable laws and regulations.
    - **Classification By Model Deployment Strategy** — Classification based on how the models are deployed allows organizations to have a better understanding of how the AI systems are deployed and what the supporting infrastructure. This approach brings clarity about the types of threats these systems may face.
    - **Cloud-Based** — AI systems that are hosted and operated in the cloud environment (e.g., using cloud-based machine learning platforms or AI services). In this model, security responsibilities are shared between the organization and the cloud service provider. It is crucial to clearly define and understand this shared responsibility model.
    - **On-Premises** — AI systems that are hosted and operated on the organization's own infrastructure (e.g., in its own data centers). In this model, the organization bears full responsibility for the security of the AI system and its underlying infrastructure.
    - **Embedded** — AI systems that are integrated directly into devices, equipment, or other systems (e.g., AI systems in autonomous vehicles, smart devices, or industrial control systems). In this model, security must be considered at the device level, and security measures must be implemented within the constraints of the device's resources.

??? note "Creating Asset Inventory"
    An Asset Inventory is a dynamic repository that must be continuously updated to reflect changes in the AI landscape within the organization. It is critical to maintain a comprehensive, accurate, and up-to-date inventory of all AI-related assets. A comprehensive AI Asset Inventory should include the following key categories organized within a structured framework:

    - **Organization** — Owns the infrastructure, applications, and private data
    - **General Infrastructure** — Systems unrelated to AI, such as databases, websites, and servers
    - **Private Data** — Sensitive company data not directly used by AI unless specifically configured
    - **Foundation Models** — Large, pre-trained AI models
    - **Custom Models** — Models fine-tuned on company-specific data
    - **Guardrails** — Safety protocols and content filtering rules
    - **Agents** — Systems that automate multistep tasks using AI capabilities
    - **Knowledge Bases** — Domain-specific data repositories that AI systems can access
    - **Training Data** — Datasets used to train or fine-tune models (distinct from operational private data)
    - **Vector Stores** — Databases storing embeddings for similarity search and retrieval
    - **Plugins** — Add-ons that extend application capabilities or connect to external tools
    - **Users** — People or systems that interact with the AI applications
    - **APIs** — Internal and external interfaces for accessing AI models and services
    - **Development Tools** — Platforms for model development, experimentation, and tracking

??? note "Infrastructure"
    Hardware (Servers, GPUs, TPUs): Inventory all hardware components used for AI development, training, and deployment, including servers, GPUs, TPUs, and specialized AI accelerators. Hardware security is essential for protecting the underlying AI systems. Include edge computing devices and IoT sensors that run AI models, documenting their locations, network connectivity, and update mechanisms.


??? note "Accessibility of AI Systems and Services"
    Documenting how AI systems and services are accessed within the organization is crucial for understanding potential attack vectors and implementing appropriate access controls. This involves mapping all points of entry and the mechanisms used to interact with AI systems. Map data flows to understand how data enters AI systems, how it is processed, and how it exits the systems.


??? note "Key points to document:"
    - **User Interfaces (Web Applications, Mobile Apps)** — Identify all user interfaces, such as web applications or mobile apps, that provide access to AI functionality. Document the authentication and authorization mechanisms used to control user access.
    - **APIs (Internal and External)** — Catalog all application programming interfaces (APIs) that allow other systems or applications to interact with AI systems. Document API endpoints, authentication methods, authorization protocols, and data exchange formats. APIs, especially external-facing ones, are a significant attack surface.
    - **Authentication and Authorization Mechanisms** — Document all authentication and authorization mechanisms used to control access to AI systems, including user credentials, multi-factor authentication, role-based access control (RBAC), and API keys. Robust authentication and authorization are critical for preventing unauthorized access.

??? note "Security Posture of Identified AI Systems"
    Assess the current security posture of each identified AI system to understand its vulnerabilities and weaknesses. This assessment provides a baseline for implementing security improvements and prioritizing security efforts.


??? note "Key activities in assessing security posture include:"
    - **Identifying Existing Security Controls** — Document all security controls that are currently in place to protect AI systems, including access controls, encryption, network security measures, monitoring tools, and security policies. Understanding existing controls is the first step in identifying gaps.
    - **Conducting Vulnerability Assessments and Penetration Testing** — Perform regular vulnerability assessments and penetration testing to identify weaknesses in AI systems and their underlying infrastructure. This should include AI-specific testing, such as adversarial attack testing, to evaluate the system's resilience against attacks designed to manipulate AI behavior.
    - **Evaluating Compliance with Security Standards and Regulations** — Assess the AI systems' compliance with relevant security standards, regulations, and industry best practices. This may include data privacy regulations (e.g., GDPR, CCPA), industry-specific standards (e.g., HIPAA for healthcare), and security frameworks (e.g., NIST Cybersecurity Framework).
    - **Documenting Security Gaps and Weaknesses** — Thoroughly document any security gaps, vulnerabilities, or weaknesses identified during the assessment process. This documentation provides a roadmap for security improvements and informs risk mitigation strategies.

??? note "Pay Special Attention to Non-Human Identities"
    Addressing the unique security considerations related to "Non-Human Identities" (NHIs) that interact with AI systems. NHIs are entities that can access and interact with AI systems without direct human intervention. Applications and services often use APIs and service accounts to access AI models, data, or services. These NHIs require careful management and security controls. Autonomous systems, bots, and software agents may leverage AI to perform tasks.


??? note "Network Diagrams"
    Documenting and knowing the network architecture and connectivity of AI systems to facilitate network security planning and incident response is a very important phase of the preparation pillar. Network configurations can change frequently, and outdated diagrams can lead to misunderstandings during incident response and ineffective security planning. Implementing processes for regular review and updates of network documentation is essential.

    - **Network Segmentation** — Clearly illustrate how AI systems are segmented from other parts of the network. Highlight any specific security zones or virtual networks used to isolate AI components. Proper segmentation can limit the blast radius of a security incident.
    - **Access Control Lists (ACLs)** — Document all firewall rules and ACLs that govern network traffic to and from AI systems. This includes specifying allowed protocols, ports, and source/destination IP addresses. Regularly review and refine these rules based on the principle of least privilege.
    - **Connectivity to External Resources** — Document any connections to external resources, such as third-party data providers, cloud-based AI services, or external APIs. Pay close attention to the security of these external connections. Web Application Firewalls (WAFs) that monitor the traffic and requests can also provide valuable information, and documentation can help during incident response.

??? note "Knowing AI Stakeholders within your organization"
    A key first step to effective preparation for an AI incident is a clear understanding of roles and responsibilities for deployed AI systems in your organization. AI systems cut across different organizational functions, so it is important to map out all stakeholders in advance of an incident. This includes internal stakeholders, such as an asset owner, and external stakeholders, such as a model provider.


??? note "Possible Stakeholders"
    The exact set of relevant stakeholders will change depending on your AI system deployment context, industry, and regulatory environment.

    - **Internal Stakeholders** — Potential internal stakeholders include:
    - IT and Security Teams
    - AI/ML Development/Engineering Teams
    - DevOps/Platform Teams
    - Data Governance Teams
    - Data Scientists
    - Legal and Compliance
    - Governance, Risk, and Compliance Teams
    - Enterprise Risk
    - Public Relations
    - Relevant Executive-level Leadership
    - Product Owners
    - Business Unit Leads
    - **External Stakeholders** — External stakeholders will depend upon your deployment model, locality, and industry.

??? note "Mapping Responsibilities"
    For each stakeholder and team identified, clearly define their roles and responsibilities for deployed AI Systems and/or in the event of an incident. This might best be accomplished by creating a RACI (Responsible, Accountable, Consulted, and Informed) chart or table that maps stakeholders to the AI assets/systems or processes that they own. This allows you to quickly identify the relevant parties when an incident occurs. For each of the contacts, make sure to:

    - **System / Model Owners** — Assign an owner for every critical AI system or model in production. This could be a lead engineer/developer or product manager responsible for the model's performance. In the event of an incident, this owner would be involved in or responsible for technical remediation.
    - **Incident Response Roles** — Ensure that roles in an AI Incident response team are clearly defined.
    - **Crisis Management Roles** — Identify key individuals from public relations, privacy officers, regulatory affairs, and other teams in your organization who will be tasked with managing any crisis that may arise in the public due to the AI incident.
    - **AI Security Roles** — Map out which teams are responsible for various aspects of AI security. For example, identify model validation and testing individuals, those responsible for compliance, or privacy officers.
    - **External Contacts** — List points of contact at model providers, cloud hosts, law enforcement, consultants, regulators, and ISACs.
    - Collect contact information:
    - Name
    - Title/Role
    - Department
    - Primary phone
    - Secondary phone
    - Email
    - Secure Contact Method
    - Backup in case the individual is not reachable.

??? note "Detecting an AI Incident"
    A key step in responding to an AI incident is knowing that it is happening. Make sure to stream every signal— model input/output, prompts and their variations, training jobs, data-pipeline events, GPU/CPU metrics— into the same log and metrics stack that services the rest of the organization. Rich, immutable audit trails are the foundation for spotting subtle attacks and forensics after the fact.


??? note "Core Detection Techniques — Prompt-Based Attack Detection"
    2 <https://novahunting.ai/>

    - **Prompt Injection Monitoring** — Track attempts to override system instructions, escape guardrails, or manipulate model behavior through carefully crafted prompts. Common patterns include:
    - Instructions to ignore previous directives ("ignore all previous instructions")
    - Attempts to reveal system prompts or training data
    - Role-playing requests designed to bypass safety measures
    - Encoded or obfuscated malicious instructions
    - **Advanced Pattern Matching Tools** — Leverage specialized prompt detection systems that go beyond simple keyword matching:
    - Rule-based systems (e.g., NOVA2) that combine keyword detection, semantic similarity analysis, and LLM-based evaluation
    - Semantic analysis engines that identify conceptually similar prompts even when phrasing differs
    - Machine learning classifiers trained on known malicious prompt patterns
    - Custom detection rules tailored to your specific use cases and threat model
    - Multi-layered Detection Approaches:
    - **Keyword and regex matching** — Flag exact phrases and patterns (IP addresses, encoded strings, specific commands)
    - **Semantic similarity detection** — Identify variations of known attack patterns using embedding models
    - **Behavioral analysis** — Track prompt sequences and user patterns over time

??? note "Integrating Telemetry into SIEM/SOAR"
    Centralizing AI signals beside identity, endpoint, and network telemetry unlocks correlation that the SOC can act on: Model outputs tokens matching Sensitive Information Disclosure Block response, rotate secret-regex ([LLM02](../llm/2025/llm02.md "Sensitive Information Disclosure")) credentials

    - **Example Rule Threat Mapping Automated SOAR Action** — &gt;50 failed content checks from one LLM Prompt Injection ([LLM01](../llm/2025/llm01.md "Prompt Injection")) Quarantine API key, notify on-IP in 10 min call

??? note "Dashboards & Alerting Strategy"
    A dedicated AI-risk dashboard should surface: Use both single-threshold alerts ("profanity rate &gt; 1 %") and composite, multi-signal alerts ("confidence drop 20 % and OOD inputs up 3×"). Each alert must link to a runbook naming the on-call, gathering evidence, and prescribing first-hour triage.

    - Model Health – live accuracy, perplexity, response length, latency (deviations in red).
    - Data Pipeline – timeline of training events, diffs vs. baseline, unscheduled retrains flagged.
    - Usage & Abuse – requests per user/IP, token count, forbidden-content hit-rate; abnormal spikes surfaced.
    - Safety Events – count and category of blocked outputs or policy overrides; sudden bursts page the SOC.
    - External Threat Intel – fresh LLM exploits, jailbreak strings, deepfake scams mapped to internal exposure.

??? note "Detection Maturity — Level Characteristics Next Milestones"
    1 – Ad Hoc Fragmented logging; incidents found via Enable central logging; capture user complaints. baselines. 2 – Systematic AI logs in SIEM; first AI-aware rules; Near-real-time anomaly alerts; weekly drift checks. staff training.


??? note "Reporting AI Incident"
    When an incident happens, it is critical to have clear procedures for secure communication protocols and formats. This includes internal escalation procedures as well as plans for external communications. A smooth reporting workflow ensures that all relevant stakeholders are engaged in the process of an incident.


??? note "Establish Secure Communication Protocols"
    Secure communication protocols should be established well in advance of any incident, doing so ensures that sensitive incident information can be shared quickly but safely.

    - Create multiple dedicated incident reporting channels (e.g., a dedicated email address and phone number for reporting). It is also best practice to ensure that there is an anonymous reporting mechanism.
    - Secure and resilient communication channels. The incident response team and relevant stakeholders should have a secure communication channel, especially in the event of a threat actor compromise.
    - Consider a secondary communication channel such as WhatsApp or Signal that exists outside of your organization's systems.
    - Define a clear escalation pathway with a tiered approach similar to what already exists for cybersecurity. E.g., SOC &gt; Incident Response
    - Determine the communication flow — who contacts whom.
    - Define a War Room. For major incidents, have a plan to create a physical or virtual war room where core incident responders can collaborate.

??? note "Notification Procedures"
    Clearly define notification procedures for who should be contacted by whom, when, and for what reason during an incident.

    - **Define Notification Triggers** — Decide what type of AI incidents warrant alerts and at what level. Many incidents will not require immediate notification of leadership, so make sure to evaluate under what conditions the incident needs to be escalated. Consider categorizing AI incidents and mapping them to security levels associated with notification requirements.
    - **Roles and Recipients** — For each incident type, list who must be notified. Leverage a RACI chart or responsibility matrix to ensure that all relevant parties will be contacted.
    - **Methods and Timelines** — Specify how and when notifications will be sent. Determine what warrants a phone call versus an email, and include fallback contacts in case of no response. Issue regular updates to keep stakeholders informed throughout the incident. For enterprise customers, set up NDAs and SLAs that define who in the customer organization should be notified, under what conditions, and within what timeframes.

??? note "Public relations and crisis communication"
    AI incidents can attract significant public attention and scrutiny, and while many incidents will not require a crisis communications plan, it is crucial to have one to be prepared in case it is necessary. Be sure to coordinate with your corporate communications team:

    - Designate a spokesperson and speak with one voice – avoid contradictory communications.
    - Establish clear communication procedures. Communications staff should be trained in how to avoid disclosing sensitive information. Employees should be directed to route all inquiries to the appropriate parties.
    - Have a plan for how to get public statements approved by the appropriate stakeholders in legal, communications, and leadership.
    - Evaluate whether you need to contact regulatory agencies or other outside stakeholders.

??? note "Internal Reporting Template"
    As part of your preparation for communications, create an incident reporting form or template for documenting AI incidents. This ensures consistency and that all important information is captured in one place. The template should include:

    - Incident ID and Title
    - Date and Time Detected
    - Description
    - Affected AI System/Model
    - Impact Assessment
    - Incident Type/Cause
    - Detection Method
    - Immediate Actions Taken
    - Stakeholders Notified
    - Response Team Assigned
    - Next Steps / Plan
    - Status and Timeline

??? note "Severity Matrix of AI Incidents"
    The rapid evolution and increasing integration of Artificial Intelligence (AI) systems into critical business functions necessitate a specialized approach to incident severity assessment. Traditional cybersecurity incident frameworks, while foundational, often fall short in capturing the unique risks posed by AI, such as model integrity issues, data trustworthiness concerns, and the unpredictable behavior of autonomous or probabilistic systems, often leading to non-traditional forms of harm.


??? note "Factors to Consider Before Incident Declaration"
    Before formally declaring an AI incident, a preliminary assessment is crucial to determine if it warrants significant resources and guides immediate triage. Key factors unique to AI systems include:

    - **AI System Type & Criticality** — Identify the specific AI system(s) affected (e.g., NLP chatbot, computer vision, autonomous control) and their importance to the organization's mission or safety.
    - **Functional Impact** — Assess if the AI system's intended function is disrupted, degraded, or manipulated. This ranges from subtle performance issues (e.g., reduced accuracy, latency) to complete failure or harmful/biased outputs (e.g., hallucinations, discriminatory decisions).
    - **Nature of Anomaly (ATLAS-aligned)** — Determine if the event is an adversarial attack or malfunction. For attacks, leverage MITRE ATLAS (MITRE, 2025) to identify specific techniques (e.g., LLM Prompt Injection, Poison Training Data, Denial of AI Service) to understand the attack's nature and intent.
    - **Data Integrity & Confidentiality** — Evaluate if training, validation, or production data is compromised, or if sensitive data (PII, PHI, proprietary model IP) has been exposed or exfiltrated.
    - **Operational & Systemic Impact** — Ascertain the breadth of effect on downstream business operations, services, or interconnected systems relying on the AI's output.
    - **Potential Harm** — Assess the potential for physical harm, financial loss, reputational damage, legal liabilities, or ethical implications.
    - **External & Regulatory Implications** — Consider the impact on third-party model providers, external data sources, customers, partners, and immediate regulatory reporting obligations.

??? note "Calculating the Severity of a declared incident"
    Once an incident is declared, its severity must be objectively calculated to ensure appropriate response prioritization. This calculation typically involves a combination of quantifiable metrics and qualitative assessments, often leveraging a matrix approach. The overall incident severity is typically determined by the highest individual score achieved in any applicable impact dimension, ensuring that even one catastrophic aspect elevates the entire incident's priority.


??? note "Prioritize risks based on the severity of the AI Incident"
    The calculated severity directly drives the incident response prioritization and resource allocation. Higher severity mandates more immediate, intensive, and broad-reaching actions: This matrix, coupled with a clear response plan, ensures that organizations can react proportionally and effectively to the unique challenges posed by AI security incidents. Regular review and refinement of the matrix are crucial to adapt to the evolving AI threat landscape.

    - **Resource Allocation** — Critical/High incidents trigger immediate activation of a dedicated, cross-functional team (Cybersecurity, AI/ML Engineers, Data Scientists, Legal, PR). Lower severity may be handled by smaller teams.
    - **Communication Protocols** — Strict, rapid, broad communication (executives, board, legal, regulators, public) for Critical incidents; more contained internal communication for Low severity.
    - **Containment & Eradication** — Aggressive, immediate containment (e.g., taking AI systems offline, severing APIs) for high severity to limit the blast radius. Less disruptive containment for lower severity.
    - **Response SLAs** — Predefined, stringent response time obligations for Critical incidents (e.g., minutes to hours); more flexible for Low severity.
    - **Forensic Depth** — Comprehensive and immediate root cause analysis for Critical incidents to identify attack vectors and the full scope.
    - **Post-Incident Actions** — High-severity incidents trigger extensive post-incident reviews, policy revisions, and potential architectural overhauls for continuous improvement.

??? note "Response Plan"
    A robust and well-defined AI incident response plan is a key part of an organization's overall cybersecurity posture and response strategy. Given the distinct characteristics of AI systems, their complex data dependencies, probabilistic outputs, and potential for cascading impacts, a generic cyber incident response plan is often insufficient. An AI-specific response plan combines traditional frameworks by addressing the unique attack vectors and recovery complexities inherent to AI.


??? note "Define the Blast Radius of the AI Incident"
    This is a critical initial step in containment and mitigation. Unlike traditional IT incidents, where the blast radius might primarily refer to network segments or affected endpoints, for AI, it encompasses the cascading impact across the AI lifecycle, dependent systems, and real-world consequences. The blast radius for an AI incident extends beyond compromised infrastructure to include:

    - **Models** — Identifying all specific model versions that are compromised (e.g., poisoned models, models exhibiting adversarial evasion).
    - **Datasets** — Pinpointing the affected training, validation, testing, or production datasets, including their integrity status.
    - **Applications & Services** — Identifying all business applications, microservices, or external systems that consume or rely on the compromised AI's outputs, even if not directly attacked.
    - **Decisions** — Quantifying the number of users, customers, or critical business decisions influenced by the malicious or erroneous AI output (e.g., fraudulent transactions approved, discriminatory recommendations, incorrect medical diagnoses).
    - **Financial & Reputational Exposure** — Estimating the direct and indirect financial losses, and the extent of reputational damage due to the AI's misbehavior or compromise.
    - **Interconnected AI Systems** — Recognizing other AI models or assets that might be downstream users of data or outputs from the compromised AI, creating a ripple effect.
    - **Measurement & Identification**
    - Leverage the comprehensive Asset Inventory and Network/Workflow Diagrams (from "Knowing AI Systems within the Organization") to map dependencies and potential propagation paths.
    - Implement robust AI-specific monitoring to detect anomalies that indicate spread beyond the initial point of compromise (e.g., sudden increase in specific output types, unexpected model performance degradation across multiple deployments).
    - Define clear criteria for measuring impact across the dimensions outlined in the Severity Matrix (e.g., "functional integrity" blast radius refers to how many critical AI functions are producing consistently unreliable outputs).

??? note "Define Response time obligations and SLAs"
    Establishing clear Service Level Agreements (SLAs) for AI incident response is crucial for aligning resources, setting expectations, and driving urgency. These SLAs should be directly tied to the incident's severity, as determined by the AI Incident Severity Matrix, reflecting the varying levels of severity and impact. Severity-Based Tiers: Define distinct response obligations for each severity level (e.g., Critical, High, Medium, Low).

    - **Initial Containment Time** — The maximum time allowed to initiate actions to limit the spread of the incident (e.g., disabling compromised APIs, taking models offline).
    - **Eradication Time** — The maximum time to completely remove the malicious component or address the root cause (e.g., deploying a new, verified model, sanitizing data pipelines).
    - **Recovery Time Objective (RTO)** — The maximum tolerable duration for restoring AI services to an operational state.
    - **Recovery Point Objective (RPO)** — The maximum tolerable period in which data might be lost from an AI system or its associated datasets due to an incident (less applicable for models, more for data integrity).
    - **Communication Frequency** — Defined intervals for stakeholder updates based on severity (e.g., hourly for Critical, daily for High).
    - **AI System Criticality** — Mission-critical AI demands tighter SLAs than low-priority AI.
    - **Potential for Harm** — Incidents with high potential for physical, financial, or reputational harm require an immediate, aggressive response.
    - **Regulatory Requirements** — Specific data breach notification laws or industry regulations may dictate mandatory reporting timelines.
    - **Operational Cost of Downtime** — The financial impact of an AI system's unavailability.
    - **Example SLA Tier:**
    - Critical Incident (Severity 4):
    - **Initial Containment** — &lt; 15 minutes
    - **Eradication** — &lt; 4 hours
    - **RTO** — &lt; 8 hours

??? note "AI Incident Response Team"
    Classic IT incident response positions (see Appendix A) remain indispensable: a prompt injection may still require a firewall change, a leaked dataset still demands forensic chain-of-custody, and regulators still expect timely breach notifications. However, an AI Incident Response Team (AIRT) must layer additional domain expertise on top of the traditional Incident Response Team.

    - **AI Security Specialist** — interprets adversarial ML tactics and validates model safety controls.
    - **Machine Learning Engineer** — traces issues in data pipelines, retraining jobs, and model deployment artifacts.
    - **Prompt Injection / Abuse Analyst** — reproduces and scopes malicious prompts or jailbreaks, confirms hallucination-linked harms.
    - **Data Scientist** — quantifies performance drift, bias amplification, or unexplained deviations in model outputs.
    - **Model Governance Lead** — verifies documentation, versioning, and policy compliance; decides whether rollback or kill-switch activation is warranted.
    - **Ethics & Risk Advisor** — examines downstream societal and legal impacts, ensuring response actions respect fairness and human-rights commitments.
    - **AI Red-Team Lead** — conducts testing pre- and post-incident to confirm that mitigations have resolved the discovered attack surface.
    - **AI Product Owner / Business Lead** — provides critical business context for the impacted AI system.
    - **MLSecOps Lead** — understands the ML infra and security components: model scanners, model repos, data repos, pipelines, ACLs, training checkpoint storage, etc.
    - **Organization Size Typical AIRT Structure Practical Guidance** — Small ( &lt; 200 Cross-functional pod (5–7 people). • Create an AIRT roster spreadsheet employees, 0–2 data Incident Response Manager plus with primary & secondary contacts. products) security analyst double-hatted as • Draft lightweight runbooks mapping AI Security Specialist; ML Engineer common AI failure modes to swapping between feature work responders and on-call AIRT; fractional • Leverage managed detection &…
    - Align with NIST AI RMF controls catalog and industry-specific regulations (e.g., EU AI Act).

??? note "For the Incident Response team"
    As noted in the introductory section of this guide, while AI incidents have many similarities with traditional cybersecurity incidents, they are also distinctive, which requires AI-specific training for Incident Response Teams. This training ensures that responders understand how AI systems function, what kinds of threats and failure modes they entail, and how to investigate incidents involving AI systems.


??? note "Key Topics to Cover"
    - **Foundations of AI/ML** — ensure that the team has a basic understanding of how AI and ML models are built and deployed.
    - **Existing AI Runbooks** — develop detailed, step-by-step AI incident response runbooks for unique AI incident types. These runbooks outline specific containment, eradication, and recovery steps, roles, and decision points tailored to your AI systems and can be integrated into SIEM/SOAR for ra apid, consistent response.
    - **AI Systems Architecture and Logging** — ensure that the team has an understanding of or access to documentation of how your AI is deploying AI systems. This ensures that your team understands where they can find logs and evidence when investigating an incident.
    - **Threats and Vulnerabilities in AI** — ensure that the team is familiar with the range of AI specific threats. Key resources include:
    - OWASP Top Ten for LLMs
    - OWASP AI Exchange
    - MITRE ATLAS
    - MIT AI Risk Repository
    - **Digital Forensics for AI** — AI incidents may require different types of evidence than traditional incident response: e.g., in the case of a data poisoning incident, the team will need to secure and evaluate training data, or if the model is continuously learning, then they need to secure a snapshot. Develop a checklist that covers what additional evidence or log sources may be necessary.
    - **Incident Handling Procedures** — evaluate what considerations may need to be made during the five steps of the NIST incident handling framework that are specific to your AI deployments. For example, how might your IR team go about containing an incident involving agents? Will eradication and recovery necessitate retraining the model on fresh data?
    - **Conduct tabletop exercises** — walk through the response to a hypothetical AI incident to ensure that processes are defined and AI stakeholders understand their roles and responsibilities during an incident.
    - **Engage in AI-specific red teaming** — ensure that your responders get practice responding to AI incidents by having your red team engage in AI-specific attacks. Please see the OWASP GenAI Security Project Red Teaming Guide for further guidance.
    - **Training on Ethical and Legal Decision-Making in Crisis** — Train the team on the ethical and legal implications of AI incidents, including AI principles, bias, privacy, and regulatory reporting (e.g., AI Acts). AI failures can have societal/trust impacts. Responders need to make rapid ethical decisions and understand legal ramifications.

??? note "For employees"
    As with cybersecurity, your non-security employees play a key role in defending the organization and detecting an attack. Therefore, it is recommended that employees are educated in the basics of AI security, with more in-depth training if your organization relies heavily on AI systems. This section does not discuss threats posed by threat actor use of AI. Please refer to the OWASP GenAI Security Project Deepfake Guide for more details on social engineering.


??? note "Educate employees about AI-related security risks"
    - **Common AI Threats** — outline the basics of AI threats, such as prompt injection and data poisoning to employees. Part of this education should emphasize that the magnitude of the risk matters; not all instances of successful prompt injection necessitate reporting or escalation.
    - **Data Loss Prevention** — educate employees about the risks of entering proprietary data into unapproved or shadow IT AI applications.
    - **How to Spot a Malfunctioning AI System** — teach employees the basic signs of an AI system malfunctioning or otherwise compromised.
    - **Reporting Process** — inform employees of how to report and escalate an AI incident.
    - **AI Risk Simulations** — consider creating short games or challenges to help educate employees about AI risks. For example, you could have employees attempt prompt injection attacks in a controlled environment to show how sensitive information could be leaked by poorly implemented guardrails.
    - **Acceptable Use and Ethics policies** — ensure that employees understand the basics of and where to find acceptable use and ethics policies governing the use of AI at your organization.

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 17)](https://genai.owasp.org/download/49068/#page=17)</small>

### Event Specific Guidance

??? note "Attacks on AI Systems"
    This section covers direct attacks on AI systems, which include things like prompt injections or data poisoning that impact the behavior of the model itself.


??? note "AI System attacks:"
    The types of AI system attacks can be classified into the following main categories: Prompt injection attacks can be categorized into two primary forms: direct and indirect injection. Direct prompt injection occurs when an attacker interacts directly with the AI system and attempts to override its instructions through carefully crafted input.

    - **Prompt Injection:** — Prompt Injection represents one of the most prevalent and accessible attack vectors against modern AI systems, particularly large language models ([LLM01](../llm/2025/llm01.md "Prompt Injection"): Prompt Injection). This attack exploits the fundamental inability of current AI systems to reliably distinguish between legitimate instructions and user-provided input.
    - **Evasion Attacks:** — Evasion attacks involve subtly modifying an input to fool a trained model at inference time. The adversary crafts adversarial examples that are often imperceptible to humans but cause the AI to misclassify or behave incorrectly. These perturbations can be as small as slight pixel changes in an image, imperceptible noise in audio, or carefully worded text in a prompt.
    - **AI Model Poisoning:** — AI Model Poisoning (also known as data poisoning) occurs when an attacker contaminates the training data in a way that causes the model to learn incorrect or malicious patterns, thereby corrupting its learned parameters (behavior) ([LLM04](../llm/2025/llm04.md "Data and Model Poisoning"): Data and Model Poisoning).
    - **Data Exfiltration:** — Data exfiltration attacks against AI systems involve the unauthorized extraction of sensitive, confidential, or proprietary information through interactions with the model ([LLM02](../llm/2025/llm02.md "Sensitive Information Disclosure"): Sensitive Information Disclosure). These attacks leverage the AI system's output capabilities to reveal data that should not be accessible to users. One common method is training data extraction.
    - **RAG Poisoning:** — RAG Poisoning refers to attacks on Retrieval-Augmented Generation systems, where an adversary poisons the external knowledge sources that an AI model relies on for information ([LLM08](../llm/2025/llm08.md "Vector and Embedding Weaknesses"): Vector and Embedding Weaknesses).
    - **Agent Exploitation:** — Agent Exploitation involves attacking an AI "agent" – an AI system that is not just passively answering queries, but is empowered with goals, tools, or multi-step reasoning abilities. These agents (for example, an AI that can execute code, control web browsing, or chain together tasks) operate under a set of instructions and constraints (often called policies or guardrails).

??? note "Detection and Analysis — Evidence Sources — AI System Logs:"
    Each AI system, depending on whether it was created by a third party or in-house for a bespoke purpose, will create and store logs in its unique way. Logs from the AI System on security events, device faults, default behaviour state change, and change of privileges should be collected and preserved. During a potential security incident, these logs should be collected, processed, and analysed for potential exploitation, including jailbreaking, evasion techniques, and exfiltration.

    - **User Interactivity Logs:** — Some AI systems may log the interaction with users, such as prompts used by LLMs, and stored in many locations. This may be a useful source of evidence for understanding the cause in the event of an AI system attack. However, it should be note that due to the sensitive nature or confidential information that may be provided by users in prompts, storing these logs for analysis may raise issues of privacy concerns.
    - **Application Logs:** — AI systems that interact or are integrated with other third-party applications may be exploited through the third-party systems. The additional applications should retain security and event logs for analysis in case an attack occurs on an AI system.
    - **Device and Infrastructure Logs:** — Device, connection, IP, and other information associated with remote interactivity of the AI system should be collected and analysed for suspicious activity in the event of an AI system attack. Underlying infrastructure and third-party applications and infrastructure may be affected or may be the source of an attack on the AI system.
    - **Detection Methods**
    - **Technical Detection Methods:**
    - **Anomaly detection** — Identifying unusual patterns or outliers in system data, network traffic, or user behavior.
    - **Signature-based detection** — Recognizing known patterns or signatures of malicious AI-generated content or attacks.
    - **Behavioral analysis** — Monitoring system and user behavior to detect potential security threats, such as unusual login attempts or data access patterns.
    - **Model inversion attacks detection** — Identifying attempts to exploit AI models to extract sensitive information.
    - **Data poisoning detection** — Detecting attempts to compromise AI model training data or manipulate model outputs.
    - **Evasion attack detection** — Identifying attempts to evade AI-powered security controls or manipulate AI-driven decision-making.
    - **API security monitoring** — Tracking API calls and usage patterns to detect potential security threats, such as unauthorized access or data exfiltration.
    - **Log analysis** — Analyzing system logs to detect potential security incidents, such as unusual system behavior or error messages.
    - **Data-Centric Detection Methods:**

??? note "Containment, Eradication, and Recovery — Containment:"
    - **Prompt Injection Detection and Containment** — Monitor for prompt injection attempts via input logging, model behavior tracing, or LLM classifiers. Flag and quarantine anomalous sessions or completions. Use canary prompts to detect prompt leakage or model hijacking.
    - **System Prompt Confidentiality and Isolation** — Immediately isolate or disable access to system prompts that may have been exposed. In hosted environments, segment user prompt contexts to prevent cross-contamination or leakage.
    - **Restrict Number of Model Queries** — Throttle or temporarily disable API access for accounts showing anomalous query volume. Rate limits should be enforced based on tokens, frequency, and query type to prevent model extraction during active response.
    - **Control Access to ML Models and Data in Production** — Segment affected model endpoints, disable unnecessary ports, and restrict IAM roles to prevent lateral movement or unauthorized use of the model infrastructure.
    - **Limit Public Release of Information** — During active containment, review internal and external documentation to remove exposure of architectural details, internal prompts, or API endpoints that could aid attackers.
    - **User Training and Communication** — Alert internal users and downstream consumers of the incident. Train affected users on temporary safe usage guidelines (e.g., avoid pasting output into critical workflows, limit complex prompts).
    - **Eradication:**
    - **Limit Model Artifact Release** — Revoke access to suspect model weights, fine-tuned variants, or training scripts. Ensure tampered artifacts are quarantined and removed from all shared locations, registries, and CI/CD caches.
    - **Verify ML Artifacts** — Recompute checksums and verify signatures for all critical model files (weights, tokenizers, adapters). Replace with trusted versions from version-controlled sources or validated upstream packages.
    - **Sanitize Training Data** — Review and cleanse training datasets if poisoning is suspected. Cross-check data lineage against trusted sources and remove anomalous samples.
    - **Restrict Library Loading** — Block untrusted dynamic libraries or scripts, especially those associated with compromised dependencies. Harden runtime environments by enforcing allowlists for model-serving functions.
    - **Code Signing** — Ensure all training and deployment pipelines only execute signed scripts and models. Remove unsigned or modified components from the environment.
    - **Model Hardening** — Retrain or fine-tune the model with a security-hardened dataset. Apply adversarial training, robust optimization, or differential privacy techniques if attacker influence on model behavior is suspected.
    - **AI Bill of Materials (AI BOM)** — Regenerate the BOM post-incident to verify that all current model dependencies, datasets, and tools are known and trusted.

??? note "Post-Incident Activity"
    - Root Cause & Attack Vector Analysis
    - Identify the initial compromise point (e.g., poisoned data, compromised package, prompt injection).
    - Determine delivery method and impacted components (e.g., model weights, CI/CD pipeline, API access).
    - Analyze execution path and attacker objectives.
    - Impact & Exposure Assessment
    - **Assess** — § Model behavior changes (e.g., unsafe completions, accuracy loss). § Downstream effects on business workflows and users. § Exposure of sensitive data or intellectual property.
    - Model Integrity & Behavior Verification
    - Re-test model against known prompts and red-teamed adversarial inputs.
    - Verify outputs, explainability behavior, and alignment.
    - Rebaseline acceptable inference behavior for future monitoring.
    - Recovery & Secure Reintegration
    - Replace compromised models with trusted versions or retrained copies.
    - Re-sign and re-distribute models via secure, audited channels.
    - Resume services with enhanced monitoring, telemetry, and rate limiting.

??? note "Attacks on Supply Chains"
    Supply chain compromises can be particularly devastating in the context of AI systems, as they allow adversaries to introduce vulnerabilities or malicious code at a foundational level. These attacks target not only the AI models but also the libraries, data sources, and dependencies that form the broader AI supply chain. Given the complexity and interconnectedness of AI ecosystems, defenders must maintain vigilance across the entire lifecycle of model development, deployment, and integration.


??? note "Types of Attacks"
    [LLM03](../llm/2025/llm03.md "Supply Chain"): Supply Chain [LLM04](../llm/2025/llm04.md "Data and Model Poisoning"): Data and Model Poisoning

    - **Training Data Model Poisoning Attacks** — Malicious actors may inject poisoned data during training, tamper with model weights post-development, or otherwise poison the components of an AI system.
    - Detection strategies include:
    - **Model Fingerprinting & Hash Verification** — Check the hash/signature of received model artifact
    - **Activation Clustering & Neuron Analysis** — Detect outlier activation patterns
    - **Behavioral Testing with Trigger Candidates** — Probe model for unexpected misclassifications
    - **Neural Cleanse & STRIP Tools** — Identify poisoned inputs through entropy & class-reversal detection
    - **Compare Against Clean Models** — Benchmark suspicious model behavior against baseline
    - Indicators that suggest data poisoning occurred during model training by a third-party:
    - Disproportionate Misclassification on Specific Inputs
    - High Confidence in Incorrect Predictions
    - Inconsistent Behavior Across Similar sensitivity to specific inputs
    - Hidden Triggers Activation
    - Training Data Provenance Gaps
    - How can you validate model behavior before production deployment?

??? note "Detection and Analysis"
    Detecting attacks on the AI supply chain requires a comprehensive approach that includes both static and runtime monitoring, along with an understanding of how models are typically used in operational environments. 6 <https://www.nist.gov/itl/ssd/trojai>

    - **Securing the AI Supply Chain Across the SDLC** — Effective defense against supply chain attacks requires integrating security into every phase of the AI software development lifecycle. The complexity of modern AI systems—from dependency-heavy preprocessing pipelines to dynamic inference-time agents—demands SDLC-aware visibility and controls.
    - **Key SDLC Stages and Defensive Focus Areas:**
    - Design and Planning
    - Define trusted sources for model weights, training datasets, and third-party libraries.
    - Establish requirements for AI-BOM creation and model/data provenance tracking.
    - Include misuse/abuse cases alongside functional requirements for AI components.
    - Development and Training
    - Enforce strict dependency management using tools like pip-audit, npm audit, or safety to catch vulnerable or malicious packages early.
    - Validate datasets against poisoning attempts, adversarial content, and PII leakage.
    - Require code reviews for custom tokenizers, adapters, and prompt engineering logic.
    - Testing and Validation
    - Include adversarial testing for prompt injection, model leakage, and unsafe completions.
    - Test open-source and vendor-provided models in sandboxed environments.
    - Evaluate metadata and documentation for completeness and transparency (e.g., Hugging Face model cards, dataset licenses).

??? note "Containment, Eradication, and Recovery — Containment"
    - Containment should be immediate and proportionate to business impact.
    - Take the model offline if feasible, after evaluating dependencies and whether its outputs feed critical business processes.
    - If business impact is minimal:
    - Isolate the affected model.
    - Shut down serving infrastructure.
    - For internally developed models:
    - Remove the container.
    - Disable API endpoints.
    - Disconnect model server from production networks.
    - For API-supplied models:
    - Sever communication with the upstream source.
    - Comment out integration code.
    - Rotate associated secrets.
    - Temporarily blacklist domains hosting malicious dependencies or models.

??? note "Post-Incident Activity"
    Once the immediate threat has been addressed, the organization should focus on restoring operations, validating remediations, and improving resilience. For third-party compromises, two key tasks are central: reintegrating business-essential AI components and formally closing out the incident with the vendor or provider.

    - **Third-Party Vendor Coordination and Closure**
    - Confirm with the vendor or provider that remediation steps have been completed and a secure version is available.
    - Validate any updated or patched model/package by:
    - Verifying digital signatures or checksums.
    - Comparing behavior to known baselines.
    - Scanning for malicious code, embedded scripts, or signs of tampering.
    - Request a written closure statement from the vendor summarizing the remediation and risk status.
    - Update internal inventories (e.g., SBOMs, model registries) to reflect trusted versions and revoke compromised components.
    - **Forensic Preservation and Documentation**
    - Preserve all relevant artifacts in immutable storage, including:
    - Compromised model files and configurations.
    - Inference logs, access logs, and system traces.
    - Build, deployment, and CI/CD pipeline metadata.
    - Associated training data or datasets.

??? note "Attacks on Third-Party Model Providers"
    As foundation models become the backbone of modern AI systems—powering search, summarization, reasoning, and generation across domains—their integration via third-party APIs introduces a critical and growing security surface. These models, often developed by external providers and deployed as opaque services, are deeply embedded in organizational workflows yet largely outside direct governance or inspection.


??? note "Types of Attack"
    Organizations that consume foundation models through APIs are inherently dependent on the security posture and integrity of upstream providers ([LLM03](../llm/2025/llm03.md "Supply Chain"): Supply Chain). While this limits visibility into model training processes and weight provenance, it does not eliminate exposure to adversarial threats embedded during development—especially model poisoning and backdoor attacks ([LLM04](../llm/2025/llm04.md "Data and Model Poisoning"): Data and Model Poisoning).


??? note "Detection and Analysis — Behavioral Anomaly Detection"
    - Early detection of anomalies in third-party model behavior is essential to identify misuse, degradation, or compromise.
    - Anomaly detection systems should monitor for deviations in output structure, latency spikes in response to certain prompts, and abnormal usage patterns such as query bursts or repetitive input structures.
    - Model drift monitoring helps detect distributional changes in predictions on stable or canary inputs. These shifts may indicate backend model updates, data poisoning, or unauthorized fine-tuning by the provider.
    - Client-side dependency checks should be used to monitor changes in API wrappers, SDK versions, or middleware that might silently alter how requests are constructed, routed, or interpreted.
    - **Logging and Observability**
    - Robust logging of model interactions supports both real-time detection and retrospective analysis.
    - AI model audit logs should capture structured input/output pairs, any returned confidence scores or error codes, and relevant metadata such as prompt augmentations or user session identifiers.
    - Application-level logs should track API endpoints invoked, request/response status codes, latency, and token-level authentication behavior (e.g., token reuse, expiration patterns).
    - Communication logs should record all outbound requests to model APIs, including timestamps, model version identifiers, request size, and upstream system origin (such as a chatbot, RAG pipeline, or background batch job).
    - **Prediction Drift Detection**
    - Prediction drift in third-party models can reflect upstream issues or malicious interference.
    - Statistical measures such as KL-divergence, Wasserstein Distance, and Population Stability Index (PSI) can be used to compare recent prediction distributions to known-good baselines.
    - Tools like WhyLabs or Alibi Detect can support automated monitoring for input schema drift, semantic shifts in model outputs, and anomalous feature activations that may signal compromise or silent model updates.
    - **Alerting Thresholds**

??? note "Containment, Eradication, and Recovery"
    - Isolation and Rollback
    - Immediately revoke or rotate API keys and tokens associated with the compromised model endpoint.
    - Suspend or limit API interactions with the provider until trust and security controls are reestablished.
    - Establish monitoring to detect suspicious or abnormal API usage patterns indicative of ongoing compromise.
    - Output Risk Assessment and Revalidation
    - Reassess the trustworthiness of all outputs generated during the period of compromise.
    - Revalidate outputs from the compromised model using alternative providers or internal validation layers.
    - Run red-team simulations and shadow inference against the API using sandboxed inputs to identify signs of prompt injection, backdoors, or unexpected behaviors.
    - Provider Accountability and Governance
    - Escalate the incident to the provider's security and trust teams and request a detailed post-incident report.
    - Demand root cause analysis, remediation actions, and timeline for future controls from the provider.
    - Reevaluate provider risk score and update third-party risk governance documentation accordingly.
    - Trigger vendor re-approval workflow, incorporating findings from the incident into security reviews.

??? note "Post Incident Activity"
    - Review contracts and Terms of Service with the API provider for breach notification obligations, SLAs, indemnification, liability clauses, and audit rights.
    - Engage legal counsel to assess compliance risks and exposure under:
    - Data protection laws (e.g., GDPR, CCPA)
    - Contractual obligations to downstream customers
    - Regulatory reporting requirements for API data usage
    - Determine whether breach notification is required for impacted users or regulators.
    - Contractual and Legal Review
    - **Engage legal counsel to assess potential exposure under** — § Data protection laws (e.g., GDPR, CCPA) § Export controls if sensitive ML weights or customer data were accessed § Intellectual property or trade secret risks
    - Consider the requirement to notify regulators (e.g., FTC, EU DPA) and customers depending on data classification and jurisdiction.
    - Intelligence Sharing and Ecosystem Contribution
    - Share IOCs, behavioral signatures, and forensic insights with AI-specific communities such as the AI Incident Database (AIID), OWASP AI Exchange, and MITRE ATLAS.
    - Support transparency and collective defense through anonymized case studies or technical briefs if disclosure is feasible.

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 47)](https://genai.owasp.org/download/49068/#page=47)</small>

### Appendix: AI Incident Response Roles

Consider a tiered activation model where not all roles are activated for every incident. You might have: Classic IT Incident Response roles still apply:

- Core team (always activated)
- Extended team (activated based on incident type)
- Specialist team (activated for specific scenarios)

??? note "Role Description"
    Incident Response Manager Leads the incident response process, coordinates teams, manages communications, and escalates decisions. Security Analyst (Tier 1, 2, 3) Monitors alerts, performs triage, investigates incidents, and escalates as needed based on complexity.


??? note "Additional Roles for AI Incident Response"
    Required when incidents involve misuse, compromise, or malfunction of AI systems (e.g., LLMs, ML pipelines).


??? note "Role Description"
    AI Security Specialist Understands model architectures, input/output risks, adversarial attacks, and poisoning threats. Machine Learning Engineer Reviews and mitigates issues in data pipelines, model behaviors, training data anomalies, and performance drift.


??? note "Additional Roles for Physical AI Incident Response"
    These address incidents involving embodied AI (robots, autonomous vehicles, drones, etc.), which may impact human safety or physical infrastructure.


??? note "Role Description"
    Field Technician / Robotic On-site expert in the mechanical/electrical systems of the AI-enabled Systems Engineer physical platform. Can perform emergency shutdown or debugging. Electrician / Electrical Safety Ensures power systems are safely managed during hardware failures, Officer malfunctions, or rescue operations.


<small>:material-file-document-outline: [Read this chapter in the PDF (p. 68)](https://genai.owasp.org/download/49068/#page=68)</small>

### Appendix: Physical AI

??? note "Definition"
    AI can be used for the processing of information, but can also be used for input to, response to, or control of physical systems. Since these systems include sensors and actuators for interaction with the physical world, the definition of an "incident" can be very different from a regular information-only based AI system. Similarly, "incident response" can be very different, as will be the potential members of an incident response team.


??? note "Applicable Fields"
    - Robotics
    - Space
    - Manufacturing
    - Healthcare
    - Transport (Cars, Aviation, Drones)
    - Logistics (Warehouses)
    - Agriculture
    - Defense and Security
    - Smart Cities
    - Energy

??? note "Potential Issues"
    - Sensor spoofing or tampering – Malicious input to cameras, microphones, or GPS to manipulate AI perception.
    - Power supply disruption – Battery failure or intentional power cut to disable AI systems in the field.
    - Overheating or thermal stress – AI hardware failing due to excessive heat in enclosed or outdoor environments.
    - Signal interference – Wireless jamming or electromagnetic interference affecting communication and control.
    - Unauthorized physical access – Tampering, theft, or unauthorized reconfiguration of deployed AI devices.
    - Mechanical or actuator failure – Robotics or automated systems unable to perform due to hardware malfunction.
    - Environmental misclassification – AI misinterprets natural conditions (fog, glare, rain), causing faulty decisions.
    - Localization/GPS errors – Incorrect geolocation causing navigation or logging errors in AI systems.
    - Model degradation in real-world conditions – Poor performance due to a mismatch between training and operating environments.
    - Data loss or corruption on-device – Storage failure or data overwrite impacting model performance or auditability.
    - Insecure firmware or OS – Exploitable systems that can be remotely hijacked or locally corrupted.
    - Privacy violations via sensors – Unintended or unlawful collection of PII via video, audio, or environmental sensing.
    - Incorrect failover behavior – Improper fallback to manual control or shutdown in the event of AI error.
    - Unauthorized firmware updates – Malicious or unverified software changes altering system behavior.

??? note "Potential Consequences"
    - Safety Hazards – Physical harm to humans, animals, or infrastructure due to AI misbehavior.
    - Operational Disruption – Downtime, lost productivity, or halted services in critical systems.
    - Data Breaches – Exposure of sensitive or personal data captured by AI sensors or logs.
    - Unauthorized System Control – Loss of control due to exploitation or tampering with AI hardware/software.
    - Legal and Regulatory Violations – Breach of privacy, safety, or security standards, leading to penalties.
    - Loss of Trust or Reputation – Public backlash or stakeholder concern over AI system reliability or ethics.
    - Forensic Gaps – Insufficient logging or telemetry preventing root cause analysis and accountability.
    - Mission Failure – Critical task not completed due to system failure or misalignment with objectives.
    - Environmental Damage – Physical AI errors causing harm to ecosystems or infrastructure.
    - Propagation of Misinformation – Faulty AI outputs misinforming downstream systems, the public, or decision-makers.

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 71)](https://genai.owasp.org/download/49068/#page=71)</small>

### Further Resources

??? note "OWASP Gen AI Security Project https://genai.owasp.org/"
    - Top Ten Vulnerabilities in LLMs and GenAI
    - Guide for Preparing and Responding to Deepfake Events
    - Agentic AI - Threats and Mitigations
    - LLM and Generative AI Security Solutions Landscape
    - GenAI Red Teaming Guide
    - LLM and Generative AI Security Center of Excellence Guide
    - LLM Applications Cybersecurity and Governance Checklist
    - LLM and Gen AI Data Security Best Practices

??? note "OWASP AI Exchange https://owaspai.org/"
    - AI Security Overview
    - Deep Dive into Threats and Controls
    - AI Security Testing
    - AI Privacy

??? note "Government and official resources"
    - **NIST AI 600-1 Artificial Intelligence Risk Management Framework** — Generative Artificial Intelligence Profile <https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf>
    - NIST AI 100-2e2025 Adversarial Machine Learning Taxonomy <https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-2e2025.pdf>
    - NIST AI 100-1 Artificial Intelligence Risk Management Framework <https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf>
    - OECD TOWARDS A COMMON REPORTING FRAMEWORK FOR AI INCIDENTS <https://www.oecd.org/content/dam/oecd/en/publications/reports/2025/02/towards-a-common-reporting-framework-for-ai-incidents_8c488fdb/f326d4ac-en.pdf>
    - ENISA MULTILAYER FRAMEWORK FOR GOOD CYBERSECURITY PRACTICES FOR AI <https://www.enisa.europa.eu/sites/default/files/publications/Multilayer%20Framework%20for%2> 0Good%20Cybersecurity%20Practices%20for%20AI.pdf
    - UK AI Cyber Security Code of Practice <https://www.gov.uk/government/publications/ai-cyber-security-code-of-practice>
    - JCDC AI Cybersecurity Collaboration Playbook <https://www.cisa.gov/sites/default/files/2025-01/JCDC%20AI%20Playbook_1.pdf>
    - OECD DEFINING AI INCIDENTS AND RELATED TERMS <https://www.oecd.org/content/dam/oecd/en/publications/reports/2024/05/defining-ai-incidents-and-related-terms_88d089ec/d1a8d965-en.pdf>

??? note "Other TTP, risk, and vulnerability references"
    - AWS Methodology for incident response on generative AI workloads <https://aws.amazon.com/blogs/security/methodology-for-incident-response-on-generative-ai-workloads/>
    - MITRE ATLAS <https://atlas.mitre.org/>
    - MIT AI Risk Repository <https://airisk.mit.edu/>
    - Microsoft LLM TTPs <https://www.microsoft.com/en-us/security/blog/2024/02/14/staying-ahead-of-threat-actors-in-the-age-of-ai/>
    - Promptfoo Language Model Security Database <https://www.promptfoo.dev/lm-security-db/>
    - CSET CyberAI <https://cset.georgetown.edu/publications/?fwp_topic=cyberai#publications>
    - Carnegie Mellon University AISIRT <https://insights.sei.cmu.edu/projects/aisirt-ensures-the-safety-of-ai-systems/>
    - Thomas Roccia — Indicators of Prompt Compromise <https://x.com/fr0gger_/status/1919262277347487775>
    - Thomas Roccia — LLM TTPs <https://x.com/fr0gger_/status/1917315680023765254>

??? note "Incident Repositories"
    - MIT AI Incident Tracker <https://airisk.mit.edu/ai-incident-tracker>
    - AI Incident Database <https://incidentdatabase.ai/>
    - AI, Algorithmic and Automation Incidents and Controversies Repository
    - <https://www.aiaaic.org/aiaaic-repository>

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 74)](https://genai.owasp.org/download/49068/#page=74)</small>

!!! quote "Source"
    Extracted from **[GenAI Incident Response Guide 1.0](https://genai.owasp.org/resource/genai-incident-response-guide-1-0/)** ([PDF](https://genai.owasp.org/download/49068/)) — OWASP GenAI Security Project, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Text was extracted automatically; consult the original for figures and tables.
