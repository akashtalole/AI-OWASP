---
title: OWASP AI projects
description: 'All 60 OWASP projects about AI security: Top 10 lists, standards, guides, tools and training labs, plus the OWASP GenAI Security Project''s initiatives and resources.'
---

# :material-puzzle-outline: OWASP AI projects

<p class="lead">Every project in the <a href="https://owasp.org/projects/">OWASP project registry</a> that is about AI: 60 of its 352 projects, from flagship programmes to new incubator tools. The OWASP GenAI Security Project, which publishes most of the reports in this guide, has its initiatives and resources listed below.</p>

[:material-view-dashboard-variant-outline: Filter and search them in the explorer](https://akashtalole.github.io/AI-OWASP/projects.html){ .md-button .md-button--primary }

<div class="stat-grid">
<div class="stat-tile"><b>60</b><span>OWASP AI projects</span></div>
<div class="stat-tile"><b>44</b><span>about securing AI</span></div>
<div class="stat-tile"><b>3</b><span>Flagship</span></div>
<div class="stat-tile"><b>3</b><span>Production</span></div>
<div class="stat-tile"><b>6</b><span>Lab</span></div>
<div class="stat-tile"><b>46</b><span>Incubator</span></div>
<div class="stat-tile"><b>8</b><span>GenAI initiatives</span></div>
<div class="stat-tile"><b>52</b><span>GenAI resources</span></div>
</div>

## Where to start

| If you are working on | Start with |
|---|---|
| Building on an LLM | [Top 10 for Large Language Model Applications](#top-10-for-large-language-model-applications) · [Artificial Intelligence Security Verification Standard (AISVS)](#artificial-intelligence-security-verification-standard-aisvs-docs) · [LLM Security Verification Standard](#llm-security-verification-standard) · [AI Testing Guide](#ai-testing-guide) |
| Agents and agent skills | [Agentic Security Initiative](https://genai.owasp.org/initiatives/agentic-security-initiative/) <small>(GenAI initiative)</small> · [Agentic Skills Top 10](#agentic-skills-top-10) · [AI Vulnerability Scoring System (AIVSS)](#ai-vulnerability-scoring-system-aivss) · [Agent Memory Guard](#agent-memory-guard) |
| MCP servers and clients | [MCP Top 10](#mcp-top-10) · [MCP Security Testing Guide](#mcp-security-testing-guide) · [MCP Taxonomy](#mcp-taxonomy) · [MCP Governance and Risk Project](#mcp-governance-and-risk-project) |
| Models and the AI supply chain | [Machine Learning Security Top Ten](#machine-learning-security-top-ten) · [Machine Learning Security Verification Standard](#machine-learning-security-verification-standard) · [AIBOM](#owasp-aibom) · [CycloneDX](#cyclonedx) |
| Testing and red teaming | [AI Red Teaming and Evaluation](https://genai.owasp.org/initiatives/ai-red-teaming-initiative/) <small>(GenAI initiative)</small> · [AI Testing Guide](#ai-testing-guide) · [llmsec](#llmsec) · [Agentic Threat Auditor](#agentic-threat-auditor) |
| Governance and maturity | [AI Exchange](#ai-exchange) · [AI Maturity Assessment](#ai-maturity-assessment) · [AI Security Governance and Adoption](https://genai.owasp.org/initiatives/ai-security-governance-and-adoption/) <small>(GenAI initiative)</small> |
| Hands-on practice | [Agentic AI Goat](#agentic-ai-goat) · [Vulnerable AI Factory](#vulnerable-ai-factory) · [AI Vulnerabilities Playground](#ai-vulnerabilities-playground) · [DonkAI](#donkai) |

<small>Editorial picks for this guide.</small>

## Projects by type

### Flagship programmes (2)

Umbrella projects that bring together many AI security documents, lists and initiatives.

<div class="grid cards" markdown>

-   <span id="genai-security"></span>__[GenAI Security Project](https://owasp.org/projects/genai-security)__ <span class="tier tier--flagship" title="OWASP project tier: Strategic value to OWASP and application security as a whole.">Flagship</span>

    ---

    A global community-driven and expert led initiative to create freely available open source guidance and resources for understanding and mitigating security and safety concerns for Generative AI applications and adoption.

    [:material-github: GitHub](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications) · [:material-web: Website](https://genai.owasp.org/)

    **In this guide:** [All its reports in this guide](library.md)

    <small>LLM and GenAI apps · Agents · MCP · Data and privacy · Testing and red teaming · Governance and risk · Supply chain and BOM · AI security</small>

-   <span id="ai-exchange"></span>__[AI Exchange](https://owasp.org/projects/ai-exchange)__ <span class="tier tier--flagship" title="OWASP project tier: Strategic value to OWASP and application security as a whole.">Flagship</span>

    ---

    Open, community-built body of knowledge on AI threats and controls at owaspai.org. It collects the state of the art in AI security and privacy and feeds international standards work, including ISO/IEC 27090 and the EU AI Act standards. <span class="tag tag--ed" title="owasp.org has no description for this project; summarised for this guide from its README or website">editorial summary</span>

    [:material-github: GitHub](https://github.com/OWASP/www-project-ai-security-and-privacy-guide) · [:material-web: Website](https://owaspai.org/)

    <small>LLM and GenAI apps · ML models · Data and privacy · Testing and red teaming · Governance and risk · AI security</small>

</div>

### Top 10 lists (8)

Ranked risk lists for a technology or deployment model.

<div class="grid cards" markdown>

-   <span id="mcp-top-10"></span>__[MCP Top 10](https://owasp.org/projects/mcp-top-10)__ <span class="tier tier--production" title="OWASP project tier: Production-ready deliverables.">Production</span>

    ---

    As AI systems become increasingly integrated into software supply chains, enterprise applications, and security infrastructure, the need for structured, secure, and interpretable model interaction layers is paramount. The Model Context Protocol (MCP) is emerging as a framework to define the operational, contextual, and behavioral boundaries of AI models.

    [:material-github: GitHub](https://github.com/owasp/www-project-mcp-top-10)

    **In this guide:** [MCP Top 10 (2025)](mcp/top10/index.md)

    <small>MCP · AI security</small>

-   <span id="machine-learning-security-top-ten"></span>__[Machine Learning Security Top Ten](https://owasp.org/projects/machine-learning-security-top-ten)__ <span class="tier tier--lab" title="OWASP project tier: Reviewed and producing useful, maturing deliverables.">Lab</span>

    ---

    The ten most important security issues for machine-learning systems (ML01–ML10), such as input manipulation, data and model poisoning, model inversion and model theft, each with prevention guidance. <span class="tag tag--ed" title="owasp.org has no description for this project; summarised for this guide from its README or website">editorial summary</span>

    [:material-github: GitHub](https://github.com/OWASP/www-project-machine-learning-security-top-10) · [:material-web: Website](https://owasp.org/www-project-machine-learning-security-top-10/)

    **In this guide:** [ML01–ML10 in this guide](projects.md#machine-learning-security-top-10-2023)

    <small>ML models · AI security</small>

-   <span id="top-10-for-large-language-model-applications"></span>__[Top 10 for Large Language Model Applications](https://owasp.org/projects/top-10-for-large-language-model-applications)__ <span class="tier tier--lab" title="OWASP project tier: Reviewed and producing useful, maturing deliverables.">Lab</span>

    ---

    The original project page for the OWASP Top 10 for LLM Applications, kept for historical releases, translations and links. The list itself is now maintained by the OWASP GenAI Security Project. <span class="tag tag--ed" title="owasp.org has no description for this project; summarised for this guide from its README or website">editorial summary</span>

    [:material-github: GitHub](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications) · [:material-web: Website](https://genai.owasp.org/llm-top-10/)

    **In this guide:** [LLM Top 10 (2026)](llm/2026/index.md) · [LLM Top 10 (2025)](llm/2025/index.md) · [LLM Top 10 (2023/24)](llm/2023/index.md)

    <small>LLM and GenAI apps · AI security</small>

-   <span id="agentic-skills-top-10"></span>__[Agentic Skills Top 10](https://owasp.org/projects/agentic-skills-top-10)__ <span class="tier tier--incubator" title="OWASP project tier: New or early: still being worked out.">Incubator</span>

    ---

    The OWASP Agentic Skills Top 10 (AST10) is the first comprehensive security framework for AI agent skills. It documents the 10 most critical security risks in agentic AI skills across all major AI agent platforms, providing evidence-based mitigations and prevention strategies.

    [:material-github: GitHub](https://github.com/OWASP/www-project-agentic-skills-top-10) · [:material-web: Website](https://owasp.github.io/www-project-agentic-skills-top-10/)

    **In this guide:** [Agentic Skills Top 10](agentic/skills/index.md)

    <small>Agents · AI security</small>

-   <span id="non-human-identities-top-10"></span>__[Non-Human Identities Top 10](https://owasp.org/projects/non-human-identities-top-10)__ <span class="tier tier--incubator" title="OWASP project tier: New or early: still being worked out.">Incubator</span>

    ---

    The ten most prominent risks for non-human identities (service accounts, API keys, tokens and other machine credentials, including the ones agents use) and how to reduce them. <span class="tag tag--ed" title="owasp.org has no description for this project; summarised for this guide from its README or website">editorial summary</span>

    [:material-github: GitHub](https://github.com/OWASP/www-project-non-human-identities-top-10) · [:material-book-open-variant: Docs](https://owasp.org/www-project-non-human-identities-top-10/2025/)

    <small>Identity · Agents · Includes AI</small>

-   <span id="robotics-top-10"></span>__[Robotics Top 10](https://owasp.org/projects/robotics-top-10)__ <span class="tier tier--incubator" title="OWASP project tier: New or early: still being worked out.">Incubator</span>

    ---

    *owasp.org has no description for this incubator project yet.*

    [:material-github: GitHub](https://github.com/OWASP/Robotics-Top-10)

    <small>Robotics and infrastructure · Includes AI</small>

-   <span id="top-10-for-personal-agents"></span>__[Top 10 for Personal Agents](https://owasp.org/projects/top-10-for-personal-agents)__ <span class="tier tier--incubator" title="OWASP project tier: New or early: still being worked out.">Incubator</span>

    ---

    Draft (v0.1) Top 10 for personal AI agents that act on a user's behalf, with a reference mitigation, paa10-guard: a policy guard, MCP proxy, hooks and skills. <span class="tag tag--ed" title="owasp.org has no description for this project; summarised for this guide from its README or website">editorial summary</span>

    [:material-github: GitHub](https://github.com/OWASP/Top-10-for-Personal-Agents) · [:material-web: Website](https://owasp.github.io/Top-10-for-Personal-Agents/)

    <small>Agents · AI security</small>

-   <span id="top-10-neocloud-and-ai-data-center-security-risks"></span>__[Top 10 Neocloud & AI Data Center Security Risks](https://owasp.org/projects/top-10-neocloud-and-ai-data-center-security-risks)__ <span class="tier tier--incubator" title="OWASP project tier: New or early: still being worked out.">Incubator</span>

    ---

    A practical framework for identifying and reducing the most critical security risks in neoclouds and AI data centers.

    [:material-github: GitHub](https://github.com/OWASP/OWASP-Top-10-Neocloud-and-AI-Data-Center-Security-Risks) · [:material-book-open-variant: Docs](https://lava.security/downloads/owasp-top-10-neocloud-ai-data-center-security-risks.pdf)

    <small>Robotics and infrastructure · AI security</small>

</div>

### Standards, verification and scoring (11)

Testable requirements, formats and scoring systems.

<div class="grid cards" markdown>

-   <span id="cyclonedx"></span>__[CycloneDX](https://owasp.org/projects/cyclonedx)__ <span class="tier tier--flagship" title="OWASP project tier: Strategic value to OWASP and application security as a whole.">Flagship</span>

    ---

    Know what’s inside. See how it connects. OWASP CycloneDX brings clarity to complex systems with an open standard for transparency across software, hardware, AI, and beyond. Discover what system transparency can do for you.

    [:material-github: GitHub](https://github.com/CycloneDX) · [:material-web: Website](https://cyclonedx.org/) · [:material-book-open-variant: Docs](https://cyclonedx.org)

    <small>Supply chain and BOM · ML models · Includes AI</small>

-   <span id="llm-security-verification-standard"></span>__[LLM Security Verification Standard](https://owasp.org/projects/llm-security-verification-standard)__ <span class="tier tier--production" title="OWASP project tier: Production-ready deliverables.">Production</span>

    ---

    LLMSVS: a catalogue of security requirements for applications that use large language models, so architects, developers and testers agree what "verified" means for an LLM feature. It complements the ASVS for the rest of the application. <span class="tag tag--ed" title="owasp.org has no description for this project; summarised for this guide from its README or website">editorial summary</span>

    [:material-github: GitHub](https://github.com/OWASP/www-project-llm-verification-standard)

    <small>LLM and GenAI apps · Testing and red teaming · AI security</small>

-   <span id="agent-observability-standard"></span>__[Agent Observability Standard](https://owasp.org/projects/agent-observability-standard)__ <span class="tier tier--incubator" title="OWASP project tier: New or early: still being worked out.">Incubator</span>

    ---

    Agent Observability Standard (AOS): a standard way to add middleware to agent systems so their behaviour can be seen and steered, turning opaque agents into transparent, controllable ones. <span class="tag tag--ed" title="owasp.org has no description for this project; summarised for this guide from its README or website">editorial summary</span>

    [:material-github: GitHub](https://github.com/owasp/www-project-agent-observability-standard-2)

    <small>Agents · Governance and risk · AI security</small>

-   <span id="agent-skills-security-standard"></span>__[Agent Skills Security Standard](https://owasp.org/projects/agent-skills-security-standard)__ <span class="tier tier--incubator" title="OWASP project tier: New or early: still being worked out.">Incubator</span>

    ---

    *owasp.org has no description for this incubator project yet.*

    [:material-github: GitHub](https://github.com/OWASP/Agent-Skills-Security-Standard)

    <small>Agents · AI security</small>

-   <span id="ai-vulnerability-scoring-system-aivss"></span>__[AI Vulnerability Scoring System (AIVSS)](https://owasp.org/projects/ai-vulnerability-scoring-system-aivss)__ <span class="tier tier--incubator" title="OWASP project tier: New or early: still being worked out.">Incubator</span>

    ---

    AI Vulnerability Scoring System: rates the severity of vulnerabilities in agentic AI systems beside an unchanged CVSS v4.0 score, from five agentic metrics, an Effect Class ladder and published lookup tables. Version 1.0 was published in December 2026 with a reference calculator and a learning game. <span class="tag tag--ed" title="owasp.org has no description for this project; summarised for this guide from its README or website">editorial summary</span>

    [:material-github: GitHub](https://github.com/OWASP/www-project-artificial-intelligence-vulnerability-scoring-system) · [:material-web: Website](https://aivss.owasp.org/) · [:material-book-open-variant: Docs](https://docs.google.com/document/d/13A42SIBrSF-xfaQchWyn5KYfGnXDEa9NXbu3eZ3E2eY/edit?usp=sharing)

    **In this guide:** [How AIVSS scores agentic vulnerabilities](agentic/aivss.md)

    <small>Agents · LLM and GenAI apps · Governance and risk · AI security</small>

-   <span id="owasp-aibom"></span>__[AIBOM](https://owasp.org/projects/owasp-aibom)__ <span class="tier tier--incubator" title="OWASP project tier: New or early: still being worked out.">Incubator</span>

    ---

    AI Bill of Materials: guidance and tooling for AI supply-chain transparency, including the AIBOM Generator for models hosted on Hugging Face. Linked to the GenAI Security Project's AI Bill of Materials initiative. <span class="tag tag--ed" title="owasp.org has no description for this project; summarised for this guide from its README or website">editorial summary</span>

    [:material-github: GitHub](https://github.com/OWASP/www-project-aibom) · [:material-web: Website](https://owaspaibom.org/)

    <small>Supply chain and BOM · ML models · AI security</small>

-   <span id="artificial-intelligence-security-verification-standard-aisvs-docs"></span>__[Artificial Intelligence Security Verification Standard (AISVS)](https://owasp.org/projects/artificial-intelligence-security-verification-standard-aisvs-docs)__ <span class="tier tier--incubator" title="OWASP project tier: New or early: still being worked out.">Incubator</span>

    ---

    The Artificial Intelligence Security Verification Standard (AISVS) is a community-driven catalogue of testable security requirements for AI-enabled systems. It gives developers, architects, security engineers, and auditors a structured framework to design, build, test, and verify the security of AI applications throughout their lifecycle, from data collection and model training to deployment, monitoring, and…

    [:material-github: GitHub](https://github.com/OWASP/AISVS) · [:material-book-open-variant: Docs](https://github.com/OWASP/AISVS/tree/main/1.0/en)

    <small>LLM and GenAI apps · ML models · Agents · Data and privacy · Testing and red teaming · AI security</small>

-   <span id="autonomous-penetration-testing-standard"></span>__[Autonomous Penetration Testing Standard](https://owasp.org/projects/autonomous-penetration-testing-standard)__ <span class="tier tier--incubator" title="OWASP project tier: New or early: still being worked out.">Incubator</span>

    ---

    A governance standard for autonomous penetration testing platforms. APTS defines what these systems need to do to operate safely, transparently, and within defined boundaries, whether delivered by vendors, operated as a service, or built in-house by enterprise security teams.

    [:material-github: GitHub](https://github.com/OWASP/APTS) · [:material-book-open-variant: Docs](https://github.com/OWASP/APTS/tree/main/)

    <small>Agents · Testing and red teaming · Governance and risk · AI security</small>

-   <span id="machine-learning-security-verification-standard"></span>__[Machine Learning Security Verification Standard](https://owasp.org/projects/machine-learning-security-verification-standard)__ <span class="tier tier--incubator" title="OWASP project tier: New or early: still being worked out.">Incubator</span>

    ---

    MLSVS: requirements for secure development and a basis for testing the security of machine-learning systems and models, to make the coverage and rigour of ML security verification consistent. <span class="tag tag--ed" title="owasp.org has no description for this project; summarised for this guide from its README or website">editorial summary</span>

    [:material-github: GitHub](https://github.com/owasp/www-project-mlsecops-verification-standard)

    <small>ML models · Testing and red teaming · AI security</small>

-   <span id="mcp-verification-standard"></span>__[MCP Verification Standard](https://owasp.org/projects/mcp-verification-standard)__ <span class="tier tier--incubator" title="OWASP project tier: New or early: still being worked out.">Incubator</span>

    ---

    *owasp.org has no description for this incubator project yet.*

    [:material-github: GitHub](https://github.com/OWASP/OWASP-MCP-Verification-Standard)

    <small>MCP · Testing and red teaming · AI security</small>

-   <span id="model-card-security-standard"></span>__[Model Card Security Standard](https://owasp.org/projects/model-card-security-standard)__ <span class="tier tier--incubator" title="OWASP project tier: New or early: still being worked out.">Incubator</span>

    ---

    Draft standard that adds security information to model cards (training-data provenance, personal data, adversarial testing, known failure modes) so a downloaded model is less of a black box. <span class="tag tag--ed" title="owasp.org has no description for this project; summarised for this guide from its README or website">editorial summary</span>

    [:material-github: GitHub](https://github.com/OWASP/OWASP-Model-Card-Security-Standard)

    <small>ML models · Supply chain and BOM · AI security</small>

</div>

### Guides, frameworks and taxonomies (10)

Methodologies, testing guides, threat models and governance frameworks.

<div class="grid cards" markdown>

-   <span id="mcp-taxonomy"></span>__[MCP Taxonomy](https://owasp.org/projects/mcp-taxonomy)__ <span class="tier tier--production" title="OWASP project tier: Production-ready deliverables.">Production</span>

    ---

    Open, vendor-neutral classification of MCP security risks, weaknesses, attack patterns, controls, detections and test cases, with framework mappings and CVE-aligned tags. <span class="tag tag--ed" title="owasp.org has no description for this project; summarised for this guide from its README or website">editorial summary</span>

    [:material-github: GitHub](https://github.com/OWASP/MCP-Taxonomy) · [:material-book-open-variant: Docs](https://github.com/OWASP/MCP-Taxonomy/)

    <small>MCP · AI security</small>

-   <span id="ai-maturity-assessment"></span>__[AI Maturity Assessment](https://owasp.org/projects/ai-maturity-assessment)__ <span class="tier tier--incubator" title="OWASP project tier: New or early: still being worked out.">Incubator</span>

    ---

    AI Maturity Assessment (AIMA): a framework built on OWASP SAMM for organisations to assess, analyse and improve the security and responsible use of their AI. Version 1 is published as a PDF. <span class="tag tag--ed" title="owasp.org has no description for this project; summarised for this guide from its README or website">editorial summary</span>

    [:material-github: GitHub](https://github.com/OWASP/www-project-ai-maturity-assessment) · [:material-book-open-variant: Docs](https://raw.githubusercontent.com/OWASP/www-project-ai-maturity-assessment/main/releases/V1/OWASP-AIMA_V1.pdf)

    **In this guide:** [The AIMA worksheets in this guide](governance/maturity.md)

    <small>Governance and risk · AI security</small>

-   <span id="ai-testing-guide"></span>__[AI Testing Guide](https://owasp.org/projects/ai-testing-guide)__ <span class="tier tier--incubator" title="OWASP project tier: New or early: still being worked out.">Incubator</span>

    ---

    Structured methodology and best practices for testing AI systems for security, reliability and ethical alignment, covering where AI testing differs from traditional software testing. <span class="tag tag--ed" title="owasp.org has no description for this project; summarised for this guide from its README or website">editorial summary</span>

    [:material-github: GitHub](https://github.com/OWASP/www-project-ai-testing-guide)

    <small>Testing and red teaming · LLM and GenAI apps · ML models · AI security</small>

-   <span id="fiasse"></span>__[FIASSE](https://owasp.org/projects/fiasse)__ <span class="tier tier--incubator" title="OWASP project tier: New or early: still being worked out.">Incubator</span>

    ---

    A vendor-independent, developer-centric framework for building securable software. FIASSE introduces the Securable Software Engineering Model (SSEM), a common design language that uses established software engineering terms to integrate security into architecture, design, and engineering, including agentic software development.

    [:material-github: GitHub](https://github.com/OWASP/FIASSE) · [:material-book-open-variant: Docs](https://github.com/OWASP/FIASSE/blob/v1.3.0/docs/securable_framework.md)

    <small>AI-assisted development · Agents · Includes AI</small>

-   <span id="mcp-governance-and-risk-project"></span>__[MCP Governance and Risk Project](https://owasp.org/projects/mcp-governance-and-risk-project)__ <span class="tier tier--incubator" title="OWASP project tier: New or early: still being worked out.">Incubator</span>

    ---

    Governance framework for organisations adopting MCP: policy, a control catalogue and operating guidance for letting agents reach tools, data and systems through MCP. <span class="tag tag--ed" title="owasp.org has no description for this project; summarised for this guide from its README or website">editorial summary</span>

    [:material-github: GitHub](https://github.com/OWASP/OWASP-MCP-Governance-and-Risk-Project)

    <small>MCP · Governance and risk · AI security</small>

-   <span id="mcp-security-testing-guide"></span>__[MCP Security Testing Guide](https://owasp.org/projects/mcp-security-testing-guide)__ <span class="tier tier--incubator" title="OWASP project tier: New or early: still being worked out.">Incubator</span>

    ---

    Living guide that treats MCP as a security boundary, from the user through the model and client to the server, tool and target system. Covers threats, secure development, host and client controls, supply chain, gateways, detection, incident response and review checklists. <span class="tag tag--ed" title="owasp.org has no description for this project; summarised for this guide from its README or website">editorial summary</span>

    [:material-github: GitHub](https://github.com/OWASP/MCP-Security-Testing-Guide)

    <small>MCP · Testing and red teaming · AI security</small>

-   <span id="mcp-threat-modeling"></span>__[MCP Threat Modeling](https://owasp.org/projects/mcp-threat-modeling)__ <span class="tier tier--incubator" title="OWASP project tier: New or early: still being worked out.">Incubator</span>

    ---

    *owasp.org has no description for this incubator project yet.*

    [:material-github: GitHub](https://github.com/OWASP/OWASP-MCP-Threat-Modeling)

    <small>MCP · AI security</small>

-   <span id="robotics-security-testing-guide"></span>__[Robotics Security Testing Guide](https://owasp.org/projects/robotics-security-testing-guide)__ <span class="tier tier--incubator" title="OWASP project tier: New or early: still being worked out.">Incubator</span>

    ---

    A standardized penetration testing framework for humanoid, industrial, and autonomous robots, focusing on where digital vulnerabilities translate into physical movement, safety hazards, and robot-specific data exposure.

    [:material-github: GitHub](https://github.com/OWASP/Robotics-Security-Testing-Guide)

    <small>Robotics and infrastructure · Testing and red teaming · Includes AI</small>

-   <span id="the-agents-epistemic-baggage"></span>__[The Agents Epistemic Baggage](https://owasp.org/projects/the-agents-epistemic-baggage)__ <span class="tier tier--incubator" title="OWASP project tier: New or early: still being worked out.">Incubator</span>

    ---

    An audit-oriented risk model for how agent-generated inferences can change epistemic status, gain operational authority, and influence later decisions through persistent memory.

    [:material-github: GitHub](https://github.com/OWASP/The-Agents-Epistemic-Baggage)

    <small>Agents · Governance and risk · AI security</small>

-   <span id="explainable-ai"></span>__[Explainable AI](https://owasp.org/projects/explainable-ai)__ <span class="tier tier--other" title="OWASP project tier: Not yet classified, or kept for reference.">Other</span>

    ---

    Assessment guidelines, techniques and tools for evaluating the security, trustworthiness, ethics and fairness of AI systems, including adversarial attacks, bias and transparency. <span class="tag tag--ed" title="owasp.org has no description for this project; summarised for this guide from its README or website">editorial summary</span>

    [:material-github: GitHub](https://github.com/OWASP/www-project-explainable-ai)

    <small>ML models · Governance and risk · AI security</small>

</div>

### Defensive and testing tools (11)

Software that protects or tests AI systems.

<div class="grid cards" markdown>

-   <span id="agent-memory-guard"></span>__[Agent Memory Guard](https://owasp.org/projects/agent-memory-guard)__ <span class="tier tier--lab" title="OWASP project tier: Reviewed and producing useful, maturing deliverables.">Lab</span>

    ---

    Stop AI agents from being weaponized through their own memory. Runtime defense that catches memory poisoning — even after a context reset.

    [:material-github: GitHub](https://github.com/OWASP/www-project-agent-memory-guard)

    <small>Agents · AI security</small>

-   <span id="agentic-evidence"></span>__[Agentic Evidence](https://owasp.org/projects/agentic-evidence)__ <span class="tier tier--incubator" title="OWASP project tier: New or early: still being worked out.">Incubator</span>

    ---

    OWASP Agentic Evidence is an open-source research and engineering initiative focused on security evidence, execution traceability, and investigation of agentic AI systems. As autonomous AI agents interact with tools, external services, identities, memory, and enterprise data, understanding what an agent did is no longer sufficient.

    [:material-github: GitHub](https://github.com/OWASP/Agentic-Evidence) · [:material-book-open-variant: Docs](https://github.com/OWASP/Agentic-Evidence/blob/main/README.md)

    <small>Agents · Governance and risk · AI security</small>

-   <span id="agentic-threat-auditor"></span>__[Agentic Threat Auditor](https://owasp.org/projects/agentic-threat-auditor)__ <span class="tier tier--incubator" title="OWASP project tier: New or early: still being worked out.">Incubator</span>

    ---

    Dynamic penetration testing and excessive agency (OWASP LLM08) auditing toolkit for multi-hop AI agents across LangChain, CrewAI, AutoGen, and Model Context Protocol (MCP) ecosystems.

    [:material-github: GitHub](https://github.com/OWASP/Agentic-Threat-Auditor) · [:material-book-open-variant: Docs](https://github.com/OWASP/Agentic-Threat-Auditor#readme)

    <small>Agents · MCP · Testing and red teaming · AI security</small>

-   <span id="ai-guardrail-gateway"></span>__[AI Guardrail Gateway](https://owasp.org/projects/ai-guardrail-gateway)__ <span class="tier tier--incubator" title="OWASP project tier: New or early: still being worked out.">Incubator</span>

    ---

    *owasp.org has no description for this incubator project yet.*

    [:material-github: GitHub](https://github.com/OWASP/AI-Guardrail-Gateway)

    <small>LLM and GenAI apps · AI security</small>

-   <span id="ai-model-watermarking"></span>__[AI Model Watermarking](https://owasp.org/projects/ai-model-watermarking)__ <span class="tier tier--incubator" title="OWASP project tier: New or early: still being worked out.">Incubator</span>

    ---

    Model-integrity tooling (repository: SecureML) that wraps the OpenSSF Model Signing standard so teams can sign and verify their machine-learning models. <span class="tag tag--ed" title="owasp.org has no description for this project; summarised for this guide from its README or website">editorial summary</span>

    [:material-github: GitHub](https://github.com/OWASP/SecureML)

    <small>ML models · Supply chain and BOM · AI security</small>

-   <span id="bomlens"></span>__[BomLens](https://owasp.org/projects/bomlens)__ <span class="tier tier--incubator" title="OWASP project tier: New or early: still being worked out.">Incubator</span>

    ---

    BomLens is a local-first SBOM generator and open-source risk assessor. From source code, a container image, a binary, firmware, an SBOM you received, or a HuggingFace AI model, one run produces a CycloneDX SBOM, an open-source notice, and a security and license risk report.

    [:material-github: GitHub](https://github.com/OWASP/BomLens) · [:material-web: Website](https://sktelecom.github.io/bomlens/)

    <small>Supply chain and BOM · ML models · Includes AI</small>

-   <span id="citizen-vibe-coder-security-model"></span>__[Citizen Vibe Coder Security Model](https://owasp.org/projects/citizen-vibe-coder-security-model)__ <span class="tier tier--incubator" title="OWASP project tier: New or early: still being worked out.">Incubator</span>

    ---

    *owasp.org has no description for this incubator project yet.*

    [:material-github: GitHub](https://github.com/OWASP/Citizen-Vibe-Coder-Security-Model)

    <small>AI-assisted development · AI security</small>

-   <span id="llmsec"></span>__[llmsec](https://owasp.org/projects/llmsec)__ <span class="tier tier--incubator" title="OWASP project tier: New or early: still being worked out.">Incubator</span>

    ---

    Automated vulnerability scanner for applications that integrate Large Language Models, covering all ten OWASP Top 10 for LLM Applications (2025) categories.

    [:material-github: GitHub](https://github.com/OWASP/llmsec) · [:material-book-open-variant: Docs](https://github.com/OWASP/llmsec#readme)

    <small>LLM and GenAI apps · Testing and red teaming · AI security</small>

-   <span id="mcp-bastion"></span>__[MCP Bastion](https://owasp.org/projects/mcp-bastion)__ <span class="tier tier--incubator" title="OWASP project tier: New or early: still being worked out.">Incubator</span>

    ---

    *owasp.org has no description for this incubator project yet.*

    [:material-github: GitHub](https://github.com/OWASP/MCP-Bastion)

    <small>MCP · AI security</small>

-   <span id="mcp-test-harness"></span>__[MCP Test Harness](https://owasp.org/projects/mcp-test-harness)__ <span class="tier tier--incubator" title="OWASP project tier: New or early: still being worked out.">Incubator</span>

    ---

    *owasp.org has no description for this incubator project yet.*

    [:material-github: GitHub](https://github.com/OWASP/MCP-Test-Harness)

    <small>MCP · Testing and red teaming · AI security</small>

-   <span id="trisuella-aidlca-framework"></span>__[TriSuElla-AIDLCA Framework](https://owasp.org/projects/trisuella-aidlca-framework)__ <span class="tier tier--incubator" title="OWASP project tier: New or early: still being worked out.">Incubator</span>

    ---

    A unified, continuous trust, risk, security and compliance layer for conventional systems, generative AI and autonomous multi-agent workloads, with a zero-dependency policy-gate CLI, 338 checks and CI/CD integration.

    [:material-github: GitHub](https://github.com/OWASP/TriSuElla-AIDLCA-Framework) · [:material-book-open-variant: Docs](https://github.com/OWASP/TriSuElla-AIDLCA-Framework/wiki)

    <small>LLM and GenAI apps · Agents · Governance and risk · AI security</small>

</div>

### Training labs and vulnerable apps (8)

Deliberately vulnerable applications and CTFs for hands-on practice.

<div class="grid cards" markdown>

-   <span id="basileak"></span>__[Basileak](https://owasp.org/projects/basileak)__ <span class="tier tier--lab" title="OWASP project tier: Reviewed and producing useful, maturing deliverables.">Lab</span>

    ---

    Basileak is a deliberately vulnerable Falcon 7B fine-tune used as a sparring target for prompt-injection training. A 6-stage CTF, twelve attack categories, and a Failed Samurai persona — DVWA for LLM security education.

    [:material-github: GitHub](https://github.com/OWASP/Basileak) · [:material-book-open-variant: Docs](https://github.com/OWASP/Basileak/tree/main/documentation)

    <small>LLM and GenAI apps · Testing and red teaming · AI security</small>

-   <span id="agentic-ai-goat"></span>__[Agentic AI Goat](https://owasp.org/projects/agentic-ai-goat)__ <span class="tier tier--incubator" title="OWASP project tier: New or early: still being worked out.">Incubator</span>

    ---

    OWASP Agentic AI GOAT is a deliberately vulnerable platform for learning AI application security. Use Workshop mode for guided exercises or explore SecureShop, a vulnerable agentic AI store. Study OWASP LLM and Agentic Top 10 risks, including goal hijacking, identity and privilege abuse, and web vulnerabilities reached through AI agents.

    [:material-github: GitHub](https://github.com/OWASP/OWASP-Agentic-AI-Goat)

    <small>Agents · LLM and GenAI apps · Testing and red teaming · AI security</small>

-   <span id="ai-vulnerabilities-playground"></span>__[AI Vulnerabilities Playground](https://owasp.org/projects/ai-vulnerabilities-playground)__ <span class="tier tier--incubator" title="OWASP project tier: New or early: still being worked out.">Incubator</span>

    ---

    AI Vulnerabilities Playground (AIVP) is a hands-on learning platform with progressive labs to explore, exploit, and defend against real-world AI and LLM security vulnerabilities.

    [:material-github: GitHub](https://github.com/OWASP/AI-Vulnerabilities-Playground)

    <small>LLM and GenAI apps · Testing and red teaming · AI security</small>

-   <span id="damn-vulnerable-ml-model"></span>__[Damn Vulnerable ML Model](https://owasp.org/projects/damn-vulnerable-ml-model)__ <span class="tier tier--incubator" title="OWASP project tier: New or early: still being worked out.">Incubator</span>

    ---

    *owasp.org has no description for this incubator project yet.*

    [:material-github: GitHub](https://github.com/OWASP/Damn-Vulnerable-ML-Model)

    <small>ML models · Testing and red teaming · AI security</small>

-   <span id="donkai"></span>__[DonkAI](https://owasp.org/projects/donkai)__ <span class="tier tier--incubator" title="OWASP project tier: New or early: still being worked out.">Incubator</span>

    ---

    A hands-on lab for the OWASP Top 10 for LLM Applications (2025) - no real LLM required.

    [:material-github: GitHub](https://github.com/OWASP/DonkAI)

    <small>LLM and GenAI apps · Testing and red teaming · AI security</small>

-   <span id="llm-prompt-hacking"></span>__[LLM Prompt Hacking](https://owasp.org/projects/llm-prompt-hacking)__ <span class="tier tier--incubator" title="OWASP project tier: New or early: still being worked out.">Incubator</span>

    ---

    Tutorial and gamified playground that show how prompt-hacking attacks on LLM-based apps work and how to defend against them. <span class="tag tag--ed" title="owasp.org has no description for this project; summarised for this guide from its README or website">editorial summary</span>

    [:material-github: GitHub](https://github.com/owasp/www-project-llm-prompt-hacking)

    <small>LLM and GenAI apps · Testing and red teaming · AI security</small>

-   <span id="promptme"></span>__[PromptMe](https://owasp.org/projects/promptme)__ <span class="tier tier--incubator" title="OWASP project tier: New or early: still being worked out.">Incubator</span>

    ---

    Educational CTF with ten hands-on challenges inspired by the OWASP LLM Top 10, built with Python and Ollama on open-source models. <span class="tag tag--ed" title="owasp.org has no description for this project; summarised for this guide from its README or website">editorial summary</span>

    [:material-github: GitHub](https://github.com/OWASP/www-project-promptme)

    <small>LLM and GenAI apps · Testing and red teaming · AI security</small>

-   <span id="vulnerable-ai-factory"></span>__[Vulnerable AI Factory](https://owasp.org/projects/vulnerable-ai-factory)__ <span class="tier tier--incubator" title="OWASP project tier: New or early: still being worked out.">Incubator</span>

    ---

    The Vulnerable AI Factory is a deliberately insecure agentic AI application: a "Juice Shop for agentic AI". Its departments are built from real components such as AI agents, MCP servers and clients, agent-to-agent (A2A) integrations, vector databases and autonomous pipelines. You can safely break each one with prompt injection, tool misuse, memory poisoning and more.

    [:material-github: GitHub](https://github.com/OWASP/Vulnerable-AI-Factory)

    <small>Agents · MCP · Testing and red teaming · AI security</small>

</div>

### AI-powered AppSec tools (10)

Projects that use LLMs or agents to do application-security work.

<div class="grid cards" markdown>

-   <span id="appsec-agent"></span>__[AppSec Agent](https://owasp.org/projects/appsec-agent)__ <span class="tier tier--lab" title="OWASP project tier: Reviewed and producing useful, maturing deliverables.">Lab</span>

    ---

    OWASP AppSec Agent is an open-source TypeScript library and CLI that automates everyday application security work — security code review, pull-request analysis, STRIDE threat modeling, fix generation, and test verification — using purpose-built AI agents that return structured, schema-validated outputs.

    [:material-github: GitHub](https://github.com/OWASP/appsec-agent)

    <small>AI-assisted development · Uses AI</small>

-   <span id="docksec"></span>__[DockSec](https://owasp.org/projects/docksec)__ <span class="tier tier--lab" title="OWASP project tier: Reviewed and producing useful, maturing deliverables.">Lab</span>

    ---

    OWASP DockSec - AI-powered Docker security scanner that explains vulnerabilities in plain English. An OWASP Lab Project.

    [:material-github: GitHub](https://github.com/OWASP/DockSec) · [:material-book-open-variant: Docs](https://github.com/OWASP/DockSec/blob/main/README.md)

    <small>AI-assisted development · Uses AI</small>

-   <span id="agentic-vulnerability-discovery-and-validation-harness"></span>__[Agentic Vulnerability Discovery and Validation Harness](https://owasp.org/projects/agentic-vulnerability-discovery-and-validation-harness)__ <span class="tier tier--incubator" title="OWASP project tier: New or early: still being worked out.">Incubator</span>

    ---

    *owasp.org has no description for this incubator project yet.*

    [:material-github: GitHub](https://github.com/OWASP/Agentic-Vulnerability-Discovery-and-Validation-Harness)

    <small>Agents · Testing and red teaming · Uses AI</small>

-   <span id="ai-threat-modeler"></span>__[AI Threat Modeler](https://owasp.org/projects/ai-threat-modeler)__ <span class="tier tier--incubator" title="OWASP project tier: New or early: still being worked out.">Incubator</span>

    ---

    Points an AI agent at a codebase (ZIP upload or GitHub import) and returns a code-grounded, STRIDE-style threat model: a data-flow diagram, candidate threats and a risk register, with links to source files and lines where the agent can ground them. Web companion to OWASP AppSec Agent. <span class="tag tag--ed" title="owasp.org has no description for this project; summarised for this guide from its README or website">editorial summary</span>

    [:material-github: GitHub](https://github.com/OWASP/AI-Threat-Modeler)

    <small>AI-assisted development · Uses AI</small>

-   <span id="community-security-prompts"></span>__[Community Security Prompts](https://owasp.org/projects/community-security-prompts)__ <span class="tier tier--incubator" title="OWASP project tier: New or early: still being worked out.">Incubator</span>

    ---

    *owasp.org has no description for this incubator project yet.*

    <small>AI-assisted development · Uses AI</small>

-   <span id="intelligent-intrusion-detection-system"></span>__[Intelligent Intrusion Detection System](https://owasp.org/projects/intelligent-intrusion-detection-system)__ <span class="tier tier--incubator" title="OWASP project tier: New or early: still being worked out.">Incubator</span>

    ---

    Network intrusion detection system that applies machine learning to captured traffic, built as a Django application with preprocessing and analysis modules. <span class="tag tag--ed" title="owasp.org has no description for this project; summarised for this guide from its README or website">editorial summary</span>

    [:material-github: GitHub](https://github.com/OWASP/Intelligent-Intrusion-Detection-System) · [:material-book-open-variant: Docs](https://github.com/OWASP/Intelligent-Intrusion-Detection-System/)

    <small>Uses AI</small>

-   <span id="piihunter"></span>__[PIIHunter](https://owasp.org/projects/piihunter)__ <span class="tier tier--incubator" title="OWASP project tier: New or early: still being worked out.">Incubator</span>

    ---

    PIIHunter detects Personally Identifiable Information across PostgreSQL databases and Jira using a three-layer detection pipeline: regex patterns, Microsoft Presidio NER, and optional self-hosted LLM classification.

    [:material-github: GitHub](https://github.com/OWASP/PIIHunter)

    <small>Data and privacy · Uses AI</small>

-   <span id="sbom-vex-taint-analysis"></span>__[SBOM VEX Taint Analysis](https://owasp.org/projects/sbom-vex-taint-analysis)__ <span class="tier tier--incubator" title="OWASP project tier: New or early: still being worked out.">Incubator</span>

    ---

    Automatically generate signed CycloneDX VEX documents from SBOMs using a secure multi-agent AI pipeline, built in accordance with the OWASP GenAI Security Project guidelines.

    [:material-github: GitHub](https://github.com/OWASP/SBOM-VEX-Taint-Analysis) · [:material-book-open-variant: Docs](https://sbomvex.info)

    <small>Supply chain and BOM · Uses AI</small>

-   <span id="xpsd"></span>__[Xpsd](https://owasp.org/projects/xpsd)__ <span class="tier tier--incubator" title="OWASP project tier: New or early: still being worked out.">Incubator</span>

    ---

    OWASP Xpsd is an AI agent that reads your code through read-only tools and decides which scanner findings or a signle CVE are actually reachable. Ultimately, it generates SARIF output on your Github's Security tab.

    [:material-github: GitHub](https://github.com/OWASP/Xpsd) · [:material-book-open-variant: Docs](https://github.com/OWASP/Xpsd/blob/main/docs/arch.md)

    <small>AI-assisted development · Uses AI</small>

-   <span id="rapid-developer-driven-threat-modeling-rad-tm"></span>__[Rapid Developer-driven Threat Modeling (RaD-TM)](https://owasp.org/projects/rapid-developer-driven-threat-modeling-rad-tm)__ <span class="tier tier--other" title="OWASP project tier: Not yet classified, or kept for reference.">Other</span>

    ---

    OWASP RaD-TM: Rapid Developer-driven Threat Modeling RaD-TM is a lightweight threat modeling methodology that developers can run themselves, as part of their normal workflow. You work on one feature at a time, follow a repeatable six-step process, and use reusable Threat Templates to find threats, map controls and prioritize risks early in design, before they turn into costly rework.

    [:material-github: GitHub](https://github.com/OWASP/www-project-rapid-developer-driven-threat-modeling)

    <small>AI-assisted development · Uses AI</small>

</div>

## OWASP GenAI Security Project

The [GenAI Security Project](https://genai.owasp.org/) is an OWASP flagship that organises its work in initiatives. Each resource on [its site](https://genai.owasp.org/resources/) is tagged with the initiative that produced it; the counts below are English resources only.

<div class="grid cards" markdown>

-   __[Top 10 for LLM and GenAI](https://genai.owasp.org/initiatives/top-10-for-llm-and-genai/)__

    ---

    The OWASP Top 10 for LLM Applications and its translations, the project's original deliverable.

    4 resources · **In this guide:** [LLM Top 10 (2026)](llm/2026/index.md) · [LLM Top 10 (2025)](llm/2025/index.md)

-   __[Agentic Security Initiative](https://genai.owasp.org/initiatives/agentic-security-initiative/)__

    ---

    Threats, mitigations and build guidance for autonomous agents and MCP, from the Agentic Top 10 to the FinBot CTF.

    17 resources · **In this guide:** [Securing Agentic Apps v2](agentic/securing-agentic-apps-v2.md) · [State of Agentic Security](agentic/state-of-agentic-security.md) · [AIUC-1 Agentic Crosswalk](agentic/aiuc1-agentic-crosswalk.md) · [Secure MCP Server Development](mcp/mcp-secure-server-dev.md) · [Agentic Top 10 (2026)](agentic/top10/index.md) · [Using Third-Party MCP Servers](mcp/mcp-third-party-cheatsheet.md) · [Agent Name Service (ANS)](agentic/agent-name-service.md) · [Multi-Agent Threat Modeling](agentic/multi-agent-threat-modeling.md) · [Agentic Threats & Mitigations](agentic/agentic-threats-mitigations.md)

-   __[AI Data Security](https://genai.owasp.org/initiatives/ai-data-security-initiative/)__

    ---

    Data risks and best practices across the GenAI data lifecycle, from training sets to RAG stores, memory and logs.

    5 resources · **In this guide:** [Data Security BP v2 - Part 3](data-security/data-security-bp-v2-part3.md) · [Data Security BP v2 - Part 2](data-security/data-security-bp-v2-part2.md) · [Data Security BP v2 - Part 1](data-security/data-security-bp-v2-part1.md) · [Data Security Risks (DSGAI 2026)](data-security/dsgai/index.md) · [Data Security BP v1](data-security/data-security-bp-v1.md)

-   __[AI Red Teaming and Evaluation](https://genai.owasp.org/initiatives/ai-red-teaming-initiative/)__

    ---

    How to plan and run red-team evaluations of GenAI and agentic systems, and how to choose providers and tools.

    4 resources · **In this guide:** [GenAI Red Teaming Manual](red-teaming/red-teaming-manual.md) · [Red Team Vendor Evaluation](red-teaming/red-team-vendor-eval.md) · [GenAI Red Teaming Guide](red-teaming/red-teaming-guide.md)

-   __[AI Threat Intelligence and Response](https://genai.owasp.org/initiatives/ai-threat-intelligence/)__

    ---

    How attackers use and attack GenAI, with guides on exploit generation, deepfakes and incident response.

    4 resources · **In this guide:** [LLM Exploit Generation](red-teaming/exploit-generation-v2.md) · [GenAI Incident Response](governance/incident-response-guide.md)

-   __[AI Bill of Materials](https://genai.owasp.org/initiatives/ai-sbom-initiative/)__

    ---

    AI supply-chain transparency, with AIBOM guidance and the AIBOM Generator for Hugging Face models.

    1 resource

-   __[AI Security Governance and Adoption](https://genai.owasp.org/initiatives/ai-security-governance-and-adoption/)__

    ---

    Programme-level guidance for security leaders, including the governance checklist, the Center of Excellence guide and Threat Defense COMPASS.

    5 resources · **In this guide:** [Cybersecurity & Governance Checklist](governance/governance-checklist.md)

-   __[AI Security Solutions](https://genai.owasp.org/initiatives/ai-security-solutions/)__

    ---

    Vendor-neutral maps of open-source and commercial tools for securing LLM and agentic applications, by lifecycle stage.

    11 resources

</div>

<small>Initiative descriptions are editorial; resources and their initiative tags come from genai.owasp.org.</small>

### All GenAI Security Project resources

| Published | Resource | Type | Initiative | In this guide |
|---|---|---|---|---|
| 2026-11-24 | [GenAI Data Security Best Practices v2 Part 3](https://genai.owasp.org/resource/genai-data-security-best-practices-v2-part-3/) | Guide | AI Data Security | [Guide page](data-security/data-security-bp-v2-part3.md) |
| 2026-11-16 | [GenAI Data Security Best Practices v2 – Part2](https://genai.owasp.org/resource/genai-data-security-best-practices-v2-part2/) | Guide | AI Data Security | [Guide page](data-security/data-security-bp-v2-part2.md) |
| 2026-11-10 | [Securing Agentic Applications V2](https://genai.owasp.org/resource/securing-agentic-applications-v2/) | Guide | Agentic Security Initiative | [Guide page](agentic/securing-agentic-apps-v2.md) |
| 2026-11-02 | [GenAI Data Security Best Practices v2 – Part1](https://genai.owasp.org/resource/genai-data-security-best-practices-v2-part1/) | Guide | AI Data Security | [Guide page](data-security/data-security-bp-v2-part1.md) |
| 2026-10-27 | [LLM Exploit Generation Guide 2.0](https://genai.owasp.org/resource/llm-exploit-generation-guide-2-0/) | Guide | AI Threat Intelligence and Response | [Guide page](red-teaming/exploit-generation-v2.md) |
| 2026-10-20 | [GenAI Red Teaming Manual Version 1.0](https://genai.owasp.org/resource/genai-red-teaming-manual-version-1-0/) | Guide | AI Red Teaming and Evaluation | [Guide page](red-teaming/red-teaming-manual.md) |
| 2026-09-01 | [Agent Control Standard (ACS)](https://genai.owasp.org/resource/agent-control-standard-acs/) | Tool | Agentic Security Initiative |  |
| 2026-09-01 | [GenAI Security Industry Framework Crosswalk](https://genai.owasp.org/resource/genai-security-industry-framework-crosswalk/) | Tool | Project-wide |  |
| 2026-08-03 | [OWASP GenAI LLM Top 10 2026](https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/) | Guide | Top 10 for LLM and GenAI | [Guide page](llm/2026/index.md) |
| 2026-06-28 | [Solutions Landscape – Red Teaming Taxonomy](https://genai.owasp.org/resource/solutions-landscape-red-teaming-taxonomy/) | Guide | AI Security Solutions |  |
| 2026-06-01 | [State of Agentic AI Security and Governance 2.01](https://genai.owasp.org/resource/state-of-agentic-ai-security-and-governance/) | Guide | Agentic Security Initiative | [Guide page](agentic/state-of-agentic-security.md) |
| 2026-05-25 | [AIUC-1: Crosswalks OWASP Top 10 For Agentic Applications](https://genai.owasp.org/resource/aiuc-1-crosswalks-owasp-top-10-for-agentic-applications/) | Guide | Agentic Security Initiative | [Guide page](agentic/aiuc1-agentic-crosswalk.md) |
| 2026-04-09 | [AI Security Solutions Landscape For AI and Agentic Red Teaming Q2 2026](https://genai.owasp.org/resource/ai-security-solutions-landscape-for-ai-and-agentic-red-teaming-q2-2026/) | Cheat sheet | AI Security Solutions, AI Red Teaming and Evaluation |  |
| 2026-03-17 | [AI Security Solutions Landscape for Agentic AI Q2 2026](https://genai.owasp.org/resource/ai-security-solutions-landscape-for-agentic-ai-q2-2026/) | Cheat sheet | AI Security Solutions, Agentic Security Initiative |  |
| 2026-03-17 | [Al Security Solutions Landscape For LLM and Gen Al Apps Q2 2026](https://genai.owasp.org/resource/al-security-solutions-landscape-for-llm-and-gen-al-apps-q2-2026/) | Cheat sheet | AI Security Solutions |  |
| 2026-03-17 | [OWASP GenAI Data Security Risks & Mitigations 2026](https://genai.owasp.org/resource/owasp-genai-data-security-risks-mitigations-2026/) | Guide | AI Data Security | [Guide page](data-security/dsgai/index.md) |
| 2026-02-16 | [A Practical Guide for Secure MCP Server Development](https://genai.owasp.org/resource/a-practical-guide-for-secure-mcp-server-development/) | Guide | Agentic Security Initiative | [Guide page](mcp/mcp-secure-server-dev.md) |
| 2026-02-04 | [OWASP Vendor Evaluation Criteria for AI Red Teaming Providers & Tooling v1.0](https://genai.owasp.org/resource/owasp-vendor-evaluation-criteria-for-ai-red-teaming-providers-tooling-v1-0/) | Guide | AI Red Teaming and Evaluation | [Guide page](red-teaming/red-team-vendor-eval.md) |
| 2025-12-17 | [OWASP AIBOM Generator](https://genai.owasp.org/resource/owasp-aibom-generator/) | Tool | AI Bill of Materials |  |
| 2025-12-09 | [OWASP Top 10 for Agentic Applications for 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/) | Guide | Agentic Security Initiative | [Guide page](agentic/top10/index.md) |
| 2025-11-04 | [OWASP GenAI Security Project – Solutions Reference Guide Q2\_Q3’25](https://genai.owasp.org/resource/owasp-genai-security-project-solutions-reference-guide-q2_q325/) | Guide | AI Security Solutions |  |
| 2025-11-04 | [CheatSheet – A Practical Guide for Securely Using Third-Party MCP Servers 1.0](https://genai.owasp.org/resource/cheatsheet-a-practical-guide-for-securely-using-third-party-mcp-servers-1-0/) | Guide | Agentic Security Initiative | [Guide page](mcp/mcp-third-party-cheatsheet.md) |
| 2025-09-10 | [OWASP GenAI Security Project Threat Defense COMPASS 1.0](https://genai.owasp.org/resource/owasp-genai-security-project-threat-defense-compass-1-0/) | Tool | AI Security Governance and Adoption |  |
| 2025-09-10 | [OWASP GenAI Security Project – Threat Defense COMPASS RunBook](https://genai.owasp.org/resource/owasp-genai-security-project-threat-defense-compass-runbook/) | Guide | AI Security Governance and Adoption |  |
| 2025-08-12 | [Al Security Solutions Landscape For LLM and Gen Al Apps Q2/Q3 2025](https://genai.owasp.org/resource/al-security-solutions-landscape-for-llm-and-gen-al-apps-q2-q3-2025/) | Cheat sheet | AI Security Solutions |  |
| 2025-08-12 | [FinBot Agentic AI Capture The Flag (CTF) Application](https://genai.owasp.org/resource/finbot-agentic-ai-capture-the-flag-ctf-application/) | Test app | Agentic Security Initiative |  |
| 2025-08-07 | [AI Security Solutions Landscape for Agentic AI Q3 2025](https://genai.owasp.org/resource/ai-security-solutions-landscape-for-agentic-ai-q3-2025/) | Cheat sheet | Agentic Security Initiative, AI Security Solutions |  |
| 2025-08-06 | [OWASP Gen AI – Agentic Security Top 10 Global Kickoff Presentation](https://genai.owasp.org/resource/owasp-gen-ai-agentic-security-top-10-global-kickoff-presentation/) | Presentation | Agentic Security Initiative |  |
| 2025-07-28 | [GenAI Incident Response Guide 1.0](https://genai.owasp.org/resource/genai-incident-response-guide-1-0/) | Guide | AI Threat Intelligence and Response | [Guide page](governance/incident-response-guide.md) |
| 2025-07-27 | [Securing Agentic Applications Guide 1.0](https://genai.owasp.org/resource/securing-agentic-applications-guide-1-0/) | Guide | Agentic Security Initiative |  |
| 2025-05-14 | [Agent Name Service (ANS) for Secure Al Agent Discovery v1.0](https://genai.owasp.org/resource/agent-name-service-ans-for-secure-al-agent-discovery-v1-0/) | Guide | Agentic Security Initiative | [Guide page](agentic/agent-name-service.md) |
| 2025-04-23 | [Multi-Agentic system Threat Modeling Guide v1.0](https://genai.owasp.org/resource/multi-agentic-system-threat-modeling-guide-v1-0/) | Guide | Agentic Security Initiative | [Guide page](agentic/multi-agent-threat-modeling.md) |
| 2025-04-01 | [Insecure Agent Samples](https://genai.owasp.org/resource/insecure-agent-samples/) | Code samples | Agentic Security Initiative |  |
| 2025-03-06 | [OWASP Gen AI Security Project – Agentic Threats Navigator](https://genai.owasp.org/resource/owasp-gen-ai-security-project-agentic-threats-navigator/) | Cheat sheet | Agentic Security Initiative |  |
| 2025-02-26 | [OWASP LLM Exploit Generation v1.0](https://genai.owasp.org/resource/owasp-llm-exploit-generation-v1-0-pdf/) | Guide | AI Threat Intelligence and Response |  |
| 2025-02-17 | [Agentic AI – Threats and Mitigations](https://genai.owasp.org/resource/agentic-ai-threats-and-mitigations/) | Guide | Agentic Security Initiative | [Guide page](agentic/agentic-threats-mitigations.md) |
| 2025-02-13 | [LLM and Gen AI Data Security Best Practices](https://genai.owasp.org/resource/llm-and-gen-ai-data-security-best-practices/) | Guide | AI Data Security | [Guide page](data-security/data-security-bp-v1.md) |
| 2025-01-22 | [GenAI Red Teaming Guide](https://genai.owasp.org/resource/genai-red-teaming-guide/) | Guide | AI Red Teaming and Evaluation | [Guide page](red-teaming/red-teaming-guide.md) |
| 2025-01-05 | [LLM and Generative AI Security Solutions Landscape – Q1,2025](https://genai.owasp.org/resource/llm-and-generative-ai-security-solutions-landscape-q12025/) | Guide | AI Security Solutions |  |
| 2025-01-03 | [AI Security Solution Cheat Sheet Q1-2025](https://genai.owasp.org/resource/ai-security-solution-cheat-sheet-q1-2025/) | Cheat sheet | AI Security Solutions |  |
| 2024-11-17 | [OWASP Top 10 for LLM Applications 2025](https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/) | Guide | Top 10 for LLM and GenAI | [Guide page](llm/2025/index.md) |
| 2024-10-24 | [LLM and Generative AI Security Solutions Landscape](https://genai.owasp.org/resource/llm-and-generative-ai-security-solutions-landscape/) | Guide | AI Security Solutions |  |
| 2024-10-06 | [LLM and Generative AI Security Center of Excellence Guide](https://genai.owasp.org/resource/llm-and-generative-ai-security-center-of-excellence-guide/) | Guide | AI Security Governance and Adoption |  |
| 2024-09-23 | [Guide for Preparing and Responding to Deepfake Events](https://genai.owasp.org/resource/guide-for-preparing-and-responding-to-deepfake-events/) | Guide | AI Threat Intelligence and Response |  |
| 2024-05-14 | [OWASP AI Summit @ RSAC 2024 – AI Exchange](https://genai.owasp.org/resource/owasp-ai-summit-rsac-2024-ai-exchange/) | Presentation | Project-wide |  |
| 2024-05-14 | [OWASP AI Summit @ RSAC 2024 – Solutions Framework](https://genai.owasp.org/resource/owasp-ai-summit-2024-solutions-framework/) | Presentation | AI Security Solutions |  |
| 2024-05-14 | [OWASP AI Summit @ RSAC 2024 – Where to Start – A CISO Checklist](https://genai.owasp.org/resource/owasp-ai-summit-rsac-2024-where-to-start-a-ciso-checklist/) | Presentation | Project-wide |  |
| 2024-05-14 | [OWASP AI Summit @ RSAC 2024 – Securing Generative AI Applications](https://genai.owasp.org/resource/owasp-ai-summit-rsac2024-securing-generative-ai-applications/) | Presentation | Project-wide |  |
| 2024-05-07 | [LLM Applications Cybersecurity and Governance Checklist 1.0 – French](https://genai.owasp.org/resource/llm-applications-cybersecurity-and-governance-checklist1-0-french/) | Guide | AI Security Governance and Adoption |  |
| 2024-05-07 | [LLM Applications Cybersecurity and Governance Checklist v1.1 – English](https://genai.owasp.org/resource/llm-applications-cybersecurity-and-governance-checklist-english/) | Guide | AI Security Governance and Adoption | [Guide page](governance/governance-checklist.md) |
| 2024-05-04 | [OWASP Top 10 for LLM Overview Presentation](https://genai.owasp.org/resource/owasp-top-10-for-llm-overview-presentation/) | Presentation | Top 10 for LLM and GenAI |  |
| 2024-04-11 | [LLM Top 10 for LLMs 2024](https://genai.owasp.org/resource/llm-top-10-for-llms-v1-1/) | Guide | Top 10 for LLM and GenAI |  |

Plus 17 translations of these resources, listed on the GenAI Security Project site.

## Machine Learning Security Top 10 (2023)

The ML Security Top 10 is published as web pages rather than a report, so this guide links to it rather than extracting it. The explorer's catalog lists the entries alongside the other risk lists.

<div class="grid cards compact" markdown>

-   **ML01** [Input Manipulation Attack](https://owasp.org/www-project-machine-learning-security-top-10/docs/ML01_2023-Input_Manipulation_Attack)
-   **ML02** [Data Poisoning Attack](https://owasp.org/www-project-machine-learning-security-top-10/docs/ML02_2023-Data_Poisoning_Attack)
-   **ML03** [Model Inversion Attack](https://owasp.org/www-project-machine-learning-security-top-10/docs/ML03_2023-Model_Inversion_Attack)
-   **ML04** [Membership Inference Attack](https://owasp.org/www-project-machine-learning-security-top-10/docs/ML04_2023-Membership_Inference_Attack)
-   **ML05** [Model Theft](https://owasp.org/www-project-machine-learning-security-top-10/docs/ML05_2023-Model_Theft)
-   **ML06** [AI Supply Chain Attacks](https://owasp.org/www-project-machine-learning-security-top-10/docs/ML06_2023-AI_Supply_Chain_Attacks)
-   **ML07** [Transfer Learning Attack](https://owasp.org/www-project-machine-learning-security-top-10/docs/ML07_2023-Transfer_Learning_Attack)
-   **ML08** [Model Skewing](https://owasp.org/www-project-machine-learning-security-top-10/docs/ML08_2023-Model_Skewing)
-   **ML09** [Output Integrity Attack](https://owasp.org/www-project-machine-learning-security-top-10/docs/ML09_2023-Output_Integrity_Attack)
-   **ML10** [Model Poisoning](https://owasp.org/www-project-machine-learning-security-top-10/docs/ML10_2023-Model_Poisoning)

</div>

<small>Project names, tiers, descriptions and links come from the OWASP project registry and genai.owasp.org (© OWASP Foundation contributors, CC BY-SA 4.0), retrieved 2026-12-11. Which projects count as AI-related, the grouping, topics and summaries marked *editorial* are this guide's, kept in `sources/projects.yml`.</small>
