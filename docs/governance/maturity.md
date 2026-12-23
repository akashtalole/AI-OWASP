---
title: OWASP AI Maturity Assessment (AIMA)
description: The 24 practices of the OWASP AI Maturity Assessment, with their objectives and the self-assessment questions for each maturity level.
---

# :material-stairs-up: OWASP AI Maturity Assessment (AIMA)

<p class="lead" style="--accent:#f08c00">The [OWASP AI Maturity Assessment (AIMA)](https://owasp.org/projects/ai-maturity-assessment) v1.0 (2025-08-11) adapts OWASP SAMM to AI: 8 domains, 24 practices, each assessed in two streams at three levels. Use it to measure where your AI security and responsible-AI practice stands, set targets, and plan the work between them.</p>

[:material-view-dashboard-variant-outline: Take the self-assessment](https://akashtalole.github.io/AI-OWASP/grc.html?tab=maturity){ .md-button .md-button--primary } [AIMA v1.0 (PDF)](https://raw.githubusercontent.com/OWASP/www-project-ai-maturity-assessment/main/releases/V1/OWASP-AIMA_V1.pdf){ .md-button }

## How scoring works

Each practice has two **streams** (for example, *Strategy Alignment* and *Metric Management*) and three **maturity levels**. Every level of every stream has one question, answered Yes or No:

- A practice is at **level 1** when both level 1 questions are Yes, at **level 2** when both level 1 and both level 2 questions are Yes, and so on.
- A **+** (for example *1+*) records that some questions of the next level are already Yes.
- Set a **target level** for each practice from your risk and obligations. The gap between them is the work plan; the questions you have not yet answered Yes say what the work is.

The self-assessment in the explorer keeps your answers and targets in the browser, charts them by practice, lists the questions that close each gap, and feeds the [governance report](https://akashtalole.github.io/AI-OWASP/grc.html?tab=report).

## The model at a glance

| Domain | Practices | Streams assessed |
|---|---|---|
| **Responsible AI** | [Ethical Values and Societal Impact](#ethical-values-and-societal-impact)<br>[Transparency and Explainability](#transparency-and-explainability)<br>[Fairness and Bias](#fairness-and-bias) | Impact Assessment Procedures · Ethical Decision-Making Framework<br>Explainability Mechanisms · Transparency Reporting and Communication<br>Bias Identification and Assessment · Bias Mitigation Strategies |
| **Governance** | [Strategy and Metrics](#strategy-and-metrics)<br>[Policy and Compliance](#policy-and-compliance)<br>[Education and Guidance](#education-and-guidance) | Strategy Alignment · Metric Management<br>Policy Development · Compliance Management<br>AI Security Training · Awareness and Communication |
| **Data Management** | [Data Quality and Integrity](#data-quality-and-integrity)<br>[Data Governance and Accountability](#data-governance-and-accountability)<br>[Data Training](#data-training) | Quality Assurance Procedures · Data Integrity Controls<br>Data Governance Structures · Accountability and Compliance Monitoring<br>Dataset Management (Accuracy, Consistency, Curation) · Monitoring & Compliance (Security, Licensing, Ethical Use) |
| **Privacy** | [Data Minimization and Purpose Limitation](#data-minimization-and-purpose-limitation)<br>[Privacy by Design and Default](#privacy-by-design-and-default)<br>[User Control and Transparency](#user-control-and-transparency) | Data Minimization Practices · Purpose Limitation Controls<br>Privacy by Design Procedures · Default Privacy Settings and Controls<br>User Transparency Mechanisms · User Control Mechanisms |
| **Design** | [Threat Assessment](#threat-assessment)<br>[Security Architecture](#security-architecture)<br>[Security Requirements](#security-requirements) | Threat Identification · Threat Mitigation<br>Secure Model Deployment · Architectural Compliance<br>Requirements Definition · Requirements Verification |
| **Implementation** | [Secure Build](#secure-build)<br>[Secure Deployment](#secure-deployment)<br>[Defect Management](#defect-management) | Process-Oriented · Technical Controls<br>Process-Oriented · Technical Controls<br>Process-Oriented · Technical Controls |
| **Verification** | [Security Testing](#security-testing)<br>[Requirement-based Testing](#requirement-based-testing)<br>[Architecture Assessment](#architecture-assessment) | Conduct Security Assessments · Measure and Improve Security<br>Define and Execute Testing · Measure and Improve Testing<br>Conduct Architecture Reviews · Measure and Improve Architecture |
| **Operations** | [Incident Management](#incident-management)<br>[Event Management](#event-management)<br>[Operational Management](#operational-management) | Incident Response Preparedness · Continuous Improvement and Reporting<br>Detection & Alerting · Response & Continuous Learning<br>System Monitoring & Maintenance · Security & Compliance Management |

## Responsible AI

### Ethical Values and Societal Impact

Ethical values are fundamental in the design, development and implementation of Artificial Intelligence systems. As AI technologies increasingly influence various aspects of society and the world we live in, it is critical to ensure that these systems are in line with ethical values such as the centrality of the Human Being, the Well-Being of the Human Being, respect for Human Rights, compliance with the Law, respect for the Environment.

**Objectives**

- Promote Human-Centric: AI must be conceived, designed, developed and used as a tool to serve the human being.
- Support Human Well-Being: AI's ultimate goal is the improvement of Human well-being.
- Safeguard Fundamental Rights: AI must always respect, protect and promote the rights of the human being, as a person and as a community.
- Ensure Rule of Law: AI must always comply with existing and applicable laws and regulations.
- Secure Environmental Protection: AI must promote environmental sustainability and the well-being of ecosystems throughout their life cycle.
- Encourage Stakeholder Engagement: Involve diverse stakeholders in the design, development and evaluation of AI systems to reflect a broad range of perspectives and values.

| Level | Impact Assessment Procedures | Ethical Decision-Making Framework |
|---|---|---|
| 1 | Is there informal awareness of the potential ethical and societal impacts of AI systems? | Are ethical considerations occasionally discussed in an informal manner? |
| 2 | Have formal processes been established to assess AI's ethical and societal impacts? | Is there an established framework guiding ethical decision-making for AI systems? |
| 3 | Are impact assessments systematically integrated into all AI projects, continuously reviewed, and updated? | Is ethical decision-making fully embedded in organizational processes, consistently guiding AI development and deployment? |

### Transparency and Explainability

Transparency and explainability are essential components of trustworthy AI systems. Transparency involves openly sharing information about how AI systems operate, including their design, data sources, and decision-making processes. Explainability focuses on providing clear and understandable reasons for AI decisions, enabling stakeholders to comprehend, trust, and effectively interact with these systems.

**Objectives**

- Enhance Trust and Accountability: Ensure that stakeholders can understand and trust AI decisions, fostering confidence in AI systems.
- Facilitate Regulatory Compliance: Meet legal and ethical standards by providing clear explanations for AI-driven outcomes.
- Enable Effective Oversight: Allow for monitoring and auditing of AI systems to detect and correct errors or biases.
- Improve User Engagement: Empower users to make informed decisions by understanding how AI systems arrive at specific outcomes.
- Support Continuous Improvement: Use insights from explanations to refine AI models and processes, enhancing performance and fairness over time.

| Level | Explainability Mechanisms | Transparency Reporting and Communication |
|---|---|---|
| 1 | Are there informal efforts to explain AI outputs or decisions when requested? | Is communication about AI systems’ workings sporadic or reactive? |
| 2 | Are formal explainability mechanisms in place for critical AI models or systems? | Are transparency and explanations regularly documented and shared internally? |
| 3 | Are advanced, comprehensive explainability techniques consistently applied across all AI systems? | Is there proactive external reporting and open communication regarding AI transparency? |

### Fairness and Bias

Fairness and bias practices make sure everyone involved in AI work - designers, developers, deployers, and the people making rules - actively tries to spot and fix unwanted biases in data, algorithms and results. Technical fixes like debiasing algorithms and fairness metrics matter but aren't enough on their own. We need organizational structures too - clear roles, policies and ways to learn - that turn ethical AI principles into everyday decisions.

**Objectives**

- Raise Organization-Wide Fairness Awareness: Ensure that developers, data scientists, product managers, executives, and procurement teams understand common bias sources (data imbalance, label bias, proxy variables) and the business, legal, and reputational risks they pose.
- Define Role-Specific Fairness Requirements: Document clear fairness criteria for each role: data stewards must perform representativeness checks; modelers must run statistical parity and equalized odds tests; product owners must evaluate user-impact scenarios and disparate outcomes.
- Embed Standardized Assessment Toolkits: Roll out open-source frameworks and explainability libraries into CI/CD pipelines to automate bias detection and reporting at key development milestones.
- Establish Fairness Governance Forums: Convene cross-functional councils— including legal, ethics, UX, and impacted community representatives—to review high-risk models, adjudicate trade-offs, and approve remediation plans before production deployment .
- Measure & Iterate on Fairness Outcomes: Track fairness KPIs (e.g., demographic parity difference, false positive/negative rate gaps) through dashboards; conduct regular bias audits and red-teaming exercises to surface emergent issues, then refine policies, training, and tooling accordingly

| Level | Bias Identification and Assessment | Bias Mitigation Strategies |
|---|---|---|
| 1 | Is there initial awareness and informal identification of potential biases in AI systems? | Are any informal or ad hoc bias mitigation steps currently in place? |
| 2 | Are systematic procedures established to regularly identify and assess biases in AI models? | Are defined mitigation strategies implemented and periodically reviewed? |
| 3 | Is bias assessment integrated systematically across all AI lifecycle stages and audited regularly? | Are proactive mitigation practices continuously monitored and refined across AI deployments? |


## Governance

### Strategy and Metrics

The Strategy & Metrics practice sits at the foundation of AI-security governance. Its purpose is to make sure the organization knows where it is going with AI security (the strategy) and how it will know it is getting there (the metrics). By defining a clear, business-aligned AI-security strategy and pairing it with objective, repeatable measures of success, leaders gain the insight needed to allocate resources, manage risk, and demonstrate return on investment.

**Objectives**

- Strategic Alignment: Align AI Security Strategy with organizational business goals and risk management.
- Metrics and Value Tracking: Define and Track AI Security Metrics that guide improvements and demonstrate value.
- Continuous Improvement: Ensure Continuous Improvement of AI security practices through iterative reviews.

| Level | Strategy Alignment | Metric Management |
|---|---|---|
| 1 | Is there an initial AI strategy documented, even informally? | Are there any metrics informally tracked related to AI initiatives? |
| 2 | Has the AI strategy been formally defined and communicated to stakeholders? | Are defined metrics regularly reviewed and communicated within the organization? |
| 3 | Is the AI strategy integrated into the organization's broader business strategy and iteratively refined? | Are metrics systematically analyzed to drive improvements and decision-making processes? |

**On this site:** [GRC programme](https://akashtalole.github.io/AI-OWASP/grc.html?tab=program) · [Monitor metrics](https://akashtalole.github.io/AI-OWASP/monitor.html)

### Policy and Compliance

The Policy & Compliance practice translates high-level AI-security and Responsible-AI principles into concrete rules and oversight mechanisms. By formalizing AI-specific policies—and continuously verifying that systems, data, and processes comply with internal standards and external regulations—organizations reduce legal exposure, safeguard user trust, and uphold ethical commitments.

**Objectives**

- Define and Maintain AI-Specific Policies & Standards that cover security, privacy, ethics, and quality across the AI lifecycle.
- Ensure and Demonstrate Compliance with applicable laws, regulations, and internal governance requirements.
- Drive Continuous Policy Improvement through regular reviews, monitoring, and automation of enforcement and assurance activities.

| Level | Policy Development | Compliance Management |
|---|---|---|
| 1 | Is there an awareness or initial informal policy for AI usage within the organization? | Is there basic awareness of compliance needs relevant to AI (e.g., GDPR, ethical guidelines)? |
| 2 | Has a formal AI policy been established and clearly communicated to all relevant stakeholders? | Are compliance requirements identified, documented, and regularly reviewed to ensure alignment with AI-specific regulations? |
| 3 | Is the AI policy consistently enforced and reviewed regularly for relevance, accuracy, and alignment with organizational goals and external standards? | Is compliance management applied through formal mechanisms into daily operations, with proactive management of compliance risks and regular audits? |

**On this site:** [Framework crosswalk](https://akashtalole.github.io/AI-OWASP/grc.html?tab=frameworks) · [Regulations](https://akashtalole.github.io/AI-OWASP/grc.html?tab=regulations) · [Governance checklist](https://akashtalole.github.io/AI-OWASP/grc.html?tab=checklist)

### Education and Guidance

The Education & Guidance practice ensures that everyone who influences an AI system—developers, data scientists, product managers, executives, risk officers, even procurement—understands their security, privacy, and ethical responsibilities. Good intentions alone do not create secure or trustworthy AI; people need the right knowledge, tools, and decision-making frameworks at the right moments.

**Objectives**

- Raise AI-Security and Responsible-AI Awareness across all roles that design, build, deploy, or oversee AI.
- Provide Role-Specific Training and Resources that are actionable, current, and aligned with policy and risk priorities.
- Measure Learning Effectiveness and Continuously Improve curricula, guidance, and tooling based on feedback and emerging challenges.

| Level | AI Security Training | Awareness and Communication |
|---|---|---|
| 1 | Is there initial informal training or general awareness about AI security risks within the organization? | Is communication about AI security risks sporadic or ad hoc? |
| 2 | Are formal training programs on AI security established, targeting key stakeholders and teams? | Is there regular communication about AI security best practices and updates across the organization? |
| 3 | Are AI security training programs regularly updated, mandatory, and effectively tailored for different roles and responsibilities? | Is there an established culture of proactive communication, continuous awareness, and engagement around AI security throughout the organization? |

**On this site:** [OWASP training labs](https://akashtalole.github.io/AI-OWASP/projects.html?g=lab) · [OWASP Cheat Sheets for AI](../cheat-sheets.md)


## Data Management

### Data Quality and Integrity

In the context of AI readiness, data quality and data integrity are foundational pillars that determine the effectiveness, reliability, and trustworthiness of AI systems. AI models are only as good as the data they are trained on. High-quality data ensures that models learn meaningful patterns, produce accurate predictions, and adapt well to changing environments.

**Objectives**

- Establish Data Fitness for Advanced AI Systems: Ensure organizational data assets meet the stringent requirements for training, fine-tuning, and operating LLMs and agentic AI systems, including breadth, depth, freshness, and minimal noise or bias.
- Enable Scalable and Trustworthy AI Deployment: Create a consistent foundation where AI models, including autonomous agents, can safely consume, reason over, and act upon data without human intervention compromising operational integrity.
- Identify and Prioritize Risk Areas: Detect gaps in data sourcing, governance, and lifecycle management that could expose AI systems to risks such as model drift, data poisoning, decision errors, or compliance failures.

| Level | Quality Assurance Procedures | Data Integrity Controls |
|---|---|---|
| 1 | Are there informal or ad hoc processes to ensure basic data quality? | Are initial integrity checks occasionally performed on data? |
| 2 | Are formalized data quality procedures defined and regularly executed? | Are consistent data integrity controls systematically applied and reviewed? |
| 3 | Is data quality management embedded throughout the data lifecycle and continuously improved? | Are advanced integrity controls proactively monitored and refined across all datasets? |

**On this site:** [GenAI Data Security risks](https://akashtalole.github.io/AI-OWASP/catalog.html?l=dsgai)

### Data Governance and Accountability

As organizations accelerate their adoption of AI, especially advanced systems such as Large Language Models (LLMs) and Agentic AI — the need for robust data governance and accountability becomes paramount. Governance ensures that data used in AI systems is properly managed, secure, compliant, and fit for purpose while defined accountability ensures that stakeholders take responsibility for how data is used, models are built, and decisions are made.

**Objectives**

- The objectives of assessing Data Governance and Accountability within AI maturity are to:
- Establish Policy Control: Ensure the organization has formal, enforceable data and AI governance policies, including roles, rules, and standards aligned with enterprise risk posture and regulatory requirements.
- Enable Traceability and Oversight: Provide full lineage and traceability across datasets, models, and decisions, enabling effective auditability and root cause analysis for AI-driven outcomes.
- Define Ownership and Stewardship: Clearly assign data and model ownership across teams, including responsibilities for stewardship, model explainability, bias monitoring, and error handling.
- Scale Governance for Modern AI: Evolve data governance models to accommodate dynamic, unstructured, and third-party data sources as well as continuous learning systems like LLMs and agentic frameworks.

| Level | Data Governance Structures | Accountability and Compliance Monitoring |
|---|---|---|
| 1 | Is there initial awareness or informal processes in place for data governance? | Are basic accountability measures occasionally discussed informally? |
| 2 | Are formal governance structures and responsibilities clearly defined and communicated? | Are accountability and compliance regularly reviewed through structured assessments? |
| 3 | Is data governance systematically integrated into organizational operations, continuously reviewed, and optimized? | Is comprehensive accountability proactively managed, regularly audited, and documented? |

**On this site:** [Data Security Risks (DSGAI 2026)](../data-security/dsgai/index.md)

### Data Training

High-quality training data is the backbone of effective AI systems. As organizations scale the use of AI, especially with Large Language Models (LLMs) and Agentic AI, ensuring the accuracy, security, and compliance of training datasets becomes critical. Poorly managed data can introduce bias, hallucinations, or model drift, undermining model performance and trust. Data training readiness goes beyond initial dataset collection.

**Objectives**

- The objectives of assessing Data Training within an AI maturity model are to:
- Ensure Fitness for Purpose: Validate that training data is accurate, representative, labeled appropriately, and aligned with the use case and model type (e.g., LLMs, multi-agent systems).
- Mitigate Risk and Bias: Monitor training data for bias, drift, imbalances, or toxic content, reducing the risk of unintended or unethical AI behavior.
- Enable Secure and Ethical Use: Ensure all datasets comply with privacy laws, licensing terms, and internal ethical AI standards, especially when using third-party or user-sourced data.
- Support Continuous Improvement: Establish feedback loops to evolve datasets based on real-world performance, model errors, and evolving domain needs.
- Maintain Transparency and Auditability: Enable clear traceability of data origins, transformations, and usage throughout the training pipeline to support audits and regulatory inquiries.

| Level | Dataset Management (Accuracy, Consistency, Curation) | Monitoring & Compliance (Security, Licensing, Ethical Use) |
|---|---|---|
| 1 | Is training data gathered informally, with minimal consistency or curation standards? | Are there minimal or no compliance checks for third-party data usage? |
| 2 | Are standardized processes for dataset collection and labeling formally defined? | Are compliance and ethical standards regularly reviewed for external datasets? |
| 3 | Is data preparation fully automated, consistently maintained, and regularly evaluated and adjusted? | Is monitoring of datasets for security, licensing, and ethical use systematically implemented and regularly audited? |


## Privacy

### Data Minimization and Purpose Limitation

The Privacy practice addresses the critical need to safeguard personal and sensitive information used by AI systems. AI's reliance on extensive datasets amplifies privacy risks, such as inadvertent disclosure of personal details, unauthorized profiling, and potential misuse of data. Proactive privacy management is essential not only for regulatory compliance but also for maintaining user trust.

**Objectives**

- Data Minimization: Ensure data minimization by collecting and processing only necessary data.
- Purpose Limitation: Limit data use strictly to clearly defined and communicated purposes.
- Proactive Privacy: Embed privacy measures proactively throughout the AI lifecycle.

| Level | Data Minimization Practices | Purpose Limitation Controls |
|---|---|---|
| 1 | Is there basic awareness and informal processes around data minimization? | Are data collection purposes informally discussed or inconsistently documented? |
| 2 | Are formal procedures established to regularly review and minimize data collection? | Are explicit purposes clearly defined, communicated, and regularly reviewed? |
| 3 | Is data minimization proactively embedded into data collection practices across all operations? | Are stringent purpose limitation controls systematically enforced and audited? |

### Privacy by Design and Default

Privacy by Design and Default (PbD&D) is a foundational principle for building trustworthy and compliant digital systems. It helps organizations assess and evolve their privacy practices from reactive to proactive implementation. It emphasizes integrating privacy into both governance frameworks and technical workflows. The objective is to ensure privacy is not an afterthought but a core design feature across the entire lifecycle.

**Objectives**

- Privacy by Design: Embed privacy principles into system design and development from the outset, rather than addressing them post-deployment.
- Governance and Accountability: Establish clear roles, policies, and accountability for privacy management across teams and functions.
- Enablement through Tools and Patterns: Equip engineering and design teams with reusable tools, patterns, and frameworks to implement privacy by default.
- Pipeline Integration: Integrate privacy assessments and controls into development pipelines, CI/CD workflows, and governance reviews.
- Continuous Privacy Improvement: Continuously monitor, measure, and improve privacy effectiveness using KPIs and automation.

| Level | Privacy by Design Procedures | Default Privacy Settings and Controls |
|---|---|---|
| 1 | Is there initial awareness or informal consideration of privacy aspects during AI design? | Are default privacy settings informally considered in AI systems? |
| 2 | Are formal privacy by design procedures integrated into AI development processes? | Are default privacy controls systematically implemented and documented? |
| 3 | Is privacy by design fully embedded and iteratively refined across the entire AI lifecycle? | Are comprehensive default privacy settings proactively managed and regularly audited? |

### User Control and Transparency

User Control and Transparency are essential pillars of responsible AI and digital product design. They ensure users understand how their data is used and have meaningful agency over that use. This maturity model guides organizations in progressing from minimal disclosure to embedded, proactive transparency and user empowerment. It emphasizes both governance structures and practical implementation in design and engineering workflows.

**Objectives**

- User Information Transparency: Provide users with clear, accessible, and timely information about how their data and AI-powered features operate.
- User Control and Consent: Enable meaningful user control over data use, personalization, consent, and algorithmic decisions.
- Governance for User Engagement: Establish governance policies that define standards for disclosure, consent, and user engagement.
- Design Enablement for Transparency: Equip product and engineering teams with design patterns, APIs, and UI components to support transparency and control.
- Feedback-Driven Improvement: Continuously evaluate and improve user-facing transparency mechanisms through metrics and user feedback.

| Level | User Transparency Mechanisms | User Control Mechanisms |
|---|---|---|
| 1 | Is there basic, informal communication to users regarding data use and AI operations? | Are informal processes in place to occasionally respond to user data control requests? |
| 2 | Are clear, formal transparency practices regularly provided to users regarding AI data usage? | Are structured mechanisms in place to facilitate user control over personal data? |
| 3 | Is comprehensive transparency proactively maintained, with ongoing user communication and updates? | Are advanced user control mechanisms fully integrated, continuously improved, and audited for effectiveness? |


## Design

### Threat Assessment

The Threat Assessment practice addresses unique security, ethical, and operational risks associated with Large Language Models. Given their dynamic nature and extensive interaction with end-users, LLMs introduce specific vulnerabilities such as prompt injection, data leakage, and harmful or unethical outputs.

**Objectives**

- LLM-Specific Threat Mitigation: Identify and mitigate threats unique to LLMs (e.g., OWASP Top 10 for LLM Applications).
- Mitigation Strategies: Align mitigation strategies with organizational values and compliance goals.
- Security Governance: Integrate threat insights into broader AI governance and oversight processes.

| Level | Threat Identification | Threat Mitigation |
|---|---|---|
| 1 | Is there basic awareness or informal identification of threats specific to AI systems? | Are informal threat mitigation strategies occasionally discussed or implemented? |
| 2 | Are threats systematically identified and documented for AI systems? | Are documented mitigation strategies developed and periodically reviewed? |
| 3 | Is comprehensive threat assessment consistently performed and integrated across AI lifecycle? | Are proactive and comprehensive mitigation strategies continuously implemented and refined? |

**On this site:** [Threat-model builder](https://akashtalole.github.io/AI-OWASP/assess.html) · [Risk board](https://akashtalole.github.io/AI-OWASP/board.html)

### Security Architecture

The Security Architecture for AI practice focuses on designing and implementing robust, secure infrastructure specifically tailored for deploying and monitoring artificial intelligence systems. AI systems, due to their complexity, evolving threat landscape, and dynamic operational characteristics, require tailored architectural safeguards to mitigate vulnerabilities, ensure reliable operation, and enable rapid incident response.

**Objectives**

- Secure Infrastructure and Monitoring: Design secure infrastructure for AI deployment and continuous monitoring.
- Realtime threat detection: Embed secure deployment patterns and monitoring mechanisms to enable real-time threat detection and rapid incident response.
- Secure Workloads: Ensure infrastructure resilience and integrity by mitigating vulnerabilities and supporting continuous, secure operation of AI workloads.

| Level | Secure Model Deployment | Architectural Compliance |
|---|---|---|
| 1 | Is initial security awareness or informal consideration present in AI deployment? | Are informal checks occasionally performed to ensure architectural compliance? |
| 2 | Are formal procedures established for secure AI model deployment? | Are regular architectural compliance reviews systematically conducted? |
| 3 | Is secure deployment consistently enforced, continuously refined, and fully integrated? | Is comprehensive architectural compliance proactively managed and regularly audited? |

**On this site:** [Risk board](https://akashtalole.github.io/AI-OWASP/board.html) · [Cloud controls](https://akashtalole.github.io/AI-OWASP/cloud.html)

### Security Requirements

The Security Requirements practice ensures that AI systems are designed with clear, comprehensive guidelines addressing ethical, legal, and technical risks. Unlike traditional software, AI systems introduce unique challenges, including ethical considerations, compliance with emerging regulations, and vulnerabilities arising from complex data dependencies and model behaviors.

**Objectives**

- Risk-Based Requirement Definition: Define explicit requirements to address ethical, legal, and technical AI risks.
- Secure by Design: Integrate security considerations early in the AI system design lifecycle.
- Compliance with regulations: Ensure compliance with emerging AI regulations and governance standards.

| Level | Requirements Definition | Requirements Verification |
|---|---|---|
| 1 | Are security requirements informally identified or sporadically documented? | Are informal verification processes occasionally applied to security requirements? |
| 2 | Are security requirements formally documented, clearly defined, and consistently communicated? | Are systematic verification procedures regularly conducted to ensure requirements are met? |
| 3 | Are security requirements continuously improved and fully integrated across AI projects? | Are comprehensive and proactive verification mechanisms consistently enforced and audited? |

**On this site:** [OWASP AISVS](https://akashtalole.github.io/AI-OWASP/projects.html?q=aisvs) · [Control families](https://akashtalole.github.io/AI-OWASP/controls.html)


## Implementation

### Secure Build

Secure Build practices form the foundation for trustworthy AI by ensuring that risks are addressed early—during model selection, development, and integration. Unlike traditional software builds, AI systems depend on data quality, third-party model provenance, and probabilistic behaviors that must be explicitly controlled. A secure build process incorporates defensible supply chain decisions, ethical considerations, and reproducible configurations.

**Objectives**

- Promote Secure Foundations: Ensure responsible sourcing, secure coding, and defensible supply chain decisions are embedded in build practices.
- Establish Model Accountability: Verify licensing, purpose alignment, and robustness for all models before integration.
- Automate Trust Checks: Incorporate reproducibility, adversarial robustness, and validation into automated pipelines.

| Level | Process-Oriented | Technical Controls |
|---|---|---|
| 1 | Are there basic informal practices for secure building of AI systems? | Is security tooling or automation occasionally used in the build process? |
| 2 | Are formal, systematic build security procedures documented and consistently applied? | Is security tooling regularly integrated into the build pipeline? |
| 3 | Is secure build methodology fully integrated, continuously monitored, and regularly improved? | Are advanced tooling and automation fully embedded and continuously enhanced in the build process? |

**On this site:** [Secure AI-generated code](https://akashtalole.github.io/AI-OWASP/sdlc.html?view=code)

### Secure Deployment

Secure deployment of AI requires organizations to recognize that models do not behave as static software artifacts but evolve over time. Therefore, deployment strategies must account for model drift, environmental changes, and real-world adversarial conditions. Continuous operational monitoring and governance are vital to ensure that deployed AI systems remain effective, fair, and secure throughout their lifecycle.

**Objectives**

- Establish clear documentation and traceability for AI model configurations, environments, and runtime dependencies to support operational visibility.
- Implement structured approval workflows and rollback procedures to ensure safe, auditable, and accountable AI deployments.
- Secure deployed AI assets by enforcing access controls, logging access events, and encrypting sensitive model data.
- Integrate legal and regulatory compliance into deployment pipelines through automated checks and continuous documentation readiness.
- Enhance resilience and reliability by detecting model drift, monitoring for hallucinations, and triggering real-time alerts during high-risk behavior.

| Level | Process-Oriented | Technical Controls |
|---|---|---|
| 1 | Are there informal or ad hoc processes for securely deploying AI systems? | Are basic technical controls occasionally implemented during deployment? |
| 2 | Are formal processes defined and consistently followed for secure deployment of AI systems? | Are standard technical controls systematically implemented and regularly reviewed? |
| 3 | Is secure deployment methodology fully integrated, continuously monitored, and regularly improved? | Are advanced technical controls proactively managed and audited during deployment? |

**On this site:** [Azure and AWS controls](https://akashtalole.github.io/AI-OWASP/cloud.html)

### Defect Management

Effective defect management in AI systems demands more than traditional bug tracking. It must extend to monitoring for ethical failures (e.g., biased outputs), reliability issues (e.g., hallucinations), and security vulnerabilities (e.g., model inversion attacks). Additionally, organizations should aim for proactive identification of emerging risks through user feedback, anomaly detection, and adaptive testing strategies that evolve alongside the deployed AI solutions.

**Objectives**

- Defect and Failure Tracking: Create systematic approaches to identify, categorize, and track AI-specific defects and failure modes across the entire model lifecycle.
- Maturity-Based Capability Building: Develop organizational capabilities from basic monitoring to advanced automated response systems through structured maturity levels.
- Human-Automation Balance: Balance human-driven process improvements with automated technical solutions for comprehensive AI quality coverage.
- Predictive Quality Assurance: Transition from reactive issue handling to predictive quality assurance through advanced analytics and automated monitoring.
- Closed-Loop Learning Systems: Establish closed-loop systems that learn from defects and automatically enhance model performance and quality processes.

| Level | Process-Oriented | Technical Controls |
|---|---|---|
| 1 | Are defect tracking processes informally applied or inconsistently documented? | Are basic technical methods occasionally used to identify and resolve defects? |
| 2 | Are defect tracking processes systematically implemented and regularly documented? | Are technical methods consistently applied and regularly reviewed to manage defects? |
| 3 | Are defect tracking processes fully integrated, proactively managed, and continuously refined? | Are advanced technical controls fully embedded and continuously enhanced in defect management? |


## Verification

### Security Testing

The Security Testing practice is essential for proactively identifying and mitigating security vulnerabilities in AI systems. By systematically performing specialized security assessments tailored for AI, organizations can strengthen their defense against evolving threats such as adversarial attacks, model poisoning, and robustness failures. These security tests ensure AI systems operate safely, securely, and ethically.

**Objectives**

- Adversarial Testing: Identify vulnerabilities through targeted adversarial testing.
- Model Resilience: Ensure resilience against model poisoning and robustness failures.
- Security-Driven Improvement: Foster continuous improvement in AI security practices based on security insights.

| Level | Conduct Security Assessments | Measure and Improve Security |
|---|---|---|
| 1 | Are basic security assessments occasionally conducted informally on AI systems? | Is there informal measurement and basic improvement of security practices? |
| 2 | Is there a systematic approach documented for conducting regular security assessments on AI systems? | Are security practices measured consistently, with improvements periodically implemented? |
| 3 | Are security assessments fully integrated, regularly performed, and subject to ongoing refinement? | Are security metrics comprehensively used to drive continuous improvement and regularly audited? |

**On this site:** [GenAI Red Teaming Guide](../red-teaming/red-teaming-guide.md) · [OWASP AI Testing Guide](https://akashtalole.github.io/AI-OWASP/projects.html?q=testing)

### Requirement-based Testing

The AIMA Requirement-based Testing practice ensures AI systems consistently align with defined functional, security, and ethical requirements throughout their lifecycle. By systematically verifying these requirements, organizations ensure reliability, compliance, and ethical integrity of AI deployments, enabling informed and responsible AI use.

**Objectives**

- Standards Compliance Verification: Verify compliance with functional, security, and ethical standards.
- Requirements Traceability: Maintain clear traceability between requirements and testing activities.
- Insight-Driven Improvement: Continuously improve based on requirement-driven insights.

| Level | Define and Execute Testing | Measure and Improve Testing |
|---|---|---|
| 1 | Are basic requirement-based tests occasionally conducted informally? | Is requirement verification informally performed with occasional improvements? |
| 2 | Is there a systematic, documented approach for requirement-based testing regularly applied? | Is the effectiveness of requirements verification regularly measured and improved? |
| 3 | Is requirement-based testing fully integrated, regularly executed, and continuously refined? | Is requirements verification proactively validated, improved, and consistently audited? |

**On this site:** [OWASP AISVS](https://akashtalole.github.io/AI-OWASP/projects.html?q=aisvs)

### Architecture Assessment

The AIMA Architecture Assessment practice ensures AI system architectures consistently adhere to best practices, industry standards, and emerging security guidelines. Regular assessments help identify architectural weaknesses early, fostering robust, secure, and ethically compliant AI solutions.

**Objectives**

- Standards-Based Architecture Validation: Regularly validate AI architectures against evolving standards and best practices.
- Architectural Vulnerability Remediation: Identify and remediate architectural vulnerabilities.
- Architecture Refinement through Assessment: Continuously refine AI system architectures based on assessment insights.

| Level | Conduct Architecture Reviews | Measure and Improve Architecture |
|---|---|---|
| 1 | Are basic architecture reviews occasionally conducted informally on AI systems? | Is architecture improvement informally measured and occasionally addressed? |
| 2 | Is there a systematic and documented approach for conducting regular architecture reviews? | Are architectural effectiveness and compliance regularly measured and improvements implemented? |
| 3 | Are architecture reviews fully integrated, regularly executed, and continuously refined? | Is architectural effectiveness proactively managed, continuously measured, and regularly audited? |

**On this site:** [Risk board](https://akashtalole.github.io/AI-OWASP/board.html)


## Operations

### Incident Management

Incident Management within AI systems is essential for promptly addressing security breaches, unexpected behaviors, or system failures. AI systems, including machine learning (ML) and large language models (LLMs), introduce unique challenges like adversarial attacks, model manipulation, and emergent biases. Traditional incident management approaches may not sufficiently address these complexities.

**Objectives**

- Swift Detection and Containment: Rapidly identify and contain vulnerabilities and incidents.
- Root Cause Analysis and Mitigation: Investigate incidents thoroughly and implement measures to prevent recurrence.
- Transparent Communication and Reporting: Maintain clear and timely communication with stakeholders, regulators, and users.
- Continuous Improvement: Use insights from incidents to enhance security protocols and improve response strategies.

| Level | Incident Response Preparedness | Continuous Improvement and Reporting |
|---|---|---|
| 1 | Are there basic informal procedures or ad hoc responses for managing AI incidents? | Are incidents informally documented and occasionally resolved? |
| 2 | Is there a documented and consistently applied incident response procedure for AI systems? | Are incidents systematically managed, documented, and regularly reviewed? |
| 3 | Are incident response processes fully integrated, continuously improved, and regularly exercised? | Are incident handling and resolution proactively managed, optimized, and regularly audited? |

**On this site:** [GenAI Incident Response](incident-response-guide.md)

### Event Management

Event Management involves structured detection, response, and learning processes for anomalies, failures, and deviations in AI systems. Effective Event Management ensures that incidents related to model behavior, infrastructure, or data flow are rapidly identified, thoroughly investigated, transparently documented, and leveraged for continuous improvement.

**Objectives**

- Real-Time Detection: Quickly identify model drift, unfair predictions, infrastructure failures, and compliance violations.
- Structured Response: Implement standardized procedures for incident handling and resolution.
- Transparency and Accountability: Maintain thorough records and audit trails for all AI-related incidents.
- Continuous Learning: Utilize incident insights to enhance models, processes, and deployment safeguards.
- Minimize Impact: Limit business disruptions and reputational risks resulting from AI system issues.

| Level | Detection & Alerting | Response & Continuous Learning |
|---|---|---|
| 1 | Is there informal or occasional monitoring and detection of events in AI systems? | Are event responses informally conducted and sporadically documented? |
| 2 | Are events systematically monitored and consistently detected through defined processes? | Are event responses systematically executed, documented, and regularly reviewed? |
| 3 | Is event monitoring continuously refined, comprehensively managed, and fully automated? | Is event response proactively managed, iteratively refined, and regularly audited? |

**On this site:** [AI Security Monitor](https://akashtalole.github.io/AI-OWASP/monitor.html)

### Operational Management

Operational Management encompasses processes and practices aimed at maintaining consistent, reliable, and secure AI system operations. Effective Operational Management ensures that AI systems perform optimally, securely, and continuously meet compliance and business objectives.

**Objectives**

- Operational Stability: Maintain reliable and consistent performance of AI systems.
- Security Compliance: Ensure operations adhere to established security standards and compliance requirements.
- Effective Resource Management: Optimize resource allocation and usage to sustain system performance and efficiency.
- Proactive Maintenance: Implement regular maintenance schedules to prevent operational disruptions and maintain system health.
- Adaptability and Scalability: Manage operations flexibly to accommodate changes, updates, and scalability requirements.

| Level | System Monitoring & Maintenance | Security & Compliance Management |
|---|---|---|
| 1 | Are operational management procedures occasionally applied informally to AI systems? | Is operational effectiveness informally monitored and occasionally addressed? |
| 2 | Are systematic operational procedures clearly defined, documented, and consistently applied? | Is operational effectiveness regularly assessed with improvements systematically implemented? |
| 3 | Are operational processes fully integrated, consistently managed, and continuously refined? | Is operational effectiveness proactively managed, comprehensively optimized, and regularly audited? |

**On this site:** [Monitor console](https://akashtalole.github.io/AI-OWASP/monitor.html?tab=console)

<small>Source: [OWASP AI Maturity Assessment (AIMA)](https://owasp.org/projects/ai-maturity-assessment) v1.0, sections 3 and 4 ([repository](https://github.com/OWASP/www-project-ai-maturity-assessment)), CC BY-SA 4.0. The links to tools on this site are this guide's editorial additions.</small>
