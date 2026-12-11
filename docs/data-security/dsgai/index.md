---
title: OWASP GenAI Data Security Risks & Mitigations 2026
description: Data-centric risks across training, RAG, memory, telemetry and agent pipelines - and how to control them.
---

# OWASP GenAI Data Security Risks & Mitigations 2026

<div class="meta-row" style="--accent:#1c7ed6"><span class="pill">AI Data Security</span><span class="pill pill--ghost">v1.0</span><span class="pill pill--ghost">Published 2026-03-17</span><span class="pill pill--ghost">103 pages</span><span class="pill pill--ghost">29,838 words</span></div>

[:material-file-pdf-box: Download PDF](https://genai.owasp.org/download/53429/){ .md-button .md-button--primary } [:material-open-in-new: Report page](https://genai.owasp.org/resource/owasp-genai-data-security-risks-mitigations-2026/){ .md-button }

??? info "Document Scope and Objectives"
    The objective and scope of this document is to provide a focused lens on the data security risks and mitigations specific to LLMs, GenAI and Agentic AI Applications. This document is not intended to serve as an OWASP Top 10 guide, nor is it designed to replace the OWASP Data Security Top 10. This is an evolution and update of the LLM and Gen AI Data Security Best Practices Guide published in February of 2025. It is designed to be aligned with and support the OWASP Top 10 for LLMs and Agentic AI Top 10 with cross-references to related risks and resources.

??? info "What is Data Security in the GenAI Context?"
    In GenAI, data security is the set of safeguards that protects confidentiality, integrityavailability and authenticity of data as it is stored, moves through and is transformed by LLM/GenAI/agentic systems— across training/fine-tuning, retrieval (RAG), tool use, agent memory, telemetry/observability, inference-time processing, and downstream outputs. This matters because GenAI introduces new data surfaces (prompts, context windows, embeddings/vector stores, agent traces, tool payloads) and new failure modes (prompt-driven extraction, cross-session bleed, inference attacks, plugin/tool drains). This document's intent is to provide a focused lens on data security risks and mitigations specific to LLMs, GenAI, and Agentic AI (not a "Top 10" replacement), aligned to OWASP's broader work, and paired with a companion implementation guide.

??? info "DSPM for Gen AI (AI-DSPM)"
    AI-DSPM (Data Security Posture Management) for GenAI is the continuous practice of discovering, classifying, governing, and monitoring data across GenAI pipelines and runtimes—so you can see where sensitive data exists, understand how it flows/derives (e.g., into embeddings or logs), and enforce controls that prevent exposure, tampering, and non-compliance. Below are practical DSPM capability categories tailored to GenAI/agentic systems (and how they map to the document's risk themes). EXTENDING TRADITIONAL DSPM (Extend your existing DSPM to cover GenAI data store).

??? info "1) GenAI data asset discovery & inventory"
    Goal: eliminate unknown data stores and "hidden" AI data paths (a major driver of shadow AI and leakage). Key requirement: labels must propagate to derivatives (embeddings, caches, backups), not just raw files.

??? info "GenAI specific DSPM — 5) Prompt, RAG, and output-layer DLP controls"
    DSPM for GenAI must include in-line controls such as: This directly addresses the "model or RAG returns sensitive strings" failure mode described in [DSGAI01](dsgai01.md "Sensitive Data Leakage").

??? info "GenAI Data Risks"
    Generative AI systems introduce a data security threat landscape that existing frameworks were not designed to address. When data is encoded into model weights, derived into embeddings, retrieved dynamically at inference, and acted upon by autonomous agents operating across trust boundaries, the traditional data security perimeter no longer cleanly maps to what needs protection. This document identifies and structures the data security risks specific to GenAI systems — not AI behaving unexpectedly, but the concrete ways AI pipelines create new exposure across the full data lifecycle. The twenty-one entries are organized to follow data as it moves through a GenAI system.

## :material-view-grid-outline: The list at a glance

<div class="grid cards risk-grid" markdown>

-   <span class="rank" style="--accent:#1c7ed6">01</span> __[Sensitive Data Leakage](dsgai01.md)__

    <small class="risk-id">DSGAI01</small>

    ---

    An attacker (or a curious user) interacts with the model or a RAG system that was trained on to retrieve sensitive corporate data. Through carefully crafted instructions, enumeration, or high-recall prompts, the system returns verbatim or near-verbatim sensitive strings (PII/PHI/secrets/IP).

-   <span class="rank" style="--accent:#1c7ed6">02</span> __[Agent Identity & Credential Exposure](dsgai02.md)__

    <small class="risk-id">DSGAI02</small>

    ---

    AI agent pipelines generate a rapidly expanding surface of Non-Human Identities (NHIs) — service accounts, API keys, OAuth tokens, and tool credentials — that accumulate across orchestration layers with little lifecycle governance.

-   <span class="rank" style="--accent:#1c7ed6">03</span> __[Shadow AI & Unsanctioned Data Flows](dsgai03.md)__

    <small class="risk-id">DSGAI03</small>

    ---

    This captures the rise of "Shadow AI", where employees use unapproved GenAI SaaS (ChatGPT, Copilot, browser agents, etc.) and paste sensitive prompts, documents, and code into external models outside any formal governance.

-   <span class="rank" style="--accent:#1c7ed6">04</span> __[Data, Model & Artifact Poisoning](dsgai04.md)__

    <small class="risk-id">DSGAI04</small>

    ---

    The full attack lifecycle moves through three stages that are operationally distinct but technically continuous. Understanding them separately is useful for detection; treating them as separate risks is not.

-   <span class="rank" style="--accent:#1c7ed6">05</span> __[Data Integrity & Validation Failures](dsgai05.md)__

    <small class="risk-id">DSGAI05</small>

    ---

    AI pipelines ingest data from a wide range of sources — uploaded files, API feeds, snapshot imports, labeling queues, and third-party data connectors — and the validation applied at each ingestion boundary is frequently insufficient to catch payloads that are structurally valid but semantically malicious or…

-   <span class="rank" style="--accent:#1c7ed6">06</span> __[Tool, Plugin & Agent Data Exchange Risks](dsgai06.md)__

    <small class="risk-id">DSGAI06</small>

    ---

    Every tool invocation, plugin call, or agent handoff is a potential exfiltration boundary.

-   <span class="rank" style="--accent:#1c7ed6">07</span> __[Data Governance, Lifecycle & Classification for AI Systems](dsgai07.md)__

    <small class="risk-id">DSGAI07</small>

    ---

    In conventional data systems, a governance failure — missing classification label, expired retention policy, absent lineage record — is contained to the layer where it occurs.

-   <span class="rank" style="--accent:#1c7ed6">08</span> __[Non-Compliance & Regulatory Violations](dsgai08.md)__

    <small class="risk-id">DSGAI08</small>

    ---

    Regulatory exposure in AI systems rarely originates as a discrete event — it surfaces when technical risks documented elsewhere in this framework go unmitigated and intersect with enforceable legal obligations. Three failure patterns are worth distinguishing, as each triggers different regulatory mechanisms.

-   <span class="rank" style="--accent:#1c7ed6">09</span> __[Multimodal Capture & Cross-Channel Data Leakage](dsgai09.md)__

    <small class="risk-id">DSGAI09</small>

    ---

    This generalizes data leakage to multimodal GenAI—text + images + audio + video—where screenshots, documents, IDs, and voice calls are ingested, stored, and sometimes used for training or analytics.

-   <span class="rank" style="--accent:#1c7ed6">10</span> __[Synthetic Data, Anonymization & Transformation Pitfalls](dsgai10.md)__

    <small class="risk-id">DSGAI10</small>

    ---

    The core failure is an assumption that data transformation — de-identification, tokenization, normalization, or synthetic generation — produces a privacy guarantee it does not actually provide. This manifests across the data pipeline in three related ways.

-   <span class="rank" style="--accent:#1c7ed6">11</span> __[Cross-Context & Multi-User Conversation Bleed](dsgai11.md)__

    <small class="risk-id">DSGAI11</small>

    ---

    This addresses multi-user and multi-tenant GenAI systems where session state, KV caches, or shared vector indexes allow prompts and context from one user/tenant to leak into another user's conversation.

-   <span class="rank" style="--accent:#1c7ed6">12</span> __[Unsafe Natural-Language Data Gateways (LLM-to-SQL/Graph)](dsgai12.md)__

    <small class="risk-id">DSGAI12</small>

    ---

    This captures LLM-powered text-to-SQL and data-copilot patterns, where natural-language queries are translated into powerful data-store calls that can bypass traditional access boundaries or leak high-value records.

-   <span class="rank" style="--accent:#1c7ed6">13</span> __[Vector Store Platform Data Security](dsgai13.md)__

    <small class="risk-id">DSGAI13</small>

    ---

    Unencrypted embeddings and permissive vector APIs allow similarity queries to surface sensitive content. Misconfigured and permissive vector APIs, unencrypted data at rest, or long-lived credentials allow unauthorized users to access and exfiltrate the raw embeddings and related metadata.

-   <span class="rank" style="--accent:#1c7ed6">14</span> __[Excessive Telemetry & Monitoring Leakage](dsgai14.md)__

    <small class="risk-id">DSGAI14</small>

    ---

    This extends classic logging/monitoring risks to LLM observability and agent tracing, where full prompts, responses, tool calls, and vector results are captured to debug GenAI workflows.

-   <span class="rank" style="--accent:#1c7ed6">15</span> __[Over-Broad Context Windows & Prompt Over-Sharing](dsgai15.md)__

    <small class="risk-id">DSGAI15</small>

    ---

    This extends classic "least data necessary" failures to LLM and agent prompts, where entire records, documents, or screens are stuffed into context windows and sent to external models and observability stacks.

-   <span class="rank" style="--accent:#1c7ed6">16</span> __[Endpoint & Browser Assistant Overreach](dsgai16.md)__

    <small class="risk-id">DSGAI16</small>

    ---

    This focuses on AI-native browsers, local copilots, and AI extensions that can read tabs, DOM, clipboard, IDE buffers, and system files—creating powerful but leaky client-side data collectors and memory poisoning.

-   <span class="rank" style="--accent:#1c7ed6">17</span> __[Data Availability & Resilience Failures in AI Pipelines](dsgai17.md)__

    <small class="risk-id">DSGAI17</small>

    ---

    RAG-dependent applications have a data integrity dependency that does not exist in traditional software: the correctness of every response is contingent on the freshness, consistency, and availability of the underlying vector store and retrieval index at query time.

-   <span class="rank" style="--accent:#1c7ed6">18</span> __[Inference & Data Reconstruction](dsgai18.md)__

    <small class="risk-id">DSGAI18</small>

    ---

    Attackers iterate queries to infer membership (was X in training?) or reconstruct attributes/samples (model inversion). Embedding Inversion is a related technique where adversaries approximate original text via nearest neighbors or exploit confidence differences in the vector store.

-   <span class="rank" style="--accent:#1c7ed6">19</span> __[Human-in-the-Loop & Labeler Overexposure](dsgai19.md)__

    <small class="risk-id">DSGAI19</small>

    ---

    This focuses on RLHF and data labeling pipelines for GenAI, where human annotators and feedback loops see raw prompts, completions, and internal documents at scale, creating a new data-exposure surface.

-   <span class="rank" style="--accent:#1c7ed6">20</span> __[Model Exfiltration & IP Replication](dsgai20.md)__

    <small class="risk-id">DSGAI20</small>

    ---

    Model Exfiltration Attacks (MEA), often referred to as distillation attacks, occur when an adversary uses legitimate API access to systematically and repeatedly probe a proprietary model (the "teacher" model) to extract its underlying logic, behavior, and capabilities.

-   <span class="rank" style="--accent:#1c7ed6">21</span> __[Disinformation & Integrity Attacks via Data Poisoning](dsgai21.md)__

    <small class="risk-id">DSGAI21</small>

    ---

    Disinformation becomes a data security attack when an adversary deliberately introduces false, misleading, or manipulated data into a source that an AI system trusts — a training corpus, a vector knowledge store, a retrieval index, a tool output, or a live data feed — with the intent of causing the system to encode…

</div>

## :material-chart-bar: Depth of guidance per risk

Number of items the report gives for each risk (bars are relative to the largest value in the column).

| # | Risk | Mitigations | Scenarios | CVEs |
|---|---|---|---|---|
| 1 | [DSGAI01 Sensitive Data Leakage](dsgai01.md) | <span class="bar-num">32</span><span class="bar"><span style="width:100%;background:#1c7ed6"></span></span> | <span class="bar-num">0</span><span class="bar"><span style="width:0%;background:#1c7ed6"></span></span> | <span class="bar-num">8</span><span class="bar"><span style="width:100%;background:#1c7ed6"></span></span> |
| 2 | [DSGAI02 Agent Identity & Credential Exposure](dsgai02.md) | <span class="bar-num">14</span><span class="bar"><span style="width:44%;background:#1c7ed6"></span></span> | <span class="bar-num">0</span><span class="bar"><span style="width:0%;background:#1c7ed6"></span></span> | <span class="bar-num">3</span><span class="bar"><span style="width:38%;background:#1c7ed6"></span></span> |
| 3 | [DSGAI03 Shadow AI & Unsanctioned Data Flows](dsgai03.md) | <span class="bar-num">19</span><span class="bar"><span style="width:59%;background:#1c7ed6"></span></span> | <span class="bar-num">0</span><span class="bar"><span style="width:0%;background:#1c7ed6"></span></span> | <span class="bar-num">2</span><span class="bar"><span style="width:25%;background:#1c7ed6"></span></span> |
| 4 | [DSGAI04 Data, Model & Artifact Poisoning](dsgai04.md) | <span class="bar-num">28</span><span class="bar"><span style="width:88%;background:#1c7ed6"></span></span> | <span class="bar-num">3</span><span class="bar"><span style="width:100%;background:#1c7ed6"></span></span> | <span class="bar-num">7</span><span class="bar"><span style="width:88%;background:#1c7ed6"></span></span> |
| 5 | [DSGAI05 Data Integrity & Validation Failures](dsgai05.md) | <span class="bar-num">14</span><span class="bar"><span style="width:44%;background:#1c7ed6"></span></span> | <span class="bar-num">0</span><span class="bar"><span style="width:0%;background:#1c7ed6"></span></span> | <span class="bar-num">2</span><span class="bar"><span style="width:25%;background:#1c7ed6"></span></span> |
| 6 | [DSGAI06 Tool, Plugin & Agent Data Exchange Risks](dsgai06.md) | <span class="bar-num">18</span><span class="bar"><span style="width:56%;background:#1c7ed6"></span></span> | <span class="bar-num">2</span><span class="bar"><span style="width:67%;background:#1c7ed6"></span></span> | <span class="bar-num">4</span><span class="bar"><span style="width:50%;background:#1c7ed6"></span></span> |
| 7 | [DSGAI07 Data Governance, Lifecycle & Classification for AI Systems](dsgai07.md) | <span class="bar-num">15</span><span class="bar"><span style="width:47%;background:#1c7ed6"></span></span> | <span class="bar-num">0</span><span class="bar"><span style="width:0%;background:#1c7ed6"></span></span> | <span class="bar-num">1</span><span class="bar"><span style="width:12%;background:#1c7ed6"></span></span> |
| 8 | [DSGAI08 Non-Compliance & Regulatory Violations](dsgai08.md) | <span class="bar-num">14</span><span class="bar"><span style="width:44%;background:#1c7ed6"></span></span> | <span class="bar-num">0</span><span class="bar"><span style="width:0%;background:#1c7ed6"></span></span> | <span class="bar-num">1</span><span class="bar"><span style="width:12%;background:#1c7ed6"></span></span> |
| 9 | [DSGAI09 Multimodal Capture & Cross-Channel Data Leakage](dsgai09.md) | <span class="bar-num">19</span><span class="bar"><span style="width:59%;background:#1c7ed6"></span></span> | <span class="bar-num">0</span><span class="bar"><span style="width:0%;background:#1c7ed6"></span></span> | <span class="bar-num">1</span><span class="bar"><span style="width:12%;background:#1c7ed6"></span></span> |
| 10 | [DSGAI10 Synthetic Data, Anonymization & Transformation Pitfalls](dsgai10.md) | <span class="bar-num">17</span><span class="bar"><span style="width:53%;background:#1c7ed6"></span></span> | <span class="bar-num">0</span><span class="bar"><span style="width:0%;background:#1c7ed6"></span></span> | <span class="bar-num">1</span><span class="bar"><span style="width:12%;background:#1c7ed6"></span></span> |
| 11 | [DSGAI11 Cross-Context & Multi-User Conversation Bleed](dsgai11.md) | <span class="bar-num">19</span><span class="bar"><span style="width:59%;background:#1c7ed6"></span></span> | <span class="bar-num">0</span><span class="bar"><span style="width:0%;background:#1c7ed6"></span></span> | <span class="bar-num">1</span><span class="bar"><span style="width:12%;background:#1c7ed6"></span></span> |
| 12 | [DSGAI12 Unsafe Natural-Language Data Gateways (LLM-to-SQL/Graph)](dsgai12.md) | <span class="bar-num">19</span><span class="bar"><span style="width:59%;background:#1c7ed6"></span></span> | <span class="bar-num">0</span><span class="bar"><span style="width:0%;background:#1c7ed6"></span></span> | <span class="bar-num">2</span><span class="bar"><span style="width:25%;background:#1c7ed6"></span></span> |
| 13 | [DSGAI13 Vector Store Platform Data Security](dsgai13.md) | <span class="bar-num">20</span><span class="bar"><span style="width:62%;background:#1c7ed6"></span></span> | <span class="bar-num">2</span><span class="bar"><span style="width:67%;background:#1c7ed6"></span></span> | <span class="bar-num">1</span><span class="bar"><span style="width:12%;background:#1c7ed6"></span></span> |
| 14 | [DSGAI14 Excessive Telemetry & Monitoring Leakage](dsgai14.md) | <span class="bar-num">14</span><span class="bar"><span style="width:44%;background:#1c7ed6"></span></span> | <span class="bar-num">0</span><span class="bar"><span style="width:0%;background:#1c7ed6"></span></span> | <span class="bar-num">1</span><span class="bar"><span style="width:12%;background:#1c7ed6"></span></span> |
| 15 | [DSGAI15 Over-Broad Context Windows & Prompt Over-Sharing](dsgai15.md) | <span class="bar-num">15</span><span class="bar"><span style="width:47%;background:#1c7ed6"></span></span> | <span class="bar-num">0</span><span class="bar"><span style="width:0%;background:#1c7ed6"></span></span> | <span class="bar-num">1</span><span class="bar"><span style="width:12%;background:#1c7ed6"></span></span> |
| 16 | [DSGAI16 Endpoint & Browser Assistant Overreach](dsgai16.md) | <span class="bar-num">17</span><span class="bar"><span style="width:53%;background:#1c7ed6"></span></span> | <span class="bar-num">0</span><span class="bar"><span style="width:0%;background:#1c7ed6"></span></span> | <span class="bar-num">1</span><span class="bar"><span style="width:12%;background:#1c7ed6"></span></span> |
| 17 | [DSGAI17 Data Availability & Resilience Failures in AI Pipelines](dsgai17.md) | <span class="bar-num">13</span><span class="bar"><span style="width:41%;background:#1c7ed6"></span></span> | <span class="bar-num">0</span><span class="bar"><span style="width:0%;background:#1c7ed6"></span></span> | <span class="bar-num">1</span><span class="bar"><span style="width:12%;background:#1c7ed6"></span></span> |
| 18 | [DSGAI18 Inference & Data Reconstruction](dsgai18.md) | <span class="bar-num">18</span><span class="bar"><span style="width:56%;background:#1c7ed6"></span></span> | <span class="bar-num">0</span><span class="bar"><span style="width:0%;background:#1c7ed6"></span></span> | <span class="bar-num">2</span><span class="bar"><span style="width:25%;background:#1c7ed6"></span></span> |
| 19 | [DSGAI19 Human-in-the-Loop & Labeler Overexposure](dsgai19.md) | <span class="bar-num">15</span><span class="bar"><span style="width:47%;background:#1c7ed6"></span></span> | <span class="bar-num">0</span><span class="bar"><span style="width:0%;background:#1c7ed6"></span></span> | <span class="bar-num">1</span><span class="bar"><span style="width:12%;background:#1c7ed6"></span></span> |
| 20 | [DSGAI20 Model Exfiltration & IP Replication](dsgai20.md) | <span class="bar-num">14</span><span class="bar"><span style="width:44%;background:#1c7ed6"></span></span> | <span class="bar-num">0</span><span class="bar"><span style="width:0%;background:#1c7ed6"></span></span> | <span class="bar-num">2</span><span class="bar"><span style="width:25%;background:#1c7ed6"></span></span> |
| 21 | [DSGAI21 Disinformation & Integrity Attacks via Data Poisoning](dsgai21.md) | <span class="bar-num">16</span><span class="bar"><span style="width:50%;background:#1c7ed6"></span></span> | <span class="bar-num">0</span><span class="bar"><span style="width:0%;background:#1c7ed6"></span></span> | <span class="bar-num">1</span><span class="bar"><span style="width:12%;background:#1c7ed6"></span></span> |

!!! quote "Source"
    Extracted from **[OWASP GenAI Data Security Risks & Mitigations 2026](https://genai.owasp.org/resource/owasp-genai-data-security-risks-mitigations-2026/)** ([PDF](https://genai.owasp.org/download/53429/)) — OWASP GenAI Security Project, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Text was extracted automatically; consult the original for figures and tables.
