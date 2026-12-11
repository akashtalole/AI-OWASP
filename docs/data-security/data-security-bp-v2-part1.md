---
title: GenAI Data Security Best Practices v2 - Part 1
description: This chapter is repeated at the front of every part of the series. If you have already read it in another part, skip to the part's first chapter.
---

# GenAI Data Security Best Practices v2 - Part 1

<div class="meta-row" style="--accent:#1c7ed6"><span class="pill">AI Data Security</span><span class="pill pill--ghost">v2.0</span><span class="pill pill--ghost">Published 2026-11-02</span><span class="pill pill--ghost">45 pages</span><span class="pill pill--ghost">10,192 words</span></div>

[:material-file-pdf-box: Download PDF](https://genai.owasp.org/download/58280/){ .md-button .md-button--primary } [:material-open-in-new: Report page](https://genai.owasp.org/resource/genai-data-security-best-practices-v2-part1/){ .md-button }

!!! abstract "In one paragraph"
    This chapter is repeated at the front of every part of the series. If you have already read it in another part, skip to the part's first chapter.

## :material-map-outline: Chapter map

```mermaid
flowchart LR
  R(["Data Security BP v2 - Part 1"])
  R --> C0["About This Series — How the Parts Fit…"]
  R --> C1["Why Version 2?"]
  R --> C2["Chapter 1 — Introduction and Scope"]
  R --> C3["Chapter 2 — GenAI Data Security Fundamentals"]
  R --> C4["Chapter 3 — AI Data Security Posture…"]
  style R fill:#1c7ed622,stroke:#1c7ed6,stroke-width:2px
```

## :material-book-open-page-variant-outline: Chapter digest

### About This Series — How the Parts Fit Together

This chapter is repeated at the front of every part of the series. If you have already read it in another part, skip to the part's first chapter.

??? note "What You Are Holding"
    GenAI Data Security Best Practices v2 is the implementation playbook that accompanies OWASP GenAI Data Security Risks and Mitigations 2026. The companion document enumerates the 21 data-security risks specific to GenAI systems ([DSGAI01](dsgai/dsgai01.md "Sensitive Data Leakage")–[DSGAI21](dsgai/dsgai21.md "Disinformation & Integrity Attacks via Data Poisoning")) and answers what can go wrong; this guide answers what to actually do about it — architectural patterns, tiered controls, tooling references, and compliance mappings for every team building, deploying, or operating a GenAI system.


??? note "The Foundation Every Part Assumes"
    Part 1 (Foundation, Scope & AI-DSPM) is the root of the series and the recommended starting point regardless of which part brought you here. It establishes three things every subsequent part builds on: If you read nothing else before your part of interest, read those three chapters. Everything else in the series is written against them.

    - The scope and conventions (Chapter 1) — the relationship to the companion risk document, the DSGAI risk-reference convention, the Tier 1 / Tier 2 / Tier 3 maturity semantics (Foundational → Hardening → Advanced), and the Build / Buy scope tags used in every chapter.
    - The fundamentals (Chapter 2) — the GenAI data surface, the context window as a trust-domain fusion problem, and the six core principles (minimization, isolation, lifecycle rigor, integrity, continuous monitoring, zero trust in the model) that every pattern in Parts 2–12 instantiates.
    - The operating discipline (Chapter 3) — AI-DSPM, the continuous inventory, classification, and posture-management program that tells every downstream control what exists and where it lives. The patterns in Parts 2–12 assume this inventory and act on it.

??? note "The Series at a Glance — Part Title Chapters What it covers Builds on"
    1 Foundation, Scope Front matter + Scope, fundamentals, and the AI- — (root of the series) & AI-DSPM Ch 1–3 DSPM operating discipline 2 Data Governance & Ch 4 Classification, metadata envelopes, Part 1 (inventory, Lifecycle retention, erasure, lineage / AI-BOM — principles) the governance substrate

    - **Part Title Chapters What it covers Builds on** — 7 Observability Ch 14–15 Making telemetry a governed Parts 1–6 (every prior Posture & capability rather than a leakage control emits telemetry Multimodal Leakage surface; multimodal capture and this part governs) cross-channel leakage

??? note "How the Parts Depend on Each Other"
    The series follows data through a GenAI system, and the dependencies follow the data — each part below builds on the ones above it: Part 3 Training, RAG, Vector Stores — what goes INTO models and indexes

    - **Part 1 Foundation & AI-DSPM — the root** — Part 2 Governance & Lifecycle — the substrate: classification, lineage, erasure
    - The metadata envelope (Part 2) is read by nearly every downstream pattern — retrieval boundaries in Part 3, agent authorization in Part 4, output classification in Part 5, telemetry governance in Part 7, erasure scoping in Part 10.
    - The lineage substrate (Parts 2–3) is what makes erasure provable, incident scoping fast, and compliance documentation generable — it appears as a dependency in Parts 8, 10, and 11.
    - The tiered maturity model (Tier 1 Foundational → Tier 2 Hardening → Tier 3 Advanced) is consistent across every chapter in every part; an organization can locate itself at one tier across the whole series and mature deliberately.

??? note "How to Use This Part"
    If you are new to the series: read Part 1 first (or at minimum its Chapters 1–3), then return here. If you are reading role-first: CISOs and risk leaders will find their center of gravity in Parts 1, 6, 11, and 12; security architects and engineers in Parts 2–5 and 7–10; developers and ML engineers in Parts 3–5 and 8–9. Every chapter states its audience assumptions in its scope section.


<small>:material-file-document-outline: [Read this chapter in the PDF (p. 5)](https://genai.owasp.org/download/58280/#page=5)</small>

### Why Version 2?

The original LLM and Gen AI Data Security Best Practices Guide (February 2025) established a foundational framework for protecting data in Large Language Model deployments. In the sixteen months since its publication, the threat landscape has moved faster than any single document could anticipate:

- Large-scale adoption of agentic and multi-agent systems has created sprawling Non-Human Identity (NHI) surfaces and cross-boundary data flows that did not exist at enterprise scale when v1 was written.
- Retrieval-Augmented Generation (RAG) has become the dominant production architecture, introducing vector stores, embedding pipelines, and retrieval-time access control as first-class security problems.
- Model Context Protocol (MCP) and tool-calling integrations have extended the data perimeter to third-party plugins, external APIs, and browser-embedded assistants.
- Multimodal inputs — images, audio, video, documents — have expanded the leakage surface beyond text-based filtering controls.
- Real-world incidents — including documented prompt-injection exfiltration against Microsoft Copilot

??? note "(EchoLeak / CVE-2025-32711)1, Google Gemini (the 'Gemini Trifecta')2, Sourcegraph Amp3, and the Cline VS Code assistant4 in 2025, and the Grok disinformation incidents5 — have validated threat models that were previously theoretical.6"
    1Microsoft 365 Copilot "EchoLeak" — first zero-click indirect prompt-injection data-exfiltration in a production LLM system; CVE-2025-32711. Aim Labs / Aim Security, June 2025. 2Google Gemini "Gemini Trifecta" — three indirect-prompt-injection issues across Cloud Assist, Search Personalization, and the Browsing Tool. Tenable Research, September 2025.

    - GenAI Data Security Risks and Mitigations 2026 — which enumerates 21 specific data security risks ([DSGAI01](dsgai/dsgai01.md "Sensitive Data Leakage")–[DSGAI21](dsgai/dsgai21.md "Disinformation & Integrity Attacks via Data Poisoning")) with tiered mitigations.
    - This document — Best Practices v2 — which provides the implementation playbook that translates those risks into actionable architectural patterns, operational controls, and governance programs.
    - Provide implementation-first guidance — not just control lists — with concrete architectural patterns, tooling references, and tiered approaches that serve organizations at different stages of security maturity.
    - Extend v1's foundations into the realities of agentic AI, RAG-dominant architectures, tool ecosystems, multimodal data flows, and the AI-DSPM discipline that did not exist in v1.
    - Map directly to the 21 risks enumerated in the GenAI Data Security Risks and Mitigations 2026 companion document, providing the "how to fix it" to that document's "what can go wrong."
    - Serve three distinct audiences — technical cybersecurity leaders who need architectural controls; developers and ML engineers who need secure-by-default patterns; and CISOs who need governance frameworks and compliance readiness.
    - Remain aligned with the OWASP Top 10 for LLM Applications, the Agentic AI Top 10, NIST AI RMF,
    - **MITRE ATLAS, and relevant regulations including GDPR, HIPAA, CCPA, and the EU AI Act7.** — 7Standards and regulations cited throughout. EU AI Act (Regulation (EU) 2024/1689) Arts. 9, 10, 11, 12, 13, 14, 15, 50, 73 — high-risk obligations from 2 Dec 2026; GPAI obligations from 2 Aug 2025 (legacy models by 2 Aug 2027). GDPR (Regulation (EU) 2016/679) Arts. 17, What Has Changed Since v1
    - **Agentic AI and Multi-Agent Systems** — Version 1 addressed LLM agents in a single section. Version 2 treats agentic architecture as a primary lens across all chapters — NHI credential governance, per-agent least privilege, cross-agent data isolation, tool sandboxing, and human-in-the-loop checkpoints for irreversible actions are threaded throughout.
    - **The AI Data Surface Has Expanded** — Prompts, context windows, vector stores, embedding pipelines, telemetry streams, browser assistants, multimodal inputs, agent skills and MCP tool payloads are all first-class data assets requiring explicit security controls. Version 2 provides dedicated best practices for each.
    - **AI-DSPM as an Operational Discipline** — AI Data Security Posture Management — continuous discovery, classification, access governance, DLP, and integrity monitoring across GenAI pipelines — has matured from a concept to a deployed capability. Version 2 dedicates a full chapter to building and operating an AI-DSPM program.
    - **New Risk Coverage** — Version 2 adds dedicated treatment for risks that v1 did not address or only touched on briefly: natural-language data gateways (LLM-to-SQL/Graph injection), human-in-the-loop and labeler data overexposure, endpoint and browser assistant overreach, cross-context conversation bleed, and disinformation attacks via data poisoning.

??? note "Chapter Format"
    Each chapter follows a consistent structure to maximize usability across roles and maturity levels from chapter 4 onwards: Architectural Patterns Secure-by-default design patterns, reference architectures, and data flow diagrams specific to this chapter's domain

    - **Section Purpose** — DSGAI Risk Reference Pointer to the relevant DSGAIxx entries in the companion document (GenAI Data Security Risks and Mitigations 2026) for threat context, attack scenarios, and tiered mitigations

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 10)](https://genai.owasp.org/download/58280/#page=10)</small>

### Chapter 1 — Introduction & Scope

??? note "1.1 Purpose of This Chapter"
    This chapter orients readers to the structure, scope, and intended use of GenAI Data Security Best Practices v2. It establishes how the guide relates to its companion document, who it is written for, which authoritative frameworks and regulations it aligns with, and what falls outside its boundaries. Subsequent chapters assume familiarity with the conventions defined here.


??? note "1.2 Relationship to the Companion Document"
    This guide is the implementation companion to OWASP GenAI Data Security Risks and Mitigations 2026 v1.0. The two documents are designed to be read together: Best Practices V2 Provides architectural patterns, operational controls, tooling references, and (this document) governance procedures to remediate those risks at organizational scale. Answers "what to do about it".

    - **Document Function** — Risk and Mitigations Enumerates 21 GenAI-specific data security risks ([DSGAI01](dsgai/dsgai01.md "Sensitive Data Leakage")-[DSGAI21](dsgai/dsgai21.md "Disinformation & Integrity Attacks via Data Poisoning")), each with 2026 attack mechanics, capability assumptions, tiered mitigations, and known incidents. Answers "what can go wrong".
    - **ID DSGAI Risk Title Primary Chapter(s)** — [DSGAI01](dsgai/dsgai01.md "Sensitive Data Leakage") Sensitive Data Leakage 6, 10, 11

??? note "1.3 How to Use This Guide"
    The document is organized into 24 thematic chapters plus reference appendices. It is not intended to be read linearly. Three recommended entry points: Where a chapter introduces architectural patterns, those patterns follow a uniform structure (Intent → Problem → Forces → Tiered Implementation → Tradeoffs) adapted from established software architecture pattern conventions.

    - Implementation-driven entry. Identify the architectural component being built or hardened (RAG pipeline, agent system, vector store, MCP integration, observability stack) and read the corresponding chapter directly. Each chapter is self-contained for that domain.
    - Risk-driven entry. Start from a specific DSGAI risk in the companion document, then follow its DSGAI Risk Reference into the relevant chapter(s) here. The DSGAI Risk Coverage Matrix provides the inverse mapping.
    - Maturity-driven entry. Within each chapter, controls are organized into Tier 1 (Foundational), Tier 2 (Hardening), and Tier 3 (Advanced). Organizations new to GenAI security should establish Tier 1 baselines across all relevant chapters before progressing. The tiering convention is consistent with the companion document.

??? note "1.4 Intended Audience"
    This guide addresses three practitioner roles whose responsibilities intersect across the GenAI data lifecycle: Technical Cybersecurity Leaders — security architects, security engineers, AppSec teams, and SOC analysts. Primary use: selecting and deploying architectural controls (governed ingress, retrieval-time ACLs, NHI lifecycle management, observability redaction), integrating GenAI telemetry into SIEM/XDR pipelines, and aligning controls to NIST AI RMF, MITRE ATLAS, and ISO/IEC 42001.


??? note "1.5 Framework and Regulatory Alignment"
    Controls in this guide are designed to map cleanly onto the following authoritative references. Per-chapter compliance mappings appear in each chapter's Compliance Mappings section. U.S. Government Standards NIST AI Risk Management Framework (AI 100-1) and Generative AI Profile (NIST AI 600-1), NIST SP 800-53 Rev. 5, NIST SP 800-218A (SSDF for AI), NIST FIPS 2038/204/205 (post-quantum cryptography)

    - **Category Reference** — OWASP OWASP Top 10 for LLM Applications (2026), OWASP Top 10 for Agentic Applications, OWASP AI Exchange, OWASP Top 10 Web Application Security Risks

??? note "1.6 Scope"
    In scope. Data security across the full GenAI data lifecycle: source corpora, derived artifacts (embeddings, indices, fine-tuning datasets), model artifacts (weights, adapters, registries), runtime data (prompts, context windows, KV caches, tool payloads, agent memory), operational exhaust (logs, traces, debug captures), and human-in-the-loop labeling pipelines.


??? note "1.7 Conventions and Versioning"
    Quantitative targets and KPIs in this document (coverage percentages, time-to-X, ratios) are illustrative planning benchmarks drawn from practitioner experience and expert consensus, not measured population statistics — calibrate them to your environment. Named vendors and tools are cited as representative examples of a capability category, not endorsements. External factual claims — incidents, CVEs, regulatory dates, and acquisitions — are collected with primary sources in the References & Sources section.


<small>:material-file-document-outline: [Read this chapter in the PDF (p. 14)](https://genai.owasp.org/download/58280/#page=14)</small>

### Chapter 2 — GenAI Data Security Fundamentals

??? note "2.1 Why GenAI Data Security Is a Distinct Discipline"
    Traditional data security operates on three implicit assumptions that hold reliably in conventional application architectures: data has a schema, access is bound to identity, and operations are bound to queries. A row in a database is either readable by a principal or it is not; an audit log entry records a specific subject-object-action triple; perimeter controls enforce a clean boundary between trusted and untrusted zones. GenAI systems violate all three assumptions simultaneously.


??? note "2.2 The GenAI Data Surface: A Working Inventory"
    Effective controls require an explicit mental model of what data exists across a GenAI pipeline. Six categories cover the operational surface in production systems and align with the taxonomy used in Risks and Mitigations 2026: Derived Data Embeddings, vector indices, retrieved passages, [DSGAI10](dsgai/dsgai10.md "Synthetic Data, Anonymization & Transformation Pitfalls"), [DSGAI13](dsgai/dsgai13.md "Vector Store Platform Data Security"), [DSGAI18](dsgai/dsgai18.md "Inference & Data Reconstruction") summaries, synthetic datasets, feature stores, KV caches

    - **Category Examples Primary Risk Concentration** — Source Data Raw corpora (structured and unstructured), user [DSGAI04](dsgai/dsgai04.md "Data, Model & Artifact Poisoning"), [DSGAI07](dsgai/dsgai07.md "Data Governance, Lifecycle & Classification for AI Systems"), [DSGAI21](dsgai/dsgai21.md "Disinformation & Integrity Attacks via Data Poisoning") uploads, ticket histories, knowledge bases, analytics exports, document repositories

??? note "2.3 The Context Window as a Trust-Domain Fusion Problem"
    A single architectural property distinguishes GenAI data security from every prior computing model: The context window aggregates data from multiple trust domains — system prompt, user input, retrieved passages, tool outputs, conversation history — into a single flat namespace with no internal access control.


??? note "2.4 Core Principles"
    The remainder of this guide elaborates six principles that reappear, in domain-specific form, across every subsequent chapter. They are not novel in isolation; their application to GenAI surfaces is.

    - Data Minimization and Controlled Context. Send only the data required for the immediate task as allowed by access permissions. Constrain context window composition through retrieval limits, payload schemas, and per-call scoping.
    - Isolation and Least Privilege. Enforce per-tenant, per-user, per-session, and per-agent boundaries at every layer where data is stored or processed: vector indices, conversation memory, tool credentials, and agent identities. Apply Saltzer and Schroeder's least-privilege principle to non-human identities (agents, tools, MCP servers) with the same rigor applied to human accounts.
    - Lifecycle Rigor. Treat retention, archival, and erasure as obligations that follow data into every derivative form. A Data Subject Rights deletion request that removes a record from a source database but leaves embeddings in a vector index, traces in an observability platform, and weights in a fine-tuned adapter is a non-compliant deletion. Lifecycle controls must propagate to all derived assets ([DSGAI07](dsgai/dsgai07.md "Data Governance, Lifecycle & Classification for AI Systems"), [DSGAI08](dsgai/dsgai08.md "Non-Compliance & Regulatory Violations")).
    - Integrity and Provenance. Detect and reject tampering at every stage where data is ingested or transformed: training corpora, RAG sources, retrieved chunks, tool outputs, and model artifacts. Maintain cryptographically verifiable provenance through artifact signing (Sigstore, Cosign), supply-chain attestations (SLSA), and dataset bills of materials (CycloneDX AI/ML extensions).
    - Continuous Monitoring and Posture Management. Static controls degrade as systems evolve. Continuous discovery, classification, access governance, and DLP across the GenAI surface — operationalized as AI Data Security Posture Management (AI-DSPM) — is required to maintain a defensible posture as agents, tools, and integrations are added at production speed.
    - Zero Trust in the Model. Assume the model is fallible, manipulable, and partially compromised at all times. It can leak through memorization, regurgitate from retrieved context, hallucinate citations, follow injected instructions, and be coerced into revealing reasoning traces.

??? note "2.5 Traditional vs. GenAI-Specific Controls"
    The discipline is additive, not replacement. The table below — extending the Traditional vs. LLM-Specific Data Security treatment from v1 — illustrates how each conventional control extends into GenAI surfaces. Identity and Access Extend to non-human identities (agents, MCP servers, tools) with JIT credential Management minting and zero-standing-privilege. Per-document ACLs enforced at retrieval time, not only at storage.

    - **Conventional Control GenAI Extension** — Encryption at rest and Add encryption for embeddings, KV caches, agent memory, and tool-call in transit payloads. Extend key rotation to vector stores and model registries.

??? note "2.6 How These Fundamentals Map to the Rest of the Guide"
    Every subsequent chapter operationalizes one or more of the six principles against a specific GenAI surface. The mapping below provides a quick orientation: Isolation and Least Privilege Ch 6, Ch 7, Ch 8, Ch 12

    - **Principle Primary Chapters** — Data Minimization and Controlled Context Ch 4, Ch 9, Ch 10, Ch 11

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 20)](https://genai.owasp.org/download/58280/#page=20)</small>

### Chapter 3 — AI Data Security Posture Management (AI-DSPM)

??? note "3.1 Purpose and Boundary"
    The companion Risks and Mitigations 2026 document defines AI-DSPM and enumerates its 13 capability categories. This chapter does not redefine those capabilities or restate their per-capability practices. It addresses a different question: how does an organization actually build, run, and measure an AI-DSPM program — and how does the program connect to the security operating system the organization already has? Specifically, this chapter provides:

    - The integration model that turns 13 parallel capabilities into a coherent control plane
    - An operating model — ownership, governance, and decision rights across security, ML platform, data governance, privacy, and AI governance functions
    - A build-versus-buy decision framework, with representative vendor examples per category
    - A rollout sequence (90 / 180 / 365 days) for organizations starting from different baselines
    - Operational KPIs that demonstrate the program is working
    - Integration patterns with SIEM/XDR, incident response, and GRC
    - Common anti-patterns observed across enterprise AI-DSPM deployments

??? note "3.1.1 Static Posture vs Runtime Behavior"
    AI-DSPM combines two operationally distinct disciplines that should be reasoned about separately, with different ownership, tooling, and response playbooks. Treating them as one capability is one of the most common ways enterprise AI-DSPM programs fail. Static posture / configuration risk asks: what is this agent or AI system configured to do?


??? note "3.2 AI-DSPM as an Integrated Control Plane"
    AI-DSPM fails most often not because individual capabilities are absent, but because they are deployed as parallel silos that do not share state. Asset inventory tools that don't emit into the lineage graph; classification engines whose labels never reach the DLP enforcement layer; poisoning detection signals that don't trigger incident response. The 13 capabilities are dependent, not independent — and the dependencies determine the rollout sequence. The following dependency structure should anchor program design.

    - **Foundation Layer Detection & Enforcement Layer Governance & Lifecycle Layer** — (1) Asset inventory (5) Prompt/RAG/output DLP (10) Lifecycle and erasure
    - Inventory → Classification → DLP. DLP cannot enforce on assets it has no labels for, and labels cannot exist on assets the inventory has not discovered. Classification coverage is the rate-limiter for DLP effectiveness.
    - Lineage → Erasure → Compliance. Data Subject Rights compliance under GDPR and CCPA requires erasure to propagate to derived artifacts (embeddings, fine-tuning checkpoints, cached retrievals). Without lineage, propagation is manual and incomplete. See [DSGAI07](dsgai/dsgai07.md "Data Governance, Lifecycle & Classification for AI Systems") and [DSGAI08](dsgai/dsgai08.md "Non-Compliance & Regulatory Violations").
    - Integrity detection → Incident response. Poisoning detection signals that do not activate an Incident Response playbook leave critical alerts effectively acknowledged but untriaged.. See Ch. 21.
    - Observability posture → All detection. Every other detection capability emits telemetry that must itself be governed against leakage. Excessive logging increases the risk of sensitive data exposure by aggregating sensitive information across logs.. See [DSGAI14](dsgai/dsgai14.md "Excessive Telemetry & Monitoring Leakage").
    - Connector governance → Shadow AI controls. Shadow AI is the inverse of connector governance: assets that should be in the connector inventory but are not. The same discovery infrastructure supports both. See [DSGAI03](dsgai/dsgai03.md "Shadow AI & Unsanctioned Data Flows") and [DSGAI06](dsgai/dsgai06.md "Tool, Plugin & Agent Data Exchange Risks").

??? note "3.3 Operating Model"
    Most AI-DSPM programs fail at the seam between security and ML platform teams, not within either. The operating model below assigns clear ownership and avoids the two most common dysfunctions: security teams that lack ML context, and ML platform teams that lack security mandate. Recommended functional ownership (Responsible / Accountable / Consulted / Informed (RACI) summary):

    - **Capability Area Accountable Responsible Consulted Informed** — Asset inventory, CISO Data Governance + Privacy, Legal AI Gov classification, lineage ML Platform Committee

??? note "3.4 Build, Buy, or Compose: A Decision Framework"
    The AI-DSPM market consolidated rapidly through 2025–2026, with major platform vendors absorbing AI-specific startups. Palo Alto Networks completed its acquisition of Protect AI in July 20259, integrating model scanning, posture management, AI red teaming, and runtime protection into Prisma AIRS. Veeam announced a strategic combination with Securiti in late 2025, integrating DSPM with AI-runtime controls (product branding still evolving as of this revision). Cisco acquired Robust Intelligence.

    - What is the regulatory floor? EU AI Act high-risk obligations (applicable from 2 December 2027), HIPAA, PCI DSS, and sectoral regulations dictate non-negotiable controls. Tooling that cannot evidence them is disqualified regardless of feature parity.
    - What is the deployment topology? Air-gapped or sovereign-cloud requirements, on-premises foundation models, and multi-cloud federation each constrain the candidate set significantly.
    - What is the existing security stack? An organization with a mature CNAPP, SIEM, and DSPM gets more leverage from extension than from greenfield AI-specific platforms. An organization without these gets less.
    - What is the operational capacity? Build options require engineering, maintenance, and security operations capacity, whereas Buy options require budget, integration support, and vendor-management capacity.
    - What is coverage for AI Identity & NHI? Can it discover identities that are connected to AI agents, MCP Server, Vector Database etc.
    - What are Identity & Access Integration capabilities? Does it integrate with IAM tools like Microsoft Entra ID, Okta, WAS IAM, GCP IAM etc.
    - Does it have AI native Security Capability? Does it detect prompt injection, data poisoning, data leakage, RAG data leakage etc.
    - Capabilities around scalability & Performance? What is capabilities are millions of embeddings, agents count landscape, multi-region deployments
    - Capabilities around extensibility/exposure for APIs? Can it expose API for home grown AI tools or third party tools
    - **Capability Build Buy Compose (Open Decision Heuristic Source)** — AI asset Custom Extend existing DSPM (e.g., OpenMetadata, If DSPM exists and inventory & scanner over Cyera, Sentra, BigID, DataHub covers structured classification cloud APIs and Securiti, Varonis, Symmetry, stores well: extend. ML platform Microsoft Purview, IBM If greenfield and metadata Guardium, Forcepoint, AI-heavy: AI-SPM. Cyberhaven); or AI-specific posture (Wiz AI-SPM, Prisma
    - **Capability Build Buy Compose (Open Decision Heuristic Source)** — Integrity & Custom drift AI-SPM platforms NVIDIA Model Compose for poisoning and outlier (HiddenLayer, Prisma AIRS); Validation, foundation; buy for detection monitoring model registry scanning Hugging Face production-grade safety scanners, anomaly detection. Adversarial
    - Does it integrate with our existing SIEM/XDR via standard formats (Common Event Format (CEF), Open Cybersecurity Schema Framework (OCSF))?
    - Does it expose APIs sufficient to extract findings into our GRC platform?
    - What is the sub-processor chain for the vendor's own infrastructure?

??? note "3.5 Maturity Model and Rollout Sequencing"
    Organizations should not attempt to deploy 13 capabilities in parallel. The sequence below is anchored to the dependency structure in §3.2 and assumes a typical enterprise starting state — existing DSPM and IAM, cloud-resident ML workloads, and active GenAI projects in production. Days 0–90 — Foundation. Goal: Establish ground truth.

    - Stand up AI Governance Committee with charter and decision rights.
    - Deploy AI asset discovery and inventory across cloud accounts, model registries, vector stores, and observability platforms.
    - Issue and operationalize Shadow AI policy ([DSGAI03](dsgai/dsgai03.md "Shadow AI & Unsanctioned Data Flows") Tier 1 controls).
    - Deploy egress DLP and Cloud Access Security Broker (CASB) for unsanctioned AI domains.
    - Centralize prompt/output DLP at the foundation-model gateway layer ([DSGAI01](dsgai/dsgai01.md "Sensitive Data Leakage") Tier 1).
    - Inventory and tag all NHIs (agents, MCP servers, tools) and rotate any standing credentials ([DSGAI02](dsgai/dsgai02.md "Agent Identity & Credential Exposure") Tier 1).
    - Deploy classification with label propagation to derived artifacts ([DSGAI07](dsgai/dsgai07.md "Data Governance, Lifecycle & Classification for AI Systems") Tier 1–2).
    - Stand up lineage and ML-BOM emission across training and indexing pipelines.
    - Implement per-document ACLs at retrieval time for RAG ([DSGAI13](dsgai/dsgai13.md "Vector Store Platform Data Security"), see Ch. 6).
    - **Deploy observability posture** — tokenization in traces, short TTLs for debug captures ([DSGAI14](dsgai/dsgai14.md "Excessive Telemetry & Monitoring Leakage"), see Ch. 14).
    - Onboard connector inventory and risk-rate every MCP and tool integration ([DSGAI06](dsgai/dsgai06.md "Tool, Plugin & Agent Data Exchange Risks"), see Ch. 9).
    - Operationalize Data Subject Rights workflows including derived-artifact propagation ([DSGAI07](dsgai/dsgai07.md "Data Governance, Lifecycle & Classification for AI Systems")–08, see Ch. 22).
    - Implement integrity and poisoning detection with IR integration ([DSGAI04](dsgai/dsgai04.md "Data, Model & Artifact Poisoning"), [DSGAI21](dsgai/dsgai21.md "Disinformation & Integrity Attacks via Data Poisoning"), see Ch. 21).
    - Add training privacy controls (DP-SGD, membership inference auditing) to fine-tuning pipelines ([DSGAI10](dsgai/dsgai10.md "Synthetic Data, Anonymization & Transformation Pitfalls"), [DSGAI18](dsgai/dsgai18.md "Inference & Data Reconstruction"), see Ch. 5 and Ch. 19).

??? note "3.6 Operational KPIs"
    What gets measured determines whether the program survives the first budget cycle. The metrics below are observed across mature AI-DSPM programs and align with the capability dependencies in §3.2. Classification % of GenAI assets with sensitivity labels &gt;95% within 12 months propagated to derivatives

    - **Capability area Indicative KPI Target trajectory** — Asset inventory % of known AI assets discovered &gt;90% automated within 12 months automatically vs. manually registered
    - **Capability area Indicative KPI Target trajectory** — Connector % of connectors with current risk rating and 100% within 12 months governance contractual data-handling terms

??? note "3.7 Integration with Existing Security Operations"
    AI-DSPM is most defensible when it does not run as a parallel security operation. Five integration patterns are essential: SIEM/XDR integration. AI-DSPM telemetry — DLP findings, NHI credential anomalies, integrity-check failures, vector store query anomalies — must reach the SIEM in a normalized format (CEF, OCSF, or vendor-native ECS-equivalent).


??? note "3.8 Common Anti-Patterns"
    Five failure modes recur across enterprise AI-DSPM deployments. Recognizing them early prevents predictable rework:

    - Tool-first programs without governance. Procuring an AI-SPM platform before establishing the AI Governance Committee and ownership model. The platform produces findings nobody owns; alert fatigue follows; the program quietly disengages within nine months. Sequence: governance → operating model → tooling. Not the reverse.
    - Governance-only programs without telemetry. Standing up policy and committee structure with no data feed. Decisions are made on anecdote rather than posture data. Effective AI-DSPM requires both — neither in isolation produces durable risk reduction.
    - Capability sprawl. Deploying all 13 capabilities in parallel. Resourcing thins, dependencies are violated (DLP without classification, erasure without lineage), and no capability reaches operational maturity. The dependency structure of §3.2 is not optional.
    - Ownership ambiguity between security and ML platform. Each team assumes the other owns AI-DSPM. The result is observable in audit findings: classification labels exist but don't reach DLP; vector stores have encryption but no posture monitoring; integrity scanning produces alerts that have no IR runbook. The RACI in §3.3 is the minimum scaffolding to prevent this; assignments must be explicit and reviewed quarterly.
    - Static program design. Standing up AI-DSPM as a project with a defined end date. The AI surface evolves continuously — new model providers, new MCP servers, new agentic frameworks, new regulatory deadlines. Programs that lack a continuous capability-evolution cadence are obsolete within 18 months of go-live.

??? note "3.9 Capability-to-Chapter Map"
    For implementation depth on each capability, refer to the chapters listed below. This chapter has covered the program layer; the chapters below cover the control layer. (2) Classification & policy binding Ch. 4

    - **AI-DSPM capability (companion §) Primary chapter(s) in this guide** — (1) Asset discovery & inventory Ch. 4, Ch. 13

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 26)](https://genai.owasp.org/download/58280/#page=26)</small>

!!! quote "Source"
    Extracted from **[GenAI Data Security Best Practices v2 - Part 1](https://genai.owasp.org/resource/genai-data-security-best-practices-v2-part1/)** ([PDF](https://genai.owasp.org/download/58280/)) — OWASP GenAI Security Project, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Text was extracted automatically; consult the original for figures and tables.
