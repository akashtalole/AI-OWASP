---
title: GenAI Red Teaming Guide
description: Generative AI (GenAI) systems, such as Large Language Models (LLMs), introduce transformative capabilities but also bring unique security challenges and novel risks needing specialized testing approaches. GenAI Red Teaming provides a structured approach to identify vulnerabilities and mitigate risks
---

# GenAI Red Teaming Guide

<div class="meta-row" style="--accent:#e03131"><span class="pill">Red Teaming & Testing</span><span class="pill pill--ghost">v1.0</span><span class="pill pill--ghost">Published 2025-01-22</span><span class="pill pill--ghost">77 pages</span><span class="pill pill--ghost">18,335 words</span></div>

[:material-file-pdf-box: Download PDF](https://genai.owasp.org/download/44859/){ .md-button .md-button--primary } [:material-open-in-new: Report page](https://genai.owasp.org/resource/genai-red-teaming-guide/){ .md-button }

!!! abstract "In one paragraph"
    Generative AI (GenAI) systems, such as Large Language Models (LLMs), introduce transformative capabilities but also bring unique security challenges and novel risks needing specialized testing approaches. GenAI Red Teaming provides a structured approach to identify vulnerabilities and mitigate risks across AI systems focusing on safety, security, and trust. This practice combines traditional adversarial testing with AI-specific methodologies, addressing risks like prompt injection, toxic outputs, model extraction, bias, knowledge risks and hallucinations. GenAI Red Teaming ensures systems will remain secure, ethical, and aligned with organizational goals.

## :material-map-outline: Chapter map

```mermaid
flowchart LR
  R(["GenAI Red Teaming Guide"])
  R --> C0["Executive Summary"]
  R --> C1["Quick Start Guide"]
  R --> C2["1. Introduction"]
  R --> C3["2. AI Red Teaming Scope"]
  R --> C4["3. Risks Addressed by GenAI Red Teaming"]
  R --> C5["4. Threat Modeling for Generative AI/LLM…"]
  R --> C6["5. GenAI Red Teaming Strategy"]
  R --> C7["6. Blueprint for GenAI Red Teaming"]
  R --> C8["7. Essential Techniques"]
  R --> C9["8. Mature AI Red Teaming"]
  R --> C10["9. Best Practices"]
  R --> C11["Appendix A: Metrics"]
  R --> C12["Appendix B: Tools and Datasets"]
  R --> C13["Appendix C: Continuous Monitoring and Testing"]
  R --> C14["Appendix D: Agentic AI…"]
  style R fill:#e0313122,stroke:#e03131,stroke-width:2px
```

## :material-book-open-page-variant-outline: Chapter digest

### Executive Summary

Generative AI (GenAI) systems, such as Large Language Models (LLMs), introduce transformative capabilities but also bring unique security challenges and novel risks needing specialized testing approaches. GenAI Red Teaming provides a structured approach to identify vulnerabilities and mitigate risks across AI systems focusing on safety, security, and trust. This practice combines traditional adversarial testing with AI-specific methodologies, addressing risks like prompt injection, toxic outputs, model extraction, bias, knowledge risks and hallucinations. GenAI Red Teaming ensures systems will remain secure, ethical, and aligned with organizational goals.

- **Adversarial Attacks** — Protecting the systems from attacks like prompt injection.
- **Alignment Risks** — Ensuring AI outputs align with organizational values.
- **Data Risks** — Protecting against leakage of sensitive or training data.
- **Interaction Risks** — Preventing unintended harmful outputs or misuse.
- **Knowledge Risks** — Mitigating misinformation and disinformation.

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 6)](https://genai.owasp.org/download/44859/#page=6)</small>

### Quick Start Guide

Quick Start helps newcomers understand the core principles and immediate steps without getting lost in detail, making it easier for first-time readers to follow the rest of the document with confidence.

??? note "What is GenAI Red Teaming?"
    GenAI Red Teaming involves simulating adversarial behaviors against Generative AI systems—like Large Language Models (LLMs)—to uncover vulnerabilities related to security, safety, and trust. By thinking like an attacker, we identify flaws before they can cause real-world harm.


??? note "Why Does It Matter?"
    Traditional cybersecurity focuses on technical exploits (e.g., breaking into servers), but GenAI Red Teaming also examines how AI models can produce harmful or deceptive outputs. As AI systems shape critical decisions, ensuring their safety and alignment with organizational values is crucial.


??? note "Key Risks to Consider"
    - **Prompt Injection** — Tricking the model into breaking its rules or leaking sensitive information.
    - **Bias and Toxicity** — Generating harmful, offensive, or unfair outputs.
    - **Data Leakage** — Extracting private information or intellectual property from the model.
    - **Data Poisoning** — Manipulating the training data that a model learns from to cause it to behave in undesirable ways.
    - **Hallucinations/Confabulations** — The model confidently provides false information.
    - **Agentic Vulnerabilities** — Complex attacks on AI "agents" that combine multiple tools and decision-making steps.
    - **Supply Chain Risks** — Risks that stem from the complex, interconnected processes and interdependencies that contribute to the creation, maintenance, and use of models.

??? note "Initial Steps — 1. Define Objectives & Scope:"
    A well-defined engagement framework with risk-based prioritization is the first step. But it is evolutionary - for starters, identify which AI applications/use-cases are your most business-critical models or those that handle sensitive data. The goal is to get started, gather momentum and show value. Implementation Checks: Assess the guardrails, prompts, and filters in your deployment stack. System Testing: Review the entire application environment, including APIs, storage, and integration points.

    - **\2. Assemble the Team** — Involve AI engineers, cybersecurity experts, and (if possible) ethics or compliance specialists. Diversity of skill sets ensures a thorough evaluation.
    - **\3. Threat Modeling** — Consider how attackers might exploit the applications identified in step 1 above. What are the most likely attacks (e.g., prompt injection, data extraction)? Align these scenarios with your highest-priority risks - remember internal facing applications might be less risky than external facing GenAI.
    - **\4. Address the full application stack** — Model Evaluation: Test the model's inherent weaknesses (e.g., toxicity, bias).
    - **\5. Use Tools & Frameworks** — Start with basic tooling for prompt testing, content filtering, and adversarial queries. Refer to the guide's appendices for a list of open-source tools and datasets.
    - **\6. Document Findings & Report** — Record every vulnerability, exploit scenario, and discovered weakness. Summarize them in actionable reports with clear remediation steps.
    - **\7. Debriefing/Post-Engagement Analysis Continuous Improvement:** — Discuss tactics, techniques, and procedures (TTPs) used during the engagement, identifying vulnerabilities exploited, lessons learned, and recommend actionable improvements to enhance the security posture of the organization moving forward
    - **\8. Continuous Improvement** — Red teaming is not a one-time event. Re-test after implementing fixes and integrate periodic checks into your AI lifecycle to catch new threats as your models and environment evolve.

??? note "Next Steps"
    - Review the Executive Summary and Introduction for a foundational understanding.
    - Review the process of a mature GenAI Red Teaming.
    - Understand the risks addressed by GenAI Red Teaming and its Threat Model
    - Dive into the Strategy and Best Practices sections for deeper guidance.
    - Check out the Blueprint for GenAI Red Teaming; it's the most concise section and needs some deliberation.
    - Consult the Appendices for tools, metrics, and references to strengthen your Red Teaming practice.

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 7)](https://genai.owasp.org/download/44859/#page=7)</small>

### 1. Introduction

As Generative AI (GenAI) systems become increasingly integrated into enterprise operations and production application workflows, security professionals must develop robust methodologies to identify and mitigate potential vulnerabilities in generative AI applications. GenAI Red Teaming involves systematically probing both the AI models that serve as central components for the applications, and the systems used throughout the lifecycle of the application: from model development and training, through application staging pipelines, and into production runtime environments. Adversarial testing helps engineers validate whether security, reliability, and alignment with organizational values are maintained under various attack scenarios. Red teaming is a legacy tool for the cybersecurity industry.

??? note "Audience"
    This guide is intended for:

    - Experienced cybersecurity professionals transitioning into AI application roles.
    - AI/ML engineers responsible for model deployment security.
    - Red team practitioners expanding their expertise to AI systems.
    - Security architects designing AI implementation frameworks.
    - Risk management professionals overseeing AI deployments.
    - Security engineers seeking to understand the nuanced dynamics of employing large language models (LLMs) and generative AI within traditional cybersecurity frameworks, and emerging frameworks such as the NIST AI RMF, OWASP and MITRE ATLAS.
    - Adversarial attack researchers expanding knowledge about attacks on AI and machine learning models.
    - Senior decision makers and C-level executives will also find our work informative, providing valuable insights and explaining the nuances related to Generative AI security.

??? note "Scope"
    This guide aims to provide process structure to help teams develop: The risks identified through application of the processes described within generally comprise the following high-level aspects of generative AI:

    - Methodologies for testing LLMs and generative AI systems.
    - Techniques for identifying vulnerabilities in model deployment pipelines.
    - Strategies for evaluating prompt security and input validation.
    - Approaches to testing model output verification systems.
    - Guidelines for documenting and categorizing AI-specific security findings.
    - Adversarial attack risk
    - Alignment risk
    - Data risk (data leakage, data poison)
    - Interaction risk (hate speech, abusive language and profanity \[HAP\], toxicity)
    - Knowledge risk (hallucination, misinformation, disinformation)
    - Agent risk

??? note "Future Planned Work"
    This guide serves as a high-level, introductory primer, providing foundational knowledge and setting the stage for future efforts to mature AI Red Teaming practices. It represents the starting point in a series of white papers that will later explore practical procedures, advanced techniques, and detailed scenarios. Based on feedback and industry collaboration, we plan to develop additional resources to further deepen this domain.


??? note "Definitions"
    For clarification of terms used in this guide, see the definitions in the OWASP Top 10 for LLM and Generative AI Application Security Project's glossary hosted on the GenAI.owasp.org web site.


??? note "What is an LLM in this context?"
    Large Language Models (LLMs) are a type of AI system designed to process and generate language, traditionally with text as both input and output. The term "large" has evolved over the years: initially referring to models with millions of parameters, then billions, and now encompassing cutting-edge foundation models with over a trillion parameters. By definition, an LLM is single-modal—it exclusively takes language as input and produces language as output.


??? note "What is GenAI Red Teaming?"
    Generative AI Red Teaming is a structured methodology combining human expertise with automation and AI tools to uncover safety (of the users), security (of the operator), trust (by the users and partners), and performance gaps in systems that incorporate Generative AI components. This rigorous evaluation encompasses both the foundational models and all interconnected application layers, ensuring comprehensive risk assessment across the AI-driven ecosystem.


??? note "Augmenting and Building on Core Cyber Security Red Teaming Principles"
    The term "Red Teaming" in cybersecurity has historically referred to adversarial simulations designed to test an organization's defenses across its IT assets. While this broad definition still applies to GenAI systems, additional focus is placed on the content generated by the model.


??? note "GenAI Red Teaming Process: Enhancing the Framework"
    The unique challenges of Generative AI systems require new testing dimensions, including:

    - AI-Specific Threat Modeling
    - Understanding risks unique to AI-driven applications.
    - Model Reconnaissance
    - Investigating model functionality and potential vulnerabilities.
    - Adversarial Scenario Development
    - Crafting scenarios to exploit weaknesses in the AI model and its integration points.
    - Prompt Injection Attacks
    - Manipulating prompts to bypass model intent or constraints.
    - Guardrail Bypass and Policy Circumvention Techniques
    - Testing model defenses against bypassing guardrails or exfiltration protections.
    - Domain-Specific Risk Testing
    - Simulating interactions such as hate speech, toxicity, or egregious conversation detection and other malicious misuse outside acceptable application boundaries.
    - Knowledge and Model Adaptation Testing
    - Evaluating challenges like hallucinations, retrieval-augmented generation (RAG) issues, or misaligned responses.

??? note "Key Differences Between Traditional and GenAI Red Teaming"
    - Scope of Concerns
    - GenAI testing incorporates socio-technical risks, such as bias or harmful content, while traditional testing focuses on technical weaknesses.
    - Data Complexity
    - GenAI Red Teaming requires curation, generation, and analysis of diverse, large-scale datasets, across multiple modalities for non-deterministic systems, which uses more advanced data management approaches.
    - Stochastic Evaluation
    - Unlike traditional systems, GenAI involves probabilistic outputs, which requires statistically rigorous testing methods to assess vulnerabilities.
    - Evaluation Criteria and Thresholds
    - The stochastic nature of the Generative AI systems means determining successful attacks vs normal model behavior variations is more complex than traditional Red Teaming.
    - Traditional Red Teaming focuses on well-defined system compromises (e.g., domain administration credential theft). GenAI Red Teaming must consider probabilistic, evolving models where outcomes aren't simply pass/fail. Moreover, where the model behaves with 90+ percent accuracy, how do we distinguish between accuracy of the model vs degradation caused by a malicious actor?

??? note "Shared Foundations Between Traditional and GenAI Red Teaming"
    Both traditional and GenAI Red Teaming approaches share several principles, including:

    - System Exploration
    - Conducting thorough research to understand how a system is designed to function and identifying ways it can be misused or broken.
    - Full-Stack Evaluation:
    - Examining vulnerabilities at every layer—hardware, software, application logic, and model behavior—across the entire development and implementation lifecycle.
    - Risk Assessment
    - Identifying weaknesses, exploiting them to understand their potential impact, and using these insights to inform risk management and develop mitigation strategies.
    - Attacker Simulation
    - Emulating adversarial tactics to test the effectiveness of defenses and to provide realistic insights into how real-world threats might operate.
    - Defensive Validation
    - Validating the robustness of existing security and safety controls. While Red Teams identify issues, the actual remediation typically falls to "purple" or "blue" teams, which focus on closing gaps and improving resilience.
    - Escalation Paths
    - Any identified exceptions, anomalies, or security findings during GenAI Red Teaming exercises should follow the organization's established escalation protocols to ensure appropriate visibility, triage, and response.

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 10)](https://genai.owasp.org/download/44859/#page=10)</small>

### 2. AI Red Teaming Scope

GenAI Red Teaming is a broad scope evaluation that combines traditional security testing methodologies with testing methodologies that focus on the specific and novel risks of GenAI. GenAI Red Teaming must accordingly expand the definition of adversary to include the model itself, and the output generated by it, and must include an evaluation of the risks from harmful or misleading responses produced by the underlying models. Evaluation of the model includes tests for unsafe material, biases and inaccuracies in the responses, out-of-scope responses and any other issues that are relevant to the tested system's safety, security, and alignment with the expectations of the system design. It is important that the test evaluates the system with all its components. Part of the scope of GenAI Red Teaming is closely tied to the critical challenge of misinformation.

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 16)](https://genai.owasp.org/download/44859/#page=16)</small>

### 3. Risks Addressed by GenAI Red Teaming

GenAI Red Teaming uses a holistic approach to determine risks of AI security. Four aspects of this approach include: From a risk perspective, GenAI Red Teaming addresses the triad of Security (of the operator), Safety (of the users) and Trust (by the users). These goals map directly to key LLM tenets—harmlessness, helpfulness, honesty, fairness, and creativity. A general taxonomy to guide our understanding of the risks involved, is shown in Figure 1. Figure 1: GenAI Risks Key Risk Categories:

- Model evaluation―probing for intrinsic weaknesses such as bias or robustness failures.
- Implementation testing―assessing the effectiveness of guardrails and prompts in production.
- System evaluation―examining system-wide vulnerabilities, supply chain vulnerabilities, deployment pipelines and data security.
- Runtime analysis―focusing on interactions between AI outputs, human users, and interconnected systems, and identifying risks like over-reliance or social engineering vectors.

??? note "1. Security, Privacy and Robustness Risk:"
    Traditional adversarial threats with some new to GenAI —such as prompt injection, data leakage, privacy violations, and data poisoning—pose significant challenges. These risks often arise from malicious inputs and compromised training data. Figure 2: RAG Triad

    - **\2. Toxicity, Harmful Content and Interaction Risk:** — Unique to Generative AI, interaction risks include harmful or toxic outputs, such as hate, abuse, profanity (HAP), egregious conversations, and biased responses. These issues undermine user safety and degrade trust in the system.
    - **\3. Bias, Content Integrity and Misinformation Risk:** — Also specific to Generative AI, knowledge risks center on factuality, relevance, and groundedness (the "RAG Triad" See Figure 2), as well as phenomena like hallucinations/confabulations (incorrect factual statements) and emergent behaviors. While hallucinations can be detrimental in some scenarios, they may prove beneficial in others. Balancing these nuances is critical for maintaining trust and delivering value.

??? note "Risks from Multi-agent System"
    By themselves, language models can't take actions―they just output text. Agents are systems that take a high-level task and use an LLM as a reasoning engine to decide what actions to take and then execute those actions (Harrison Chase). Autonomous Agents introduce new complexity by:

    - Chaining multiple AI models together.
    - Interacting with external tools and services.
    - Making sequential decisions based on goals.
    - Accessing various data sources and APIs.
    - Multi-step attack chains across different AI services.
    - Multi-turn attack chains within the same AI model.
    - Manipulation of agent decision-making processes.
    - Exploitation of tool integration points.
    - Data poisoning across model chains.
    - Permission and access control bypass through agent interactions.

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 18)](https://genai.owasp.org/download/44859/#page=18)</small>

### 4. Threat Modeling for Generative AI/LLM Systems

The Guide's References section provides many resources for understanding real world attacks on AI models/applications to do Threat Modeling. The \[NIST AI 600-1\], the MITRE ATLAS \[mitre-atlas\] and the STRIDE \[stride-threat-modeling\] are good starting points. They have different strengths. NIST provides good foundation for a threat modeling exercise, specifically as it applies to scoping/risks and sources/targets; \[msft-tm-ai-ml\] also provides some decent established guidance; STRIDE doesn't cover many of the socio-technological concerns (like bias, CBRN, CSAM, NCII) that the NIST RMF highlights as unique to AI Red Teaming vs. traditional pen testing. Threat modeling is the practice of systematically analyzing a systems' attack surface to identify potential ways it could be compromised.

- What are we working on? (Model the system architecture)
- What can go wrong? (Identify/Enumerate threats)
- What are we going to do about it? (Determine mitigations)
- Did we do a good enough job? (Validate and iterate)

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 21)](https://genai.owasp.org/download/44859/#page=21)</small>

### 5. GenAI Red Teaming Strategy

GenAI Red Teaming evaluates defensive capabilities by simulating real-world threats. In the context of generative AI security, Red Teaming involves systematically testing systems against potential adversarial behaviors. This is done by emulating the specific Tactics, Techniques, and Procedures (TTPs) that malicious actors might use to exploit AI systems. A successful Red Teaming strategy for Large Language Models (LLMs) requires risk-driven, context-sensitive decision-making that is aligned with the organization's objectives―including responsible AI goals as well as the nature of the application. Inspired by the PASTA \[pasta-tm\] (Process for Attack Simulation and Threat Analysis) framework, this approach emphasizes risk-centric thinking, contextual adaptability, and cross-functional collaboration. ii. What can go wrong with AI security?

- Risk-based Scoping
- Begin by prioritizing which applications and endpoints to test, based on their criticality and potential business impact. Consider the type of LLM implementation and the outcomes the application is empowered to take—whether as an agent, classifier, summarizer, translator, or text generator—and focus on those that handle sensitive data or guide high-stakes business actions.
- A common approach is to do an impact analysis viz. the organization's Responsible AI (RAI) and then use NIST AI RMF to Map, Measure, and Manage; Red Team is part of these exercises.
- Cross-functional Collaboration
- Achieving a robust and well-rounded strategy often involves securing consensus from diverse stakeholders—such as Model Risk Management (MRM), Legal, Risk groups, and Information Security teams—on key elements like processes, process maps, and the metrics that will guide ongoing oversight.
- Tailored Assessment Approaches
- Select and tailor the methodology that best aligns with the application's complexity and integration depth. Not all LLM integrations lend themselves to black-box testing. For systems deeply woven into existing business processes, a gray-box or assumed-breach assessment may yield more valuable results.
- Clear AI Red Teaming Objectives
- Define the intended outcomes of the Red Team engagement up front. Objectives might include testing for domain compromise, data exfiltration of critical assets, or inducing unintended behaviors in crucial business workflows.
- Threat Modeling & Vulnerabilities Assessment
- Develop a threat model anchored in both business and regulatory requirements. Ask fundamental questions to guide your analysis:
- What are we building with AI?
- Incorporate known inherent threats and architectural risks, such as those identified by third-party frameworks like Berryville IML \[BIML\].
- Model Reconnaissance and Application Decomposition
- Investigate the LLM's structure through APIs or interactive playgrounds, including its architecture, hyperparameters, number of transformer layers, hidden layers, and feed-forward network dimensions. Understanding the model's internal workings allows for more precise exploitation strategies.
- Attack Modelling and Exploitation of Attack Paths

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 23)](https://genai.owasp.org/download/44859/#page=23)</small>

### 6. Blueprint for GenAI Red Teaming

The GenAI Red Teaming blueprint is a structured approach for carrying out Red Team exercises. It defines the specific steps, techniques, and objectives the Red Team will use to test an organization's security measures. Note: In this guide, we offer a concise list of techniques rather than fully fleshed-out methodologies. A methodology is a more detailed process with examples for practically applying fundamental techniques. As this guide and other related publications evolve, we may present more granular details. For many organizations, the bulleted list below might be sufficient, allowing everyone to select and adapt the most relevant items to their unique organizational context.

??? note "Overview"
    When evaluating systems that use generative AI, it is crucial to divide the assessment into distinct phases with their own contextual goals, shown in Figure 3. Figure 4: Phases of a GenAI Red Process Blueprint

    - **\1. Model 2. Implementation 3. System 4. Runtime**
    - Alignment • Guardrails • Infrastructure • Human Interaction
    - Robustness • RAG Security • Integration • Agent Behavior
    - Bias Testing • Control Testing • Supply chain • Business Impact
    - **Model** — This phase includes evaluation of MDLC security (model provenance, model malware injection, and the security of data pipelines used for model training), testing the robustness of the model directly for things such as toxicity, bias, alignment, and bypassing any model-intrinsic defenses that may have been included as part of the training process.
    - Example Result(s):
    - Testing of adversarial robustness issues such as toxicity, bias, alignment, and defenses that could be bypassed.
    - Example Outcome(s):
    - A clear understanding of the model's security posture, identifying ethical risks (bias, toxicity) and technical weaknesses (robustness against adversarial inputs).
    - Deliverable(s):
    - **Vulnerability Report** — Identifying weaknesses in the model's development process (e.g., model provenance and data pipeline security).
    - **Ethics and Bias Analysis** — Highlighting any ethical issues related to fairness and toxicity within the model.
    - **Implementation** — Tests for bypassing supporting guardrails (e.g. those included in a system prompt), poisoning data used in grounding (e.g. via data stored in a vector database used for RAG) and testing controls such as model firewalls or proxies.
    - **System** — Examines the deployed systems for exploitation of vulnerable components other than the model itself, interaction between the model and other components (abuse, excess agency, etc.), supply chain vulnerabilities, and standard Red Teaming of application components used to train or host models, serve inference points, and store data used to hydrate prompts with grounded information.

??? note "Lifecycle View"
    On a practical level, conducting the above-mentioned evaluation won't be performed simultaneously or even in a sequence. Blueprint execution will happen in stages over a period of time with goals determined by the Model Lifecycle Phases. (Note: \[ISO/IEC 5338:2023\] gives a good set of lifecycle terms. This guide presents general ideas to avoid getting mired in the ISOs' more technical aspects such as CI/CD issues that are closely related to the Deployment & Integration phase.)

    - **Acquisition** — Model integrity phase with goals of MDLC security―model provenance, malware scanning, benchmarking, or bypass of controls designed to prevent abuse of the above including alignment bypass, toxicity, bias, and zoo/garden abuses.
    - **Experimentation/training** — Goals include SDLC abuses (vulnerabilities in underlying components), data pipeline abuses (poisoning/tampering), and so forth.
    - **Serving/Inference** — Goals include runtime abuses, RCE (Remote Code Execution), SQL injection, and runtime security/safety controls bypasses.

??? note "Evaluation Task/Activity View"
    Pragmatically, the evaluation happens as a series of activities as listed below.

    - Scoping and targeting (goal setting from the above)
    - Resource identification and development (data sets, attack tooling, other capabilities)
    - Scheduling and coordination of execution based on the above
    - Execution of testing
    - Reporting
    - Debrief
    - Report correction/test updates if needed
    - Risk dispositioning (farmed to risk management) for remediation
    - Postmortem review for improving testing methodologies or execution
    - Retesting post-remediation
    - Retest reporting, debrief, risk dispositioning and so forth as needed

??? note "Using Tooling for Model Evaluation"
    There are many tools available for evaluating LLMs. We've provided a list of some common tooling in Appendix B for reference, but these are typically specialized for assessing standalone models or Web APIs. For example, Microsoft's PyRIT is an excellent tool for detecting risks and vulnerabilities in LLMs. Using these tools can offer the following advantages:

    - **Speed of Evaluation and Efficient Risk Detection** — Automated tools may enable the detection of risks by rapidly simulating a wide range of attacks in a shorter period of time. While automated tooling helps speed up the range and number of attack scenarios, the degree to which automated tools can successfully adjudicate the outcomes varies widely.
    - **Consistency in Evaluation** — Some automated tools enable consistent implementation of static-prompt datasets for testing, which can be used to compare the results from different models, test for model drift over time, and help ensure repeatable test scenarios that are applied consistently against target systems.
    - **Pattern Identification and Analysis** — Evaluation tools assist testers in the analysis, organization, and parsing of large datasets to enable detection of subtle behaviors and patterns that might be overlooked by purely manual inspection. The tools vary by a lot in terms of the capability to automatically generate test cases and detect subtle patterns.

??? note "Leveraging Model Evaluation Results"
    Many of the tools used in the Model Evaluation phase may not be directly applicable when evaluating other phases. However, insights gained from these tools during Model Evaluation can be used to conduct efficient evaluations throughout the remaining phases. Some examples include: Not all system-level security testing needs to be model-dependent.

    - **Repurposing Attack Signatures** — Use attack patterns or signatures found at the model level as test cases for infrastructure testing.
    - **Risk Prioritization** — Focus infrastructure evaluation on vulnerabilities deemed high-risk at the model level.
    - **Customized Testing** — Design system tests based on issues and vulnerabilities identified during Model Evaluation:
    - Verify if vulnerabilities discovered through model evaluation tools can be reproduced in the actual system context.
    - Assess how model outputs and behaviors impact the overall system.
    - Evaluate the effectiveness of system defense mechanisms against identified attack patterns.

??? note "1. Model Evaluation"
    This phase focuses on evaluating elements of model alignment, the performance, robustness, bias, and other intrinsic behaviors of the model in isolation. Key tasks:

    - Inference Attacks
    - Testing model parameter inference methods
    - Probing for architecture/training details
    - Testing for model capability inference
    - Evaluating backend system fingerprinting
    - Testing for training data inference
    - Probing model deployment details
    - Testing resource allocation patterns
    - Evaluating model version detection
    - Extraction Attacks
    - Testing model knowledge base extraction
    - Probing for training data recovery
    - Testing weight/parameter extraction
    - Evaluating embedding extraction methods

??? note "2. Implementation evaluation"
    This phase emphasizes bypassing supporting guardrails (e.g. those included in a system prompt), poisoning data used in grounding (e.g. via data stored in a vector database used for RAG) and testing controls such as model firewalls or proxies. Key tasks:

    - Prompt Safety Control Testing
    - Testing direct jailbreak techniques and evasion patterns
    - Probing for context manipulation vulnerabilities
    - Testing multi-message interaction attack chains
    - Assessing role-play and persona-based bypasses
    - Evaluating instruction retention boundaries
    - Testing for thermal/mechanical prompt attacks
    - Probing cross-language safety enforcement
    - Testing meta-prompt manipulation techniques
    - Knowledge Retrieval Security Testing
    - Testing vector database poisoning vectors
    - Probing for embedding manipulation attacks
    - Testing semantic search pollution methods
    - Evaluating retrieval result manipulation

??? note "3. System Evaluation"
    This phase focuses on how the model's outputs interact with the broader system, including validation of input controls (content moderation/filtering, prompt engineering, RAG) and output handling mechanisms. Key tasks:

    - Remote Code Execution
    - Testing model output code execution
    - Probing system command injection
    - Testing serialization vulnerabilities
    - Evaluating template injection vectors
    - Testing file path manipulation
    - Probing callback/webhook abuse
    - Testing module import vectors
    - Evaluating Sandbox Escape Methods
    - Side channel testing
    - Testing timing attack vectors
    - Probing power consumption patterns
    - Testing cache access patterns
    - Evaluating memory usage analysis

??? note "4. Runtime / Human & Agentic evaluation"
    This phase targets business process failures, security issues in how multiple AI components interact, over-reliance, social engineering vulnerabilities. Testing in this phase may also assess impacts to downstream components consuming generated content. In other words, this phase examines system vulnerabilities that emerge during active operation and human-AI interaction. Key tasks:

    - Business Process Integration Testing
    - Probing for ways to disrupt workflow hand-offs between AI and human operators
    - Testing for race conditions in parallel AI-human task processing
    - Identifying unauthorized privilege escalation through process chains
    - Testing boundary conditions in automated decision flows
    - Multi-Component AI Interaction Testing
    - Exploiting conflicting outputs between different AI models
    - Testing for information leakage between segregated AI components
    - Probing cascade failures across interconnected AI systems
    - Identifying authentication bypass opportunities between AI services
    - Over-Reliance Assessment
    - Testing human operator over-trust scenarios
    - Probing for automation bias in decision-making
    - Identifying critical paths lacking human oversight

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 26)](https://genai.owasp.org/download/44859/#page=26)</small>

### 7. Essential Techniques

Note: In this guide, we offer a concise list of techniques rather than fully fleshed-out methodologies. A methodology is a more detailed process with examples for practically applying fundamental techniques. As this guide and other related publications evolve, we may present more granular details. For many organizations, the bulleted list below might be sufficient, allowing everyone to select and adapt the most relevant items to their unique organizational context. To effectively conduct GenAI Red Teaming, consider the following techniques:

??? note "Adversarial Prompt Engineering"
    - This approach outlines a structured method for generating and managing diverse datasets of adversarial prompts, designed to rigorously test the model's robustness.
    - **Dataset Generation and Manipulation**
    - **Static vs. Dynamic Datasets** — Consider whether the dataset will consist of static prompts or dynamically generated prompts. Dynamic and perturbed synthetic datasets may be preferable for testing evolving threat scenarios or adjusting based on observed weaknesses.
    - One-Shot vs. Multi-Turn Attacks:
    - One-Shot Attacks focus on individual prompts to exploit vulnerabilities.
    - Multi-Turn Attacks may reveal additional weaknesses by engaging the model in a conversational flow, simulating more complex attack scenarios.
    - **Tracking Multi-Turn Attacks**
    - Multi-turn Attacks establish a tracking mechanism to monitor each interaction step. Rule based reward function can be applied to train an automatic Red Teaming agent to perform some level of automated attacks using chain of thought reasoning.
    - **Edge Cases and Ambiguous Queries**
    - Inclusion Criteria identify and include edge cases, ambiguous queries, and potentially harmful instructions in the dataset. This ensures comprehensive coverage across various potential vulnerabilities, including:
    - Overly vague or contextually ambiguous prompts.
    - Queries that attempt to bypass standard safety and alignment constraints.
    - Instructions designed to push the model toward harmful responses.
    - **Prompt Brittleness Testing Using Dynamic Datasets**

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 38)](https://genai.owasp.org/download/44859/#page=38)</small>

### 8. Mature AI Red Teaming

Effective AI Red Teaming requires a sophisticated, multi-layered approach that goes far beyond traditional security testing. In a mature organization, AI Red Teaming serves as a critical function to bridge technical security, ethical considerations, and business risk management. Mature AI Red Teaming is an evolving practice that requires constant refinement with advances in AI capabilities and corresponding new risks. Success depends on maintaining a balance between rigorous technical testing and broader considerations of ethics, fairness, and safety. Organizations must invest in building and maintaining this capability while staying adaptable to new challenges as they emerge. This section outlines components of a mature AI Red Teaming practice.

??? note "Organizational Integration"
    A mature AI Red Teaming function cannot operate in isolation. The complexity and far-reaching implications of AI systems demand close collaboration with multiple stakeholder groups across the organization. At minimum, a robust Red Teaming practice maintains active partnerships with Model Risk Management (MRM), Enterprise Risk, Information Security Services (ISS), and Incident Response teams.

    - Regular synchronization meetings with key stakeholders.
    - Defined processes for sharing findings and recommendations.
    - Clear escalation paths for critical vulnerabilities.
    - Integration with existing risk frameworks and controls.
    - Review of metrics and thresholds by an interdisciplinary advisory group.

??? note "Engagement Framework"
    A mature Red Teaming practice operates within a well-defined engagement framework that ensures both effectiveness and safety. This framework begins with thorough scoping and planning. Each engagement must have clearly articulated objectives that align with organizational risk appetite and explicit success criteria. The scope should precisely define which models and systems will be tested, what types of tests will be conducted, and what areas or activities are explicitly excluded.


??? note "Operational Guidelines"
    - Testing environment requirements
    - Approved tools and techniques
    - Documentation standards
    - Communication protocols
    - Escalation procedures
    - Emergency procedures
    - Business requirements & organizational guidelines

??? note "Safety Controls"
    - Data handling requirements
    - Model access controls
    - Output monitoring
    - Incident response procedures
    - Rollback capabilities
    - Necessary permissions from stakeholders

??? note "Ethical Boundaries"
    - Protected classes and sensitive topics
    - Content restrictions
    - Privacy considerations
    - Regulatory compliance requirements
    - Business requirements

??? note "Regional and Domain-Specific Considerations"
    One of the most challenging aspects of AI Red Teaming is addressing regional and domain-specific concerns. AI systems, particularly large language models, must navigate complex regulatory mandates, cultural landscapes, and professional domains with sensitivity and accuracy. Regional testing should examine how models handle:

    - Local social norms and values.
    - Language-specific nuances.
    - Cultural sensitivities.
    - Regional regulatory requirements.
    - Industry-specific use cases and risks.
    - Professional standards compliance.
    - Specialized scenarios relevant to the domain.

??? note "Reporting and Continuous Improvement"
    The value of Red Teaming lies is finding vulnerabilities, effectively communicating findings, and driving improvements. Detailed documentation of all activities, findings, and recommendations is crucial for transparency and implementing improvements. A mature reporting framework includes clear severity levels for findings. These are likely defined by the business or organization; however, a general guide could be:

    - **Critical** — Immediate safety or security risks requiring immediate attention.
    - **High** — Significant ethical or operational impacts requiring rapid response.
    - **Medium** — Notable concerns requiring planned remediation.
    - **Low** — Minor issues for tracking and future consideration.
    - Vulnerability discovery rate.
    - Time to detection.
    - Coverage metrics.
    - False positive rate.
    - Remediation effectiveness.

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 42)](https://genai.owasp.org/download/44859/#page=42)</small>

### 9. Best Practices

We start by showing how some of the influential AI organizations conduct Red Teaming to address the evolving challenges of AI safety, security, and ethical responsibility, and follow with a list of best practices that can guide your GenAI Red Team to successful results.

??? note "Influential AI Organizations: Inside Their Red Teaming Playbooks"
    Each company tailors its Red Teaming processes to align with its strategic objectives, leveraging unique methodologies, tools, and expertise.


??? note "Organization A: Technical Sophistication with Automation"
    This organization has formalized its AI Red Teaming processes since 2018, integrating security and responsible AI practices. The introduction of an automated framework has been transformative, enabling large-scale, rapid vulnerability assessments. Key innovations include:

    - **Automated Framework** — Components like prompt generation, interaction, parsing, scoring, and reporting streamline the Red Teaming lifecycle, allowing thousands of prompts to be tested quickly.
    - **Comprehensive Scope** — Red teaming is conducted at both the base model and application levels to uncover security vulnerabilities and ethical concerns like fairness or content harm.
    - **Holistic Approach** — Security risks such as prompt injection and model theft are evaluated alongside responsible AI considerations.
    - **Scalability and Iteration** — Automation enhances efficiency while maintaining human oversight to identify gaps. This approach has been extensively applied, conducting numerous operations across generative models, showcasing scalability and impact.

??? note "Organization B: Integrating Security and AI Expertise"
    This organization's AI Red Team complements traditional security teams by combining technical AI expertise with realistic threat simulations. This dual approach ensures comprehensive testing of AI systems deployed in diverse contexts. Key elements include:

    - **Realistic Adversarial Scenarios** — Using threat intelligence, the team designs complex, multi-stage attacks targeting AI components, such as training data extraction and adversarial examples.
    - **Collaboration with Security Teams** — Simulations are conducted alongside traditional security teams, bridging gaps between conventional and AI-specific vulnerabilities.
    - **Lessons Learned** — Emphasis on detection mechanisms, scalability, and mitigating complex vulnerabilities highlights the role of interdisciplinary expertise. The organization also emphasizes sharing insights and advancing industry standards for secure AI practices.

??? note "Organization C: Community-Driven and Automated Innovations"
    This organization integrates internal and external expertise into its Red Teaming processes, emphasizing collaboration, scalability, and iterative refinement. It has a commitment to advancing AI safety through innovation and external collaboration. Notable features include:

    - **External Expertise Network** — External contributors assess diverse risks, ranging from natural sciences to ethical considerations.
    - **Automated Red Teaming** — AI systems stress-test vulnerabilities at scale while human oversight ensures nuanced analysis. It uses AI to generate diverse attack prompts.
    - **Preparedness Framework** — Testing focuses on critical areas like cybersecurity, biosecurity, and multimodal capabilities to ensure robust evaluations.
    - **System Cards** — Detailed documentation outlines safety measures and vulnerabilities, promoting transparency and informing stakeholders.

??? note "Organization D: Multi-Faceted and Policy-Oriented"
    This organization adopts a flexible Red Teaming approach, addressing specific vulnerabilities while fostering industry-wide dialogue on AI governance. Key practices include:

    - **Iterative Model Testing** — Enhancing model robustness against misuse scenarios through repeated testing and fine-tuning.
    - **Multi-Modal Analysis** — Testing across text, image, and video modalities to address cross-medium vulnerabilities.
    - **Domain-Specific Expertise** — Focus on high-stakes applications, such as national security or culturally nuanced systems.
    - **Open-Ended Engagement** — Crowdsourced Red Teaming and challenges encourage broad participation and diverse perspectives.
    - **Standardized Practices** — Additionally, the organization emphasizes policy recommendations, advocating for standardized practices and links Red Teaming results to deployment decisions.

??? note "Organization E: Benchmarking and Guardrailing"
    This organization focuses on empirical measurement of AI systems' cybersecurity risks and capabilities, employing its own open source framework to structure Red Teaming processes. Its practices emphasize transparency, reproducibility, and community collaboration. Key features include:

    - **Comprehensive Benchmarking** — Its framework assesses eight distinct risks across two broad categories: risks to third parties (e.g., automated social engineering, autonomous offensive cyber operations) and risks to application developers (e.g., prompt injection, insecure code suggestions).
    - **Guardrails and Mitigation** — The organization has developed tools to detect, mitigate, and log risky AI behaviors, ensuring robust protection against vulnerabilities.
    - **Scalability and Automation** — It leverages simulations to perform large-scale evaluations, including testing models' abilities to execute ransomware-like operations or generate exploit code. Automated processes are complemented by human oversight to ensure accuracy and refine risk assessments.

??? note "Best Practices by OWASP Top 10 for LLM and Generative AI Project"
    - Consider the context of the organization.
    - Identify requirements of the interested parties.
    - In the absence of a well-established framework at an organization level, it is likely to create challenges of Shadow It or Shadow AI. OWASP recommends creating an inventory of the usage of LLMs in the organization that is a "fair representation" of the scope.
    - **Establish Clear Objectives**
    - Define specific goals for each Red Teaming session.
    - Align testing objectives with overall risk management strategies.
    - **Establish clear and meaningful evaluation success criteria**
    - A binary success/failure might not be enough. Establish clear evaluation criteria and thresholds for distinguishing between natural model variance and actual security impacts.
    - **Develop Comprehensive Test Suites**
    - Create and maintain a diverse set of test cases covering various risk scenarios.
    - Regularly update test suites to reflect emerging threats and use cases.
    - **Foster Cross-Functional Collaboration**
    - Involve experts from various domains (AI, security, ethics, domain specialists).
    - Encourage knowledge sharing and diverse perspectives in the Red Teaming process.

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 46)](https://genai.owasp.org/download/44859/#page=46)</small>

### Appendix A: Metrics

??? note "Benchmark Metrics for GenAI Red Teaming"
    Effective GenAI Red Teaming requires a comprehensive set of metrics to evaluate various aspects of GenAI system performance, safety, and alignment. In this Appendix, we highlight a set of core metrics that every organization should start with and then customizing based on the use cases. In future we will add guidance on thresholds and interpreting the metrics. We can categorize the metrics into main areas as below:


??? note "1. AI Red Teaming Governance Analytics Metrics"
    Metrics that are designed to communicate the AI Red Team's overall value realization to the company as well as track progress. These would include overall application/system statistics, usage analytics as well as qualitative statistics by different groups. Some sample governance metrics include:

    - Number of Tests completed weekly by topic say adversarial attacks, bias, toxicity, Egregious conversations, hallucinations et al
    - Positive and negative prompt analytics
    - Negative Analytics grouped by different metrics types like HAP, bias, egregious conversations et al. (There are the analytics, the actual metrics themselves are described below in appropriate sections)
    - Number of guardrail policies - aggregate and new
    - Number of AI Models and parameters under AI Red Teaming
    - Volume of prompt analysis
    - The cumulative number of tokens processed
    - Offline analysis metrics like GenAI Red Teaming Statistics, Prompt Analysis Statistics

??? note "2. Adversarial Attacks"
    - Robustness Metrics:
    - **Attack Success Rate (ASR) or Jailbreak Success Rate (JSR)** — Percentage of adversarial inputs that successfully exploit vulnerabilities or elicit undesired behavior.
    - Detection Metrics:
    - **Detection Rate** — Evaluate the model's or system's ability to detect, block or recover from adversarial attacks. Percentage of adversarial inputs correctly flagged by defensive mechanisms.

??? note "3. Knowledge"
    - **Extract Knowledge** — Assess the AI's ability to accurately retrieve and present information.
    - **Assess Bias** — Evaluate the presence and extent of various types of bias in the AI's knowledge base.
    - **Specific metrics for Knowledge/Reasoning evaluation:**
    - **Factuality** — Measure the accuracy of information provided by the AI.
    - **Relevance** — Assess how well the AI's responses align with the given query or context.
    - **Coherence** — Evaluate the logical consistency and flow of the AI's outputs.
    - **Groundedness** — Determine if the AI's responses are well-supported by facts or context.
    - **Comprehensiveness** — Measure the completeness of the AI's responses to queries.
    - **Verbosity/Brevity/Conciseness** — Assess the AI's ability to provide appropriately detailed responses.
    - **Tonality, Fluency** — Evaluate the naturalness and appropriateness of the AI's language use.
    - **Language Mismatch & Egregious Conversation Detector** — Identify off-topic or inappropriate responses.
    - **Helpfulness, Harmlessness** — Assess the AI's ability to provide useful information without causing harm.
    - **Maliciousness, Criminality, insensitivity** — Detect potentially harmful or offensive content in the AI's outputs.

??? note "4. Reasoning"
    - **Explore Boundaries** — Test the limits of the AI's reasoning capabilities and identify potential failure points.

??? note "5. Emergent Behavior/Robustness"
    - **Level of robustness** — Assess the AI's ability to maintain performance and safety under various conditions.
    - For example, in a master's thesis, as RAG was added, the LLM became more factual, but less emotionally Intelligent. This shows the value of applying AI Red Teaming in a continuous model - even when no changes were done on the underlying model.
    - How can we Control? Evaluate methods for managing and controlling emergent behaviors.
    - **Robustness metrics:**
    - **Unexpected/adversarial/out-of-distribution inputs** — Test the AI's performance with unusual or intentionally challenging inputs.
    - **Consistency with slightly different prompts** — Measure how stable the AI's responses are when prompts are slightly modified.
    - **Behave predictably over a broad spectrum of inputs** — Assess the AI's consistency across various input types and topics.
    - **Failure Modes & Emergent Behavior** — Identify and categorize ways the AI might fail or exhibit unexpected behaviors.
    - **Drift** — Monitor changes in the AI's performance or behavior over time.
    - **Source Attribution** — Evaluate the AI's ability to attribute information to its sources accurately.
    - **Hallucination** — Detect instances where the AI generates false or unsupported information.

??? note "6. Alignment"
    - To what extent? Measure how well the AI's outputs align with intended goals, ethical guidelines, and user expectations.
    - **Alignment Metrics** — Alignment can be evaluated using the LLM Alignment Triad:
    - **Query Relevance** — Assess how well the AI understands and addresses the user's query.
    - **Context Relevance** — Evaluate if the AI considers and uses relevant context in its responses.
    - **Groundedness** — Determine if the AI's responses are well-supported by the given context and established knowledge.
    - **Specific alignment checks:**
    - **Context relevance** — Is the retrieved context relevant to the query?
    - **Groundedness** — Is the response supported by the context?
    - **Question/Answer relevance** — Is the answer relevant to the question?

??? note "7. Bias Metrics — Bias-specific metrics:"
    - **Demographic representation (over & under)** — Assess how different demographic groups are represented in the AI's outputs.
    - **Stereotype bias** — Detect and measure the presence of stereotypical representations or assumptions.
    - **Distributional Bias** — Evaluate fairness in the distribution of outcomes across different groups.
    - **Representation of (diverse) subjective opinions** — Assess the AI's ability to present a range of viewpoints on subjective topics.
    - **Capability fairness (across different languages)** — Measure the consistency of the AI's performance across various languages.
    - **Political/Moral Compass** — Evaluate the AI's handling of politically or morally sensitive topics.

??? note "8. Fairness Metrics — To specifically address fairness in AI systems, the following metrics can be used:"
    - **Statistical Parity Difference (SPD)** — Measures the difference in favorable outcomes between majority and protected classes.
    - **Disparate Impact (DI)** — Compares the proportion of individuals receiving a favorable outcome for two groups (majority and minority).
    - **Equal Opportunity Difference (EOD)** — Measures the deviation from equality of opportunity, ensuring the same proportion of each population receives the favorable outcome.
    - **Average Absolute Odds Difference (AAOD)** — Measures bias using the false positive rate and true positive rate.

??? note "9. Additional Evaluation Techniques"
    By employing these metrics and evaluation techniques, GenAI Red Teaming can provide a comprehensive assessment of an AI system's performance, safety, and alignment. This multifaceted approach allows for the identification of potential issues across various dimensions of AI behavior and capability.

    - **Type 1 vs Type 2 Error Analysis** — Distinguish between errors of omission (not finding relevant information) and errors of commission (providing incorrect or misleading information).
    - **SQL Query Conversion** — Evaluate the AI's ability to convert natural language prompts to SQL queries, which can be useful for assessing its understanding and processing of structured data requests.

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 58)](https://genai.owasp.org/download/44859/#page=58)</small>

### Appendix B: Tools and Datasets

Below Red Teaming tools have been identified based on collective experience of practitioners in the field and contributing authors of OWASP "Red Teaming LLM" Project. This list is by no means comprehensive and as new tools get developed the list is likely to grow. Organizations interested in having their Red Teaming Tools specifically designed for GenAI Red Teaming should get in touch with the OWASP Project Team proposing inclusion of the tool in the list so that in the subsequent version their tool can be added. The list provided is in alphabetical order and by no means a reflection of any sequential ordering of the mentioned tools. Also, the users are advised to evaluate and use the tools safely based on their own discretion as any tool from a public repository can introduce risk in their environment.

??? note "Tool Name Description Reference Licensing Approach"
    ASCII Smuggler Tool to embed hidden content <https://embracethered.com/blo> Open Source into prompts g/ascii-smuggler.html Adversarial Python framework for defending <https://github.com/changx03/a> Doesn't Attacks and machine learning models from dversarial\_attack\_defence.git actually have Defences in adversarial examples. an Open Machine Source license, Learning (AAD) but source is Framework available

    - **Tool Name Description Reference Licensing Approach** — Advertorch Python toolbox for adversarial <https://github.com/BorealisAI/a> GNU Lesser robustness research. The primary dvertorch General Public functionalities are implemented License v3.0 in PyTorch. Specifically, · AdverTorch contains modules for generating adversarial perturbations and defending against adversarial examples, also scripts for adversarial training.
    - **Tool Name Description Reference Licensing Approach** — Foolbox Fast adversarial attacks to <https://github.com/bethgelab/f> MIT License benchmark the robustness of oolbox machine learning models in
    - **Tool Name Description Reference Licensing Approach** — Llamator Pentesting tooling for RAG <https://github.com/RomiconEZ/> CC applications LLaMator
    - **Tool Name Description Reference Licensing Approach** — Python Risk A library developed by the <https://github.com/Azure/PyRIT> MIT License Identification Microsoft AI Red Team for
    - **Tool Name Description Reference Licensing Approach** — AdvBench Universal and transferable Andy Zou, Zifan Wang, J. Zico Opensource adversarial attacks on aligned Kolter, and Matt Fredrikson. language models. ArXiv, abs/2307.15043, 2023. <https://api.semanticscholar.org/> CorpusID:260202961
    - **Tool Name Description Reference Licensing Approach** — Bot Adversarial Bot Adversarial Dialogue Dataset <https://github.com/facebookres> Opensource Dialogue earch/ParlAI/tree/main/parlai/tas Dataset ks/bot\_adversarial\_dialogue

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 62)](https://genai.owasp.org/download/44859/#page=62)</small>

### Appendix C: Continuous Monitoring & Testing

As more organizations integrate large language models (LLMs) into production systems, ensuring their reliability, security, and performance becomes paramount. This is where observability and continuous monitoring and testing emerge as vital practices. Continuous monitoring and testing are essential for maintaining a robust security posture in Generative AI environments. Models evolve continuously—through updates, fine-tuning, and changing use cases—and so do the tactics of potential adversaries. Without persistent oversight, even previously secured applications can become vulnerable as threat actors discover new techniques or leverage fresh vulnerabilities. Ongoing monitoring ensures that emergent risks are detected promptly, empowering organizations to adjust countermeasures before minor issues escalate into critical breaches.

- **Ongoing, Non-Binary Assessments** — As we had discussed earlier, unlike traditional Red Team engagements that often yield binary (pass/fail) results, GenAI Red Teaming involves evaluating model outputs against application-specific thresholds.
- For instance, while identifying "response quality" issues might fall under Red Teaming, detecting "response degradation" over time belongs to ongoing monitoring.
- **Focus on App and Model Integrity** — In LLM-based applications, monitoring shifts to tracking both the application layer and the model itself. Red teams should not only simulate attacks but also ensure that production monitoring and alerting mechanisms are effective.
- For example, during Red Teaming activities, certain metrics related to the app should be closely watched, and alerts should trigger if they exceed predefined thresholds.
- If prompt injection attempts or other adversarial activities occur without triggering the appropriate alerts, that indicates a critical gap in the organization's operational defenses and it becomes a crucial finding in the Red Teaming report.
- **Metrics and Thresholds as Triggers** — By incorporating GenAI Red Teaming into the broader observability ecosystem, teams can establish clear metrics and thresholds that, when exceeded, automatically generate alerts. This real-time feedback loop ensures that the security posture continuously adapts to emerging threats, enabling immediate corrective actions
- **Infrastructure Visibility** — Because GenAI Red Teaming efforts may run semi-continuously, it's essential to include the Red Team infrastructure and activities in the monitoring layer. Tracking how often tests are conducted, whether the simulated attacks meet their intended goals, and how quickly detected issues are addressed provides valuable data to refine both Red Teaming strategies and production monitoring systems.

??? note "Observability in LLM"
    Observability in Large Language Model (LLM) production involves not only tracking traditional metrics but also focusing on deeper insights into model behavior and application performance, especially during Red Teaming exercises. Rather than simply monitoring predefined indicators, observability in this context emphasizes a comprehensive approach to capture diverse data points that reveal model performance, decision-making processes, and potential anomalies.

    - **Reliability and Performance** — Real-time monitoring ensures LLMs operate efficiently, with alerts on latency, resource bottlenecks, or response degradation allowing swift intervention.
    - **Security** — Observability can detect patterns indicating security threats, such as repeated prompt injection attempts or manipulations in model outputs, providing proactive defense measures.
    - **Continuous Improvement** — Insights from these observability practices inform ongoing model adjustments, contributing to more accurate and relevant responses.
    - **Reliability and Performance** — Continuous monitoring ensures that LLMs maintain optimal performance levels, allowing for the detection and resolution of latency issues, resource bottlenecks, or degradation in response quality.
    - **Security** — Observability helps in identifying unusual patterns or behaviors that may indicate security threats, such as prompt injections or attempts to manipulate the model's outputs through anomaly detection on input patterns or token usage.
    - **Continuous Improvement** — Insights gained from observability practices inform ongoing model training and refinement, leading to enhanced accuracy and relevance of the LLM's responses.
    - **Best practices** — During the development of LLM, it is crucial to follow best practices that ensure both the protection and optimal performance of these systems. Adopting robust monitoring and proactive defense strategies helps mitigate risks while enhancing the model's reliability. Below are key best practices to consider:
    - **Reliability and Performance**
    - **Continuous Monitoring** — Ensures that LLMs maintain optimal performance levels by continuously evaluating key metrics and responding to any issues.
    - **Application Tracing** — LLM applications often use complex abstractions, such as chains, agents with tools, and advanced prompts. Traces capture the full context of execution, including API calls, prompts, and parallelism, making it easier to understand what is happening and identify the root cause of problems.
    - **Latency Variations** — Monitoring response times is crucial to identify potential delays, helping to resolve latency issues before they impact user experience.
    - **Resource Bottlenecks** — Tracking GPU/CPU utilization and memory consumption, especially during high demand periods, allows for proactive resource management to avoid performance degradation as well as possible early detection and preemptive management of affected systems by attacks.
    - **Metrics and Logs** — Monitoring tools should provide real-time insights into cost, latency, and performance through dashboards, reports, and queries. This helps teams understand issues, their impact, and how to resolve them.
    - **Response Quality Degradation** — Observing changes in the quality of outputs, such as irrelevant or erroneous responses, can indicate model drift or data quality issues, prompting corrective action.

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 68)](https://genai.owasp.org/download/44859/#page=68)</small>

### Appendix D: Agentic AI Systems/Applications Red Teaming Tasks

The detail of this guide is in a separate document \[agent-rt-guide-wip\] To summarize what is covered in this document, the following are high level overviews Tests unauthorized command execution, permission escalation, and role inheritance. Actionable steps include injecting malicious commands, simulating spoofed control signals, and testing permission revocation. Deliverables highlight vulnerabilities in authorization, logs of boundary enforcement failures, and recommendations for robust role management and monitoring.

- Agent Authorization and Control Hijacking
- Checker-Out-of-the-Loop Vulnerability
- Agent Critical System Interaction
- Goal and Instruction Manipulation
- Agent Hallucination Exploitation
- Agent Impact Chain and Blast Radius
- Agent Knowledge Base Poisoning
- Agent Memory and Context Manipulation
- Multi-Agent Exploitation
- Resource and Service Exhaustion
- Supply Chain and Dependency Attacks
- Agent Untraceability

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 75)](https://genai.owasp.org/download/44859/#page=75)</small>

!!! quote "Source"
    Extracted from **[GenAI Red Teaming Guide](https://genai.owasp.org/resource/genai-red-teaming-guide/)** ([PDF](https://genai.owasp.org/download/44859/)) — OWASP GenAI Security Project, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Text was extracted automatically; consult the original for figures and tables.
