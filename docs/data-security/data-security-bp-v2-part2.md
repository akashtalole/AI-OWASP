---
title: GenAI Data Security Best Practices v2 - Part 2
description: This chapter is repeated at the front of every part of the series. If you have already read it in another part, skip to the part's first chapter.
---

# GenAI Data Security Best Practices v2 - Part 2

<div class="meta-row" style="--accent:#1c7ed6"><span class="pill">AI Data Security</span><span class="pill pill--ghost">v2.0</span><span class="pill pill--ghost">Published 2026-11-16</span><span class="pill pill--ghost">54 pages</span><span class="pill pill--ghost">10,794 words</span></div>

[:material-file-pdf-box: Download PDF](https://genai.owasp.org/download/58899/){ .md-button .md-button--primary } [:material-open-in-new: Report page](https://genai.owasp.org/resource/genai-data-security-best-practices-v2-part2/){ .md-button }

!!! abstract "In one paragraph"
    This chapter is repeated at the front of every part of the series. If you have already read it in another part, skip to the part's first chapter.

## :material-map-outline: Chapter map

```mermaid
flowchart LR
  R(["Data Security BP v2 - Part 2"])
  R --> C0["About This Series — How the Parts Fit…"]
  R --> C1["Chapter 4 — Data Classification,…"]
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


??? note "Chapter Format"
    Each chapter follows a consistent structure to maximize usability across roles and maturity levels from chapter 4 onwards: Architectural Patterns Secure-by-default design patterns, reference architectures, and data flow diagrams specific to this chapter's domain

    - **Section Purpose** — DSGAI Risk Reference Pointer to the relevant DSGAIxx entries in the companion document (GenAI Data Security Risks and Mitigations 2026) for threat context, attack scenarios, and tiered mitigations

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 5)](https://genai.owasp.org/download/58899/#page=5)</small>

### Chapter 4 — Data Classification, Governance & Lifecycle Management

??? note "4.1 Chapter Scope"
    Data Classification, Governance & Lifecycle Management (DCGLM) extends conventional data classification schemes — PII, PHI, PCI, secrets, intellectual property — across the GenAI-specific data surface: prompts, system instructions, embeddings, retrieved passages, tool payloads, agent memory, agent harness and observability events. Its central premise is that sensitivity labels, retention obligations, and access policies must propagate to every artifact derived from a source record, not stop at the source layer.


??? note "4.2 DSGAI Risk Reference"
    DCGLM addresses risks defined under [DSGAI07](dsgai/dsgai07.md "Data Governance, Lifecycle & Classification for AI Systems") (Data Governance, Lifecycle & Classification), focusing on how data risks evolve in GenAI systems. Unlike traditional systems, GenAI introduces derivative risk amplification, where data does not remain confined to its source but propagates into embeddings, prompts, logs, and model artifacts. These derived forms are persistent, difficult to track, and often irreversible if not governed correctly.


??? note "4.3 Architectural Patterns"
    DCGLM is implemented through a set of 12 reusable architectural patterns that enforce governance across the full AI lifecycle. P1: Governed Ingress Gateway Enforce classification at entry Block unclassified data

    - **Pattern Overview** — Pattern Purpose Key Control

??? note "Intent"
    Prevent unclassified or restricted data from entering AI pipelines without policy binding.


??? note "Problem"
    Traditional ingestion patterns validate format and availability. GenAI requires ingestion to also validate classification, sensitivity, retention, and purpose before data can enter training, indexing, prompting, or logging. Classification that stops at the source collection layer provides no protection once pipeline processing begins. Pipelines that accept data from multiple upstream sources must re-classify at merge time rather than trusting inherited labels.


??? note "Base Pattern Adapted"
    This is a Layered Ingress / API Gateway pattern adapted into a policy enforcement gateway. In ordinary system design, gateways centralize auth, routing, and rate limits. Here, the gateway also performs data governance binding — \*classification, detection, and metadata attachment\* — before downstream acceptance. A governance layer is inserted at the front door rather than relying on downstream components to classify independently.


??? note "Forces"
    - Many ingestion paths, including direct vector store writes and agent tool calls
    - Low latency pressure at ingestion
    - Weak or inconsistent upstream labeling
    - Need for consistent enforcement without per-component reimplementation
    - Merge-point ambiguity when data from multiple sensitivity tiers is combined

??? note "Implementation — Tier 1 — Foundational"
    Centralize ingress for prompts, uploads, corpus sync, and agent tool outputs. Block any artifact that cannot be classified. Attach mandatory metadata envelope (classification, retention\_expiry, purpose, owner, lineage\_parent\_id). Quarantine rather than drop on failure to preserve auditability.

    - **Tier 2 — Hardening** — Add reclassification at merge points when sources with different sensitivity tiers are combined. Add approval workflow for restricted-class data (e.g., PHI, regulated data) before training or indexing is permitted. Add exception tracking and reporting. Integrate AUP check against permitted use cases (see P8).
    - **Tier 3 — Advanced** — Add adaptive policies per tenant, use case, and region. Enforce lineage emission on every accepted artifact. Add real-time risk scoring that weights classification tier against the sensitivity of the destination pipeline stage.

??? note "Tradeoffs"
    - Adds latency at intake
    - Creates a central dependency — failure cascades to all pipelines unless designed for resilience, like a Circuit Breaker with anomaly trigger
    - Forces upstream producers to conform to metadata contracts

??? note "Intent"
    Attach a tamper-evident governance envelope to every data artifact so classification, purpose, ownership, and lineage travel with the data through every downstream AI processing stage.


??? note "Problem"
    In practice, classification labels assigned at the source warehouse are stripped the moment data is exported to a feature store, embedded into a vector database, or copied into a fine-tuning bucket. Engineers then make ad-hoc trust decisions on naked artifacts, retention clocks restart at each hop, and PII that was clearly tagged in the system of record becomes anonymous bytes in an embedding index.


??? note "Base Pattern Adapted"
    This is the Decorator pattern lifted into data architecture — a structured, signed envelope wraps the payload at ingress and accompanies it through every transformation, equivalent to the "context object" or "message envelope" used in enterprise integration. It is also a direct adaptation of the Sticky Policy concept from privacy engineering.


??? note "Forces"
    Labels assigned once at the source must survive copies, transforms, embeddings, and exports. Envelopes must be machine-readable by retrieval, training, and evaluation pipelines without bespoke per-pipeline code. Producers resist envelope discipline if it adds friction; consumers resist if they cannot trust envelope contents. Envelope schema must evolve without breaking existing artifacts. Envelopes must be verifiable independently of the system that created them.


??? note "Implementation — Tier 1 — Foundational"
    Define a minimum viable envelope schema with five required fields: classification, retention\_class, purpose, data\_owner, and lineage\_parent\_id. Persist envelopes alongside artifacts (sidecar JSON, object metadata, or a column on the row) in raw zones, feature stores, vector indices, and training buckets. Reject artifacts at ingress and at training-data assembly time when the envelope is absent or malformed.

    - **Tier 2 — Hardening** — Sign envelopes (HMAC or detached signature) so downstream consumers can verify provenance and detect tampering. Wire envelope propagation into the data platform: Apache Atlas or DataHub for catalog-level lineage, OPA or Cedar for policy decisions that read the envelope, and Microsoft Purview, Collibra, or OneTrust for governance workflows. Expand the envelope with jurisdiction, consent\_basis, and aup\_tags.
    - **Tier 3 — Advanced** — Make the envelope the single source of truth that drives retrieval ACLs (P3), retention (P4), erasure (P5), AUP enforcement (P8), and output classification (P10). Implement envelope inheritance rules so that embeddings inherit from source rows, fine-tuned adapters inherit from training sets, and generated outputs inherit from retrieved context.

??? note "Tradeoffs"
    Envelopes are the substrate every other pattern in this chapter assumes; without them, P3 through P10 degrade to best-effort heuristics. The primary tradeoff is increased operational and maintenance overhead. Pipelines must be fitted to handle envelope fields, and security engineering teams must maintain the schema lifecycle.


??? note "Intent"
    Enforce per-document access controls, classification rules, and tenant scoping at the moment of retrieval so that the LLM never composes responses from data the requesting principal is not entitled to see.


??? note "Problem"
    Retrieval-augmented generation systems routinely consolidate documents from sources with heterogeneous ACLs — SharePoint sites, Confluence spaces, ticketing systems, HR records — into a single vector index. Once embedded, the original entitlement model is lost, and any user who can query the index can surface any chunk.


??? note "Base Pattern Adapted"
    This is the Policy Enforcement Point pattern from XACML / ABAC architectures, instantiated as a retrieval-time filter rather than an API gateway filter. It also adapts row-level security (RLS) from relational databases into the vector and hybrid-search domain.


??? note "Forces"
    Vector indices flatten heterogeneous ACL models, but the source-of-truth entitlements must still be honored. Filter pushdown into the vector store is faster and safer than post-hoc filtering after a top-k search. Tenant isolation must be enforced even when an attacker controls the prompt. Classification labels must shape both retrieval and the synthesized answer. Stale ACLs in the index lag the system of record; reconciliation cadence matters.


??? note "Implementation — Tier 1 — Foundational"
    Propagate the Metadata Envelope (P2) into the vector store as filterable metadata: acl\_groups, classification, tenant\_id, purpose\_allowed. Apply pgvector with PostgreSQL Row-Level Security, Pinecone metadata filters, Milvus query filter expressions, Weaviate where clauses, or Elasticsearch document-level security to enforce these at query time. Reject retrieval requests that arrive without an authenticated principal and a declared purpose. Cross-link to Chapter 6 RAG Pattern 1 (Retrieval-Time ACL Enforcement).

    - **Tier 2 — Hardening** — Move from group-based ACLs to attribute-based access control evaluated by OPA, Cedar, or OpenFGA, where the principal, the document envelope, and the request context jointly determine eligibility. Re-rank or suppress chunks whose classification exceeds the session's clearance, and have the composition step refuse to cite Restricted material in a Confidential-tier conversation.
    - **Tier 3 — Advanced** — Partition indices by trust boundary (per-tenant, per-jurisdiction, per-classification) when filter-based isolation is insufficient for the threat model. Implement purpose-aware retrieval where the same query under different declared purposes returns different result sets, with full audit. Adopt query-time differential disclosure: redact spans within otherwise-permitted documents based on the requester's clearance.

??? note "Tradeoffs"
    Filter-based isolation is cheaper and more flexible than physical partitioning but trusts the index implementation to honor filters under adversarial query construction. Physical partitioning is robust but multiplies operational cost. Most enterprises end with a hybrid.


??? note "Intent"
    Apply explicit retention, archival, and purge policies to every class of AI artifact — training data, embeddings, caches, evaluation sets, traces, and prompts — so that data does not accumulate indefinitely beyond its lawful or business purpose.


??? note "Problem"
    AI systems create a long tail of derivative artifacts that escape conventional data-retention regimes. Embeddings persist after the source rows are deleted; prompt and completion logs sit in observability backends with no defined expiry; evaluation sets are forked into shared drives; fine-tuning datasets are archived "just in case." Storage cost is the visible symptom; the real risks are regulatory exposure, enlarged breach blast radius, and conflicting retention obligations between jurisdictions.


??? note "Base Pattern Adapted"
    This is the Scheduler / Reaper pattern from systems engineering applied to data, combined with the Policy-Driven Lifecycle Management approach long established in records management (ISO 15489) and storage tiering.


??? note "Forces"
    Retention obligations vary by data class, jurisdiction, contract, and purpose, and they conflict. Derivative artifacts inherit obligations from their sources but live in different stores. Legal-hold overrides must suspend purges. Some artifacts have minimum retention floors, not just ceilings. Cost optimization and compliance both pull toward purge; reproducibility and forensics pull toward retention.


??? note "Implementation — Tier 1 — Foundational"
    Define a retention class taxonomy (e.g., transient, operational-30d, business-1y, regulated-7y, permanent-with-review) and bind every artifact to one via its Metadata Envelope (P2). Configure native lifecycle policies on the underlying stores: AWS S3 Lifecycle, GCS Object Lifecycle, Azure Blob Lifecycle, Snowflake retention and time-travel policies, and database-level TTLs for caches and vector indices. Schedule purges with an audit record per object.

    - **Tier 2 — Hardening** — Extend lifecycle coverage to AI-specific artifacts the platform tier does not address natively: vector embeddings, prompt/response traces, evaluation harness outputs, fine-tuning checkpoints, and LoRA adapters. Implement legal-hold flags that suspend purges and record the holding authority. Integrate retention decisions with the data catalog so analysts can see expiry dates on every dataset.
    - **Tier 3 — Advanced** — Drive lifecycle from purpose limitation: when the declared purpose expires, trigger the Erasure Orchestrator (P5) rather than waiting for the scheduled TTL. Implement jurisdictional retention resolvers that pick the most restrictive applicable policy across overlapping regimes. Generate retention attestations for auditors showing not just policy but realized purge events.

??? note "Tradeoffs"
    Aggressive retention is the cheapest defense against many risks but conflicts with model reproducibility, forensic investigation, and regulatory minimums. The controller is only credible if it can demonstrate actual purge.


??? note "Intent"
    Execute full-chain deletion of an individual's or a tenant's data across raw sources, derivatives, embeddings, fine-tuned adapters, traces, and backups, with verifiable receipts and lineage-scoped blast-radius analysis.


??? note "Problem"
    Right-to-be-forgotten requests arrive with an expectation of completeness that AI pipelines routinely fail to meet. Even when raw rows are deleted, the subject's data persists in vector embeddings, in prompt/response logs, in evaluation snapshots, in fine-tuned adapter weights, and in backups.


??? note "Base Pattern Adapted"
    This is the Saga pattern from distributed transactions, adapted to long-running cross-system deletion workflows with compensating actions, combined with the Audit Trail pattern to produce verifiable erasure receipts. GDPR Art. 17 and CCPA / CPRA §1798.105 codify the user-facing obligation.


??? note "Forces"
    Deletion must propagate to every derivative store. Some derivatives (fine-tuned weights) cannot be selectively erased without retraining. DSR SLAs (typically 30–45 days) constrain orchestration latency. Backups and immutable logs require crypto-shredding or holistic key destruction strategies. Verifiability matters as much as execution.


??? note "Implementation — Tier 1"
    Wire DSR intake (OneTrust, TrustArc, Securiti, or an in-house workflow) into a lineage-driven scope resolver that uses the Lineage Ledger (P6) to enumerate every derivative of the subject's data: raw rows, feature store records, embeddings, prompt/trace logs, evaluation samples, cached completions. Execute deletions in dependency order, capturing per-store receipts. Document the subset of artifacts (e.g., fully-baked fine-tuned weights) that cannot be selectively erased, and define the compensating control.

    - **Tier 2** — Move from declared completion to verified completion: cryptographic deletion receipts per store, post-deletion search probes that confirm the subject is not retrievable, and tenant-level erasure tests run during offboarding. Adopt crypto-shredding for immutable stores. Integrate with Chapter 5 Pattern 5 (Verifiable Erasure) for the model-tier mechanics.
    - **Tier 3** — Implement machine unlearning techniques where the threat model demands it — Sharded, Isolated, Sliced, Aggregated (SISA, Bourtoule1 et al. 2021)-style sharded training (Bourtoule et al., 2021) that allows targeted re-training of only affected shards, influence-function-based approximate unlearning for non-critical models, or scheduled retraining windows for high-value models.

??? note "Tradeoffs"
    Erasure orchestration is the single most expensive control in this chapter to mature; lineage gaps, immutable logs, and baked-in model weights all conspire against verifiability. Crypto-shredding shifts the problem from data deletion to key management. 1L. Bourtoule et al., "Machine Unlearning" (SISA), IEEE S&P 2021.


??? note "Intent"
    Maintain a queryable, machine-readable record that connects every training run, dataset version, code commit, evaluation result, and deployed model so that provenance questions can be answered deterministically.


??? note "Problem"
    When a vulnerability, licensing dispute, poisoning incident, or regulator request arrives, the organization must answer: which models were trained on dataset version X? Which production endpoints serve those models? Without a lineage ledger, these questions take weeks of forensic work.


??? note "Base Pattern Adapted"
    This is the Event Sourcing pattern combined with the Bill-of-Materials pattern from software supply-chain security (SBOM), extended to AI artifacts. CycloneDX ML-BOM (ECMA-424) and SPDX 3.0 AI Profile codify the AI-specific schema; OpenLineage codifies the event stream; the Data Bill of Materials (DBOM) concept extends this to upstream data.


??? note "Forces"
    Lineage must be captured automatically; manual lineage decays within weeks. The ledger must span data, code, models, evaluations, and deployments. Replayability is the gold standard but often infeasible for large foundation models. Open standards (CycloneDX, SPDX, OpenLineage) avoid lock-in but evolve. The ledger itself is a high-value artifact and must be tamper-evident.


??? note "Implementation — Tier 1"
    Emit OpenLineage events from every data pipeline (Airflow, Spark, dbt) and from training jobs. Tag each training run with the dataset version (DVC, LakeFS, Delta, or warehouse snapshot ID), the code commit, the container image digest, the evaluation set version, and the resulting model artifact hash. Persist these in a catalog (Marquez, DataHub, Apache Atlas, OpenMetadata) and require a populated lineage record before promotion to staging.

    - **Tier 2** — Generate a CycloneDX ML-BOM for every trained model with components, dependencies, training data references, and evaluation results. Include the AI-BOM in the model registry alongside the weights and the model card. Use OpenLineage facets to attach data quality, classification, and consent-basis information to dataset nodes.
    - **Tier 3** — Pursue replayability where feasible: pin all inputs and re-execute a sampled subset of training runs as a continuous integrity check. Anchor lineage entries in an append-only or notarized log (transparency log, blockchain-anchored hash, or signed sequence) so that lineage cannot be silently rewritten. Cross-link to Chapter 5 Pattern 4 (Lineage-Anchored Training).

??? note "Tradeoffs"
    A lineage ledger is a force multiplier for almost every other control in this chapter, but it is a high-coupling investment. Replayability is expensive and often impossible for the largest models.


??? note "Intent"
    Capture the telemetry needed to operate, debug, and audit AI systems while preventing the observability layer itself from becoming an uncontrolled copy of sensitive inputs, outputs, and intermediate state.


<small>:material-file-document-outline: [Read this chapter in the PDF (p. 11)](https://genai.owasp.org/download/58899/#page=11)</small>

!!! quote "Source"
    Extracted from **[GenAI Data Security Best Practices v2 - Part 2](https://genai.owasp.org/resource/genai-data-security-best-practices-v2-part2/)** ([PDF](https://genai.owasp.org/download/58899/)) — OWASP GenAI Security Project, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Text was extracted automatically; consult the original for figures and tables.
