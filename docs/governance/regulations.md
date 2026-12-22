---
title: AI regulations and what they ask of agentic systems
description: Laws, regulations and standards that put obligations on AI agents, by jurisdiction and obligation area.
---

# :material-gavel: AI regulations and what they ask of agentic systems

<p class="lead" style="--accent:#f08c00">22 laws, regulations and standards from the OWASP [State of Agentic AI Security and Governance](../agentic/state-of-agentic-security.md) report, with how strongly each bears on nine areas of an agentic system.</p>

!!! warning "Not legal advice"
    This summarises the report contributors' analysis at the time of writing. Dates and status change often, and several instruments are contested or delayed. Confirm obligations with counsel for your jurisdiction.

[:material-view-dashboard-variant-outline: Interactive heatmap](https://akashtalole.github.io/AI-OWASP/grc.html?tab=regulations){ .md-button .md-button--primary }

Levels: <span class="lvpill" style="--c:#c92a2a">High</span> Strong, specific obligations for agentic systems · <span class="lvpill" style="--c:#e8590c">Medium</span> Relevant obligations, less specific to agents · <span class="lvpill" style="--c:#c99a06">Low</span> Principles or voluntary guidance · <span class="lvpill" style="--c:#7048e8">Contested</span> Obligation under legal or political challenge · <span class="lvpill" style="--c:#868e96">Reduced</span> Obligation recently reduced or revoked

## At a glance

| Jurisdiction | Instrument | Obligations for agentic AI |
|---|---|---|
| European Union | EU Artificial Intelligence Act | <span class="lvpill" style="--c:#c92a2a" title="High">High</span> Autonomy/Tool Use<br><span class="lvpill" style="--c:#c92a2a" title="High">High</span> Human Oversight<br><span class="lvpill" style="--c:#c92a2a" title="High">High</span> Monitoring/Auditability<br><span class="lvpill" style="--c:#c92a2a" title="High">High</span> Evaluation/Red-Teaming<br><span class="lvpill" style="--c:#c92a2a" title="High">High</span> Supply Chain |
| European Union | Council of Europe Framework Convention on AI | <span class="lvpill" style="--c:#c92a2a" title="High">High</span> Human Oversight<br><span class="lvpill" style="--c:#e8590c" title="Medium">Medium</span> Monitoring/Auditability<br><span class="lvpill" style="--c:#e8590c" title="Medium">Medium</span> Identity/Authorization |
| European Union | Digital Operational Resilience Act (DORA) | <span class="lvpill" style="--c:#c92a2a" title="High">High</span> Monitoring/Auditability<br><span class="lvpill" style="--c:#c92a2a" title="High">High</span> Evaluation/Red-Teaming<br><span class="lvpill" style="--c:#c92a2a" title="High">High</span> Supply Chain |
| United States (federal) | DHS AI Safety and Security Guidelines | <span class="lvpill" style="--c:#c92a2a" title="High">High</span> Autonomy/Tool Use<br><span class="lvpill" style="--c:#c92a2a" title="High">High</span> Monitoring/Auditability<br><span class="lvpill" style="--c:#c92a2a" title="High">High</span> Supply Chain<br><span class="lvpill" style="--c:#e8590c" title="Medium">Medium</span> Incident Reporting<br><span class="lvpill" style="--c:#e8590c" title="Medium">Medium</span> Evaluation/Red-Teaming |
| United States (federal) | Executive Order 14365: Ensuring a National Policy Framework for AI | <span class="lvpill" style="--c:#c92a2a" title="High">High</span> Monitoring/Auditability<br><span class="lvpill" style="--c:#7048e8" title="Contested">Contested</span> Human Oversight<br><span class="lvpill" style="--c:#7048e8" title="Contested">Contested</span> Incident Reporting |
| United States (federal) | Executive Order 14179: Removing Barriers to American Leadership in AI | <span class="lvpill" style="--c:#868e96" title="Reduced">Reduced</span> Monitoring/Auditability<br><span class="lvpill" style="--c:#868e96" title="Reduced">Reduced</span> Evaluation/Red-Teaming |
| United States (states) | California FEHA Regulations | <span class="lvpill" style="--c:#c92a2a" title="High">High</span> Human Oversight<br><span class="lvpill" style="--c:#e8590c" title="Medium">Medium</span> Evaluation/Red-Teaming |
| United States (states) | California SB 53 (Transparency in Frontier AI Act) | <span class="lvpill" style="--c:#c92a2a" title="High">High</span> Incident Reporting<br><span class="lvpill" style="--c:#c92a2a" title="High">High</span> Evaluation/Red-Teaming<br><span class="lvpill" style="--c:#e8590c" title="Medium">Medium</span> Supply Chain |
| United States (states) | Colorado SB 24-205 (Consumer Protections for AI) | <span class="lvpill" style="--c:#c92a2a" title="High">High</span> Autonomy/Tool Use<br><span class="lvpill" style="--c:#c92a2a" title="High">High</span> Human Oversight<br><span class="lvpill" style="--c:#e8590c" title="Medium">Medium</span> Monitoring/Auditability |
| United States (states) | Illinois HB 3773 | <span class="lvpill" style="--c:#c92a2a" title="High">High</span> Human Oversight |
| United Kingdom | UK AI Cyber Security Code of Practice | <span class="lvpill" style="--c:#c92a2a" title="High">High</span> Autonomy/Tool Use<br><span class="lvpill" style="--c:#c92a2a" title="High">High</span> Supply Chain<br><span class="lvpill" style="--c:#c92a2a" title="High">High</span> Memory/State<br><span class="lvpill" style="--c:#e8590c" title="Medium">Medium</span> Evaluation/Red-Teaming |
| United Kingdom | UK AI Regulatory Framework | <span class="lvpill" style="--c:#c92a2a" title="High">High</span> Human Oversight<br><span class="lvpill" style="--c:#e8590c" title="Medium">Medium</span> Monitoring/Auditability<br><span class="lvpill" style="--c:#e8590c" title="Medium">Medium</span> Identity/Authorization |
| Asia-Pacific and Middle East | China AI Governance Framework | <span class="lvpill" style="--c:#c92a2a" title="High">High</span> Autonomy/Tool Use<br><span class="lvpill" style="--c:#c92a2a" title="High">High</span> Monitoring/Auditability<br><span class="lvpill" style="--c:#e8590c" title="Medium">Medium</span> Memory/State |
| Asia-Pacific and Middle East | India AI Governance Guidelines | <span class="lvpill" style="--c:#c92a2a" title="High">High</span> Human Oversight<br><span class="lvpill" style="--c:#e8590c" title="Medium">Medium</span> Monitoring/Auditability<br><span class="lvpill" style="--c:#e8590c" title="Medium">Medium</span> Evaluation/Red-Teaming |
| Asia-Pacific and Middle East | Japan AI Promotion Act | <span class="lvpill" style="--c:#c99a06" title="Low">Low</span> Human Oversight<br><span class="lvpill" style="--c:#c99a06" title="Low">Low</span> Monitoring/Auditability |
| Asia-Pacific and Middle East | SDAIA Ethics Principles (Saudi Arabia) | <span class="lvpill" style="--c:#e8590c" title="Medium">Medium</span> Human Oversight<br><span class="lvpill" style="--c:#c99a06" title="Low">Low</span> Monitoring/Auditability |
| International standards and frameworks | CoSAI Agentic Security Frameworks | <span class="lvpill" style="--c:#c92a2a" title="High">High</span> Monitoring/Auditability<br><span class="lvpill" style="--c:#c92a2a" title="High">High</span> Supply Chain<br><span class="lvpill" style="--c:#c92a2a" title="High">High</span> Identity/Authorization<br><span class="lvpill" style="--c:#c92a2a" title="High">High</span> Multi-Agent Orchestration |
| International standards and frameworks | CSA MAESTRO Framework | <span class="lvpill" style="--c:#c92a2a" title="High">High</span> Memory/State<br><span class="lvpill" style="--c:#c92a2a" title="High">High</span> Multi-Agent Orchestration<br><span class="lvpill" style="--c:#e8590c" title="Medium">Medium</span> Evaluation/Red-Teaming |
| International standards and frameworks | ETSI Securing AI (SAI) | <span class="lvpill" style="--c:#c92a2a" title="High">High</span> Autonomy/Tool Use<br><span class="lvpill" style="--c:#c92a2a" title="High">High</span> Human Oversight<br><span class="lvpill" style="--c:#c92a2a" title="High">High</span> Supply Chain<br><span class="lvpill" style="--c:#e8590c" title="Medium">Medium</span> Monitoring/Auditability |
| Sector-specific | Basel Committee AI Risk Management | <span class="lvpill" style="--c:#c92a2a" title="High">High</span> Monitoring/Auditability<br><span class="lvpill" style="--c:#c92a2a" title="High">High</span> Evaluation/Red-Teaming<br><span class="lvpill" style="--c:#e8590c" title="Medium">Medium</span> Human Oversight<br><span class="lvpill" style="--c:#e8590c" title="Medium">Medium</span> Supply Chain |
| Sector-specific | FDA AI/ML Guidelines | <span class="lvpill" style="--c:#c92a2a" title="High">High</span> Human Oversight<br><span class="lvpill" style="--c:#c92a2a" title="High">High</span> Monitoring/Auditability<br><span class="lvpill" style="--c:#c92a2a" title="High">High</span> Evaluation/Red-Teaming<br><span class="lvpill" style="--c:#e8590c" title="Medium">Medium</span> Supply Chain |
| Sector-specific | HITRUST AI Security Assessment | <span class="lvpill" style="--c:#c92a2a" title="High">High</span> Monitoring/Auditability<br><span class="lvpill" style="--c:#c92a2a" title="High">High</span> Supply Chain |

## European Union

### EU Artificial Intelligence Act

**Key dates:** Entered into force August 1, 2024. Prohibitions effective February 2, 2025. GPAI Code of Practice finalized July 2025; provider obligations apply August 2, 2025. High-risk requirements enforceable August 2, 2026. Digital Omnibus proposal (November 2025) would delay high-risk deadlines to December 2027, pending trilogue confirmation. This is not yet finalized as of Q1 2026.

- <span class="lvpill" style="--c:#c92a2a">High</span> **Autonomy/Tool Use.** Article 6 and Annex III classify autonomous safety-critical AI as high-risk by default; each tool integration point becomes a conformity assessment boundary.
- <span class="lvpill" style="--c:#c92a2a">High</span> **Monitoring/Auditability.** Article 72 mandates post-market monitoring covering behavioral drift, not just static performance; Article 62 requires mandatory serious incident reporting.
- <span class="lvpill" style="--c:#c92a2a">High</span> **Supply Chain.** Article 25 distributes responsibilities along the AI value chain; deployers must verify provider compliance across every component an agent invokes.
- <span class="lvpill" style="--c:#c92a2a">High</span> **Human Oversight.** Article 14 mandates qualified personnel who can override autonomous decisions, requiring strategic control points and risk-based escalation rather than per-action approval.
- <span class="lvpill" style="--c:#c92a2a">High</span> **Evaluation/Red-Teaming.** GPAI systemic-risk models require red-team evaluations at RAND Security Level 3, lifecycle risk management, and annual safety reporting.

### Council of Europe Framework Convention on AI

**Key dates:** Opened September 5, 2024 (CETS No. 225). Entered into force November 1, 2025. Ratified by UK, France, Norway. Signed by US, EU, Israel, and 10+ countries.

- <span class="lvpill" style="--c:#c92a2a">High</span> **Human Oversight.** Treaty-level obligations for meaningful human control over AI systems affecting fundamental rights. Autonomous agents deployed by or on behalf of government agencies face the highest scrutiny.
- <span class="lvpill" style="--c:#e8590c">Medium</span> **Monitoring/Auditability.** Requires appropriate measures to identify, assess, and mitigate risks, implying ongoing evaluation for adaptive systems.
- <span class="lvpill" style="--c:#e8590c">Medium</span> **Identity/Authorization.** Accountability requirements demand clear attribution of agent actions to responsible public-sector entities.

### Digital Operational Resilience Act (DORA)

**Key dates:** Full application January 17, 2025. First registers of information due April 30, 2025. ESAs designate critical ICT third-party providers November 2025.

- <span class="lvpill" style="--c:#c92a2a">High</span> **Monitoring/Auditability.** Continuous monitoring of agent behavior in financial processes with documented baselines and automated deviation detection.
- <span class="lvpill" style="--c:#c92a2a">High</span> **Evaluation/Red-Teaming.** Annual TLPT requirements extend to adversarial evaluation of agent decision-making, tool invocation patterns, and manipulation resistance.
- <span class="lvpill" style="--c:#c92a2a">High</span> **Supply Chain.** AI model and orchestration platform vendors may face critical third-party provider designation with direct ESA oversight.

## United States (federal)

### DHS AI Safety and Security Guidelines

**Key dates:** Published April 2024 in response to Executive Order 14110. Developed by DHS in coordination with CISA, with input from 16 Sector Risk Management Agencies. CISA/NCSC co-developed Guidelines for Secure AI System Development published November 2023. Cross-Sector AI Risk Analysis completed January 2024. CISA/NSA joint guidance on AI agents in OT published December 2025, co-authored with eight allied nations.

- <span class="lvpill" style="--c:#c92a2a">High</span> **Monitoring/Auditability.** Continuous risk assessment model for AI applications across critical infrastructure sectors. Mandates sector-wide reporting protocols for AI-related incidents, including adversarial attacks, system failures, and unanticipated AI behaviors.
- <span class="lvpill" style="--c:#c92a2a">High</span> **Supply Chain.** Establishes security guidelines for AI components, training data integrity, and AI supply chain risk management. Minimum security requirements for AI vendors and third-party developers working with critical infrastructure operators.
- <span class="lvpill" style="--c:#c92a2a">High</span> **Autonomy/Tool Use.** December 2025 OT guidance establishes clear boundaries for agent authority over physical actuators in industrial environments. Agents operating in OT must respect Purdue Model layer separation and safety-instrumented system constraints under IEC 62443.
- <span class="lvpill" style="--c:#e8590c">Medium</span> **Incident Reporting.** Defines AI-specific recovery and continuity planning strategies. Sector-wide reporting covers agent-caused anomalies, not just traditional cybersecurity incidents.
- <span class="lvpill" style="--c:#e8590c">Medium</span> **Evaluation/Red-Teaming.** Aligns with NIST adversarial machine-learning taxonomy for testing AI systems in critical infrastructure contexts.

### Executive Order 14365: Ensuring a National Policy Framework for AI

**Key dates:** December 11, 2025. DOJ AI Litigation Task Force established by January 10, 2026. Commerce state law report, FTC policy statement, and FCC rulemaking all due March 11, 2026.

- <span class="lvpill" style="--c:#c92a2a">High</span> **Monitoring/Auditability.** Creates a volatile compliance environment for multi-state agentic deployments. Organizations cannot yet determine which state obligations will survive federal preemption.
- <span class="lvpill" style="--c:#7048e8">Contested</span> **Incident Reporting.** Directly threatens state-level reporting mandates (CA 15-day, NY 72-hour). Organizations should plan for the most restrictive timeline until preemption is resolved.
- <span class="lvpill" style="--c:#7048e8">Contested</span> **Human Oversight.** State mandates for meaningful human review of AI decisions face potential invalidation. Organizations should maintain oversight controls regardless, as federal alternatives are expected to impose comparable requirements.

### Executive Order 14179: Removing Barriers to American Leadership in AI

**Key dates:** January 20, 2025. Revoked Biden EO 14110 immediately.

- <span class="lvpill" style="--c:#868e96">Reduced</span> **Evaluation/Red-Teaming.** No federal obligation for pre-deployment red-team evaluations of frontier models used in agentic systems.
- <span class="lvpill" style="--c:#868e96">Reduced</span> **Monitoring/Auditability.** Limited federal visibility into frontier model deployments, capabilities, and incident histories. Burden shifts to voluntary frameworks and state laws.

## United States (states)

### California FEHA Regulations

**Key dates:** Effective October 2025.

- <span class="lvpill" style="--c:#c92a2a">High</span> **Human Oversight.** Employers bear full liability for discriminatory outcomes from agentic hiring tools regardless of vendor representations. Creates direct incentive for meaningful pre-deployment testing and ongoing monitoring of vendor-supplied agent behavior.
- <span class="lvpill" style="--c:#e8590c">Medium</span> **Evaluation/Red-Teaming.** Practical compliance requires employers to independently validate vendor AI systems for disparate impact, not rely on vendor-provided audit reports alone.

### California SB 53 (Transparency in Frontier AI Act)

**Key dates:** Signed September 29, 2025. Effective January 1, 2026.

- <span class="lvpill" style="--c:#c92a2a">High</span> **Evaluation/Red-Teaming.** Transparency reports must document safety testing of agentic use cases; covers fine-tuned derivatives.
- <span class="lvpill" style="--c:#c92a2a">High</span> **Incident Reporting.** 15-day window for critical safety incidents involving unauthorized agent actions or harmful outputs.
- <span class="lvpill" style="--c:#e8590c">Medium</span> **Supply Chain.** Coverage of fine-tuned derivatives means organizations deploying custom agents built on frontier models inherit the developer's reporting and transparency obligations.

### Colorado SB 24-205 (Consumer Protections for AI)

**Key dates:** Signed May 2024. Delayed to June 30, 2026 by SB 25B-004. Explicitly named in December 2025 Trump EO.

- <span class="lvpill" style="--c:#c92a2a">High</span> **Autonomy/Tool Use.** Broad consequential-decision definition captures most agentic deployments in covered sectors; per-consumer penalties accumulate rapidly for agents making thousands of daily decisions.
- <span class="lvpill" style="--c:#c92a2a">High</span> **Human Oversight.** Mandatory meaningful human review of adverse decisions. The scale mismatch between agent decision velocity and human review capacity makes this the most operationally challenging requirement in the law.
- <span class="lvpill" style="--c:#e8590c">Medium</span> **Monitoring/Auditability.** Annual impact assessments and documented risk management practices. Faces highest federal preemption risk among state AI laws.

### Illinois HB 3773

**Key dates:** Effective January 1, 2026.

- <span class="lvpill" style="--c:#c92a2a">High</span> **Human Oversight.** Private right of action creates direct liability exposure for agentic hiring systems, exposing deployers to individual lawsuits rather than solely regulatory enforcement.

## United Kingdom

### UK AI Cyber Security Code of Practice

**Key dates:** Published January 31, 2025. Submitted to ETSI for international baseline standards. Informed ETSI EN 304 223.

- <span class="lvpill" style="--c:#c92a2a">High</span> **Autonomy/Tool Use.** Prompt injection and data poisoning controls apply to every agent tool integration point. Principles explicitly address agentic attack vectors.
- <span class="lvpill" style="--c:#c92a2a">High</span> **Memory/State.** Data integrity protections extend to RAG knowledge bases, conversation histories, and persistent agent memory stores.
- <span class="lvpill" style="--c:#c92a2a">High</span> **Supply Chain.** Third-party model and data provenance required for every component in the agent execution chain. Covers the full dependency graph including dynamically discovered tools.
- <span class="lvpill" style="--c:#e8590c">Medium</span> **Evaluation/Red-Teaming.** Adversarial testing principles align with agent-specific threat models. Informs ETSI EN 304 223 baseline standard, positioning UK guidance for international adoption.

### UK AI Regulatory Framework

**Key dates:** White Paper March 2023. ICO statutory code expected autumn 2025. Data Use and Access Act AI assessment due March 2026. No AI Bill before late 2026.

- <span class="lvpill" style="--c:#c92a2a">High</span> **Human Oversight.** Contestability principle combined with expected ICO provisions will create binding rights to challenge agent decisions affecting UK residents. Multi-sector agents face different contestability requirements per regulator.
- <span class="lvpill" style="--c:#e8590c">Medium</span> **Monitoring/Auditability.** AI Safety Institute frontier evaluations include assessment of autonomous capabilities and self-replication risk (RepliBench). Results inform regulatory posture across sectors.
- <span class="lvpill" style="--c:#e8590c">Medium</span> **Identity/Authorization.** FCA and ICO may impose sector-specific identity and access requirements for agents operating in financial services and data processing respectively.

## Asia-Pacific and Middle East

### China AI Governance Framework

**Key dates:** GenAI Interim Measures effective July 2023. AI Labeling Measures effective September 2025. CSL amendments adding AI provisions 2025. Algorithmic registration with CAC required.

- <span class="lvpill" style="--c:#c92a2a">High</span> **Monitoring/Auditability.** Embedded provenance metadata in all agent outputs exceeds most jurisdictions' transparency requirements. Algorithmic registration creates a government-maintained inventory of deployed AI systems.
- <span class="lvpill" style="--c:#c92a2a">High</span> **Autonomy/Tool Use.** Real-time content compliance checks required at every agent output point. Agents must filter outputs against prohibited content categories before delivery.
- <span class="lvpill" style="--c:#e8590c">Medium</span> **Memory/State.** Data localization requirements constrain cross-border agent architectures. Training data, inference data, and agent memory stores for Chinese users must remain within China's borders.

### India AI Governance Guidelines

**Key dates:** Released November 5, 2025 by Ministry of Electronics and Information Technology (MeitY) under the IndiaAI Mission.

- <span class="lvpill" style="--c:#c92a2a">High</span> **Human Oversight.** People-first principle places strong emphasis on human-centric design, requiring meaningful human oversight and clear allocation of responsibility for agent actions.
- <span class="lvpill" style="--c:#e8590c">Medium</span> **Evaluation/Red-Teaming.** AISI-led evaluation mechanisms reinforce logging, bias mitigation, and incident response practices relevant to multi-agent and self-evolving architectures.
- <span class="lvpill" style="--c:#e8590c">Medium</span> **Monitoring/Auditability.** Transparency and "understandable by design" requirements elevate explainability and reporting obligations. High-risk agentic deployments expected to operate through sandbox pilots with defined techno-legal safeguards.

### Japan AI Promotion Act

**Key dates:** Enacted 2025. AI Basic Plan published December 2025.

- <span class="lvpill" style="--c:#c99a06">Low</span> **Human Oversight.** Principles-based approach encourages but does not mandate specific oversight mechanisms for autonomous systems.
- <span class="lvpill" style="--c:#c99a06">Low</span> **Monitoring/Auditability.** No binding monitoring or reporting requirements. Track financial, healthcare, and manufacturing regulator guidance for sector-specific obligations as they emerge.

### SDAIA Ethics Principles (Saudi Arabia)

**Key dates:** Published 2023 by the Saudi Data and Artificial Intelligence Authority.

- <span class="lvpill" style="--c:#e8590c">Medium</span> **Human Oversight.** Voluntary principles emphasize human oversight and ethical design for autonomous systems. No binding enforcement mechanism or penalty regime.
- <span class="lvpill" style="--c:#c99a06">Low</span> **Monitoring/Auditability.** Principles encourage transparency and accountability but establish no specific monitoring requirements or compliance pathway for agentic deployments.

## International standards and frameworks

### CoSAI Agentic Security Frameworks

**Key dates:** Secure-by-Design Principles July 2025. AI Incident Response Framework October 2025. MCP Security White Paper January 2026. ML Signing and Attestation ongoing.

- <span class="lvpill" style="--c:#c92a2a">High</span> **Identity/Authorization.** Introduces Agentic Zero Trust with micro-segmentation of agent functions and continuous behavioral validation.
- <span class="lvpill" style="--c:#c92a2a">High</span> **Multi-Agent Orchestration.** Treats agent-to-agent communication as an attack vector requiring mutual authentication. IR Framework covers five distinct agentic architecture patterns.
- <span class="lvpill" style="--c:#c92a2a">High</span> **Supply Chain.** SLSA adaptation for model artifacts with training data governance. ML Signing provides cryptographic attestation for model provenance.
- <span class="lvpill" style="--c:#c92a2a">High</span> **Monitoring/Auditability.** MCP Security White Paper provides the most granular threat taxonomy for tool invocation protocols, identifying 12 distinct categories including tool poisoning, rug pulls, and cross-origin escalation.

### CSA MAESTRO Framework

**Key dates:** Published February 6, 2025 by Cloud Security Alliance. Open-source threat analyzer tool available. Integrated into the IriusRisk platform.

- <span class="lvpill" style="--c:#c92a2a">High</span> **Multi-Agent Orchestration.** Specific threat models for collaborative and hierarchical agent patterns including inter-agent identity attacks. Cross-layer threat propagation analysis maps how compromise at one layer cascades through others.
- <span class="lvpill" style="--c:#c92a2a">High</span> **Memory/State.** Layer 2 (Data Operations) covers memory injection and poisoning threats with structured mitigation guidance.
- <span class="lvpill" style="--c:#e8590c">Medium</span> **Evaluation/Red-Teaming.** Open-source threat analyzer tool operationalizes the seven-layer model for practitioner use. Integrated into commercial threat modeling platforms.

### ETSI Securing AI (SAI)

**Key dates:** ETSI TS 104 223 published as initial specification. TR 104 159 Implementation Guide provides scenario-based guidance. EN 304 223 succeeds TS 104 223 following harmonization with EU, CEN/CENELEC, NIST, and other standards bodies. Written with contributions from ASI co-lead John Sotiropoulos.

- <span class="lvpill" style="--c:#c92a2a">High</span> **Autonomy/Tool Use.** Several principles explicitly address agentic systems including prompt injection mitigation, data poisoning defenses, and supply chain integrity for AI components.
- <span class="lvpill" style="--c:#c92a2a">High</span> **Human Oversight.** The Implementation Guide (TR 104 159) provides examples on different forms of human oversight across deployment scenarios, making this one of the few standards with practical guidance on oversight design for autonomous systems.
- <span class="lvpill" style="--c:#c92a2a">High</span> **Supply Chain.** Provenance and integrity requirements cover model artifacts, training data, and runtime components. Applicable to the full agent execution chain.
- <span class="lvpill" style="--c:#e8590c">Medium</span> **Monitoring/Auditability.** Lifecycle coverage from design through end-of-life. Principles address ongoing monitoring requirements that extend to agent behavioral baselines and deviation detection.

## Sector-specific

### Basel Committee AI Risk Management

**Key dates:** Initial guidelines published January 2024. Full compliance expected for global banks December 2025.

- <span class="lvpill" style="--c:#c92a2a">High</span> **Evaluation/Red-Teaming.** Agents making credit, trading inherit the institution's existing model risk management obligations. Standard model validation cycles assume static models; adaptive agents need continuous evaluation pipelines that can keep pace with model and behavioral drift.
- <span class="lvpill" style="--c:#c92a2a">High</span> **Monitoring/Auditability.** Automated audit trails for AI-driven transactions. Real-time anomaly detection required in high-frequency trading systems. Agents handling financial decisions inherit the full model risk management obligations of the institution.
- <span class="lvpill" style="--c:#e8590c">Medium</span> **Human Oversight.** Human review of AI-driven trading anomalies required before execution. Static validation benchmarks conflict with adaptive agent decision-making, creating tension between compliance and operational speed.
- <span class="lvpill" style="--c:#e8590c">Medium</span> **Supply Chain.** Encryption of AI model weights in fraud detection systems. Cross-border compliance requirements for multinational AI deployments using agents that access market data across jurisdictions.

### FDA AI/ML Guidelines

**Key dates:** Guidance on AI/ML-enabled device submissions April 2023. Final guidance on predetermined change control plans (PCCPs) for AI/ML-enabled devices December 2024. Draft guidance on AI-enabled device software functions January 2025. Draft guidance on AI for regulatory decision-making January 2025.

- <span class="lvpill" style="--c:#c92a2a">High</span> **Evaluation/Red-Teaming.** Clinical validation across diverse patient demographics required before deployment. Real-world performance monitoring mandated for diagnostic algorithms. PCCPs must describe the types of changes anticipated, the methodology for implementing changes, and performance standards that trigger human review.
- <span class="lvpill" style="--c:#c92a2a">High</span> **Monitoring/Auditability.** Continuous reporting of AI-driven diagnostic errors. Software updates tracked for algorithmic drift. Clinician-interpretable rationale required for treatment recommendations. Audit trails mandatory for AI-driven patient triage decisions.
- <span class="lvpill" style="--c:#c92a2a">High</span> **Human Oversight.** Human sign-off required on material algorithm changes. Fixed performance benchmarks must be met pre-deployment. Agents that self-improve through patient data encounter tension between adaptive learning and FDA validation requirements.
- <span class="lvpill" style="--c:#e8590c">Medium</span> **Supply Chain.** HIPAA-compliant training data governance. Model provenance documentation required, covering where models originate and how they were built. Standardized APIs required for multi-hospital AI deployments to ensure interoperability without compromising performance.

### HITRUST AI Security Assessment

**Key dates:** Launched February 2024. Initial adoption by early AI security adopters in healthcare and financial services March 2024. Broader industry adoption expected through 2025.

- <span class="lvpill" style="--c:#c92a2a">High</span> **Monitoring/Auditability.** Controls apply to agentic systems processing PHI or financial data. Assessment covers agent access controls, data handling, and runtime monitoring requirements. Shared responsibility model allows organizations to inherit compliance from cloud service providers and AI model providers.
- <span class="lvpill" style="--c:#c92a2a">High</span> **Supply Chain.** AI supply chain risks in model training and deployment explicitly covered. Control inheritance model addresses the multi-vendor reality of agentic deployments where agents invoke tools and models from different providers.

<small>Source: OWASP State of Agentic AI Security and Governance, Appendix 2: Global Regulatory and Compliance Landscape, CC BY-SA 4.0. The EU AI Act and DORA are also mapped article by article to OWASP risks in the [framework crosswalk](frameworks.md).</small>
