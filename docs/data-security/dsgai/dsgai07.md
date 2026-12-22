---
title: DSGAI07 Data Governance, Lifecycle & Classification for AI Systems
description: In conventional data systems, a governance failure — missing classification label, expired retention policy, absent lineage record — is contained to the layer where it occurs.
---

# DSGAI07 Data Governance, Lifecycle & Classification for AI Systems

<div class="risk-hero" style="--accent:#1c7ed6">
<div class="risk-hero__rank">#7</div>
<div class="risk-hero__body">
<div class="risk-hero__list">Data Security Risks (DSGAI 2026)</div>
<p>In conventional data systems, a governance failure — missing classification label, expired retention policy, absent lineage record — is contained to the layer where it occurs.</p>
<div class="risk-hero__stats"><span class="stat"><b>15</b> mitigations</span><span class="stat"><b>1</b> CVEs</span></div>
</div>
</div>

## :material-text-box-outline: Description

In conventional data systems, a governance failure — missing classification label, expired retention policy, absent lineage record — is contained to the layer where it occurs. In AI pipelines, the same failure propagates forward and embeds itself in derived artifacts that outlive the source data, are difficult to enumerate, and are in many cases technically irreversible. This propagation dynamic is what elevates data governance from a compliance hygiene concern to a data security risk in GenAI contexts.

The failure pattern typically unfolds in three compounding stages. First, data enters without classification: a CSV containing patient notes lacks a PHI label; a document with embedded API keys passes automated ingestion gates because no scanner was positioned at that pipeline stage; a dataset assembled from multiple internal sources carries inconsistent sensitivity tags that conflict at merge time. Because classification is absent or inconsistent, downstream controls that gate on sensitivity tier — training blockers, access scoping, retention enforcement — have nothing to act on. The data flows through.

Second, lifecycle obligations are not applied to derived artifacts: the source record is eventually deleted — in response to a DSR erasure request, a retention schedule, or an incident — but the embedding generated from it persists in the vector store, the fine-tuning run that ingested it is not linked back to the source record in any inventory, and the nightly backup taken before deletion retains the raw content. When a new feature triggers re-indexing of the backup, the deleted record re-enters the live retrieval surface. The organization believes it has honored the erasure obligation; it has not.

Third, lineage gaps make remediation impossible: when a regulator asks for proof of consent for a dataset used in fine-tuning, or when an incident requires the organization to determine the blast radius of a compromised data source, there is no artifact linking training runs to specific dataset versions, no record of which consent artifacts cover which records, and no inventory of which derived artifacts were produced from the affected source. The organization cannot scope the problem, cannot prove compliance, and cannot execute targeted remediation. In the AI context this is particularly acute: without data-to-model lineage, machine unlearning or targeted retraining — the technical mechanisms for honoring erasure at the weight level — cannot be scoped or executed.

## :material-view-dashboard-outline: Breakdown

=== ":material-incognito: Attacker"

    Weak or inconsistent data governance across the AI lifecycle enables attackers to exploit how data is collected, classified, transformed, retained, and reused by AI systems. Unlike traditional applications, AI systems continuously ingest, remix, and redistribute data across training, inference, and automation workflows.

    A primary attack capability is unauthorized exposure of sensitive data through misclassification. If training, inference, or context data is not accurately classified such as personal data, regulated data, or intellectual property AI systems may ingest or surface information that should never be used or disclosed.

    Another critical capability is data exfiltration through AI mediated workflows. AI systems act as powerful data movers: retrieving from multiple sources, synthesizing results, and exporting outputs into chats, tickets, emails, or external tools. When governance controls are not AI aware, attackers can exploit legitimate AI use cases to aggregate and exfiltrate sensitive data at scale.

=== ":material-flash-alert-outline: Impact"

    DSR erasure obligations violated through persistence of derived artifacts after source deletion; regulatory exposure where lineage gaps prevent proof of lawful basis for training data; uncontrolled propagation of sensitive or incorrectly classified data into embeddings, fine-tuned weights, logs, and backups beyond the scope of intended access controls; inability to scope or execute remediation following a data incident due to absent data-to-model lineage; and audit failures triggering investigation or enforcement where consent or provenance cannot be demonstrated.

=== ":material-shield-check-outline: Mitigations (15)"

    !!! tip "General"
        1. **Classification must propagate to all derived artifacts** — Any sensitivity label, retention schedule, or access control applied to a source record must be inherited by every artifact derived from it — embeddings, vector index entries, log records, fine-tuning datasets, model snapshots, and cached retrievals. Classification that stops at the raw data layer provides no protection once AI pipeline processing begins. If a document is classified Confidential, every vector derived from it carries that classification and is subject to the same controls.
        2. **Erasure scope must include derived artifacts explicitly** — Deletion workflows must enumerate and act on all derived artifacts, not only source records. This requires maintaining a live inventory of artifact-to-source relationships so that a deletion event can propagate to embeddings, index entries, backups, and any training artifacts that ingested the record. Simulated deletion tests — delete a test record and verify no trace in DB, logs, embeddings, backups, and model outputs — should be a standard validation step in pipeline design.
        3. **Data-to-model lineage as a first-class artifact** — Training runs must be linked to specific, versioned dataset snapshots in a durable lineage record. This is not merely a governance best practice — it is a technical prerequisite for machine unlearning and targeted retraining. Without it, erasure obligations that extend to model weights cannot be honored and remediation scope following a data incident cannot be determined. See [DSGAI01](dsgai01.md "Sensitive Data Leakage") for the technical constraints on machine unlearning.
        4. **TTL enforcement for ephemeral and agent-scoped context** — Persistent AI agents that accumulate context across sessions must have time-to-live enforcement applied to context windows, cached retrievals, and agent memory. Ephemeral context that persists beyond session scope creates both a leakage surface and a lifecycle obligation gap.
        5. **Classification scanners at pipeline ingress** — PII, PHI, and secret detection must be positioned at every ingestion boundary — not only at source collection. Pipelines that accept data from multiple upstream sources must re-classify at merge time rather than trusting inherited labels. Block training and indexing jobs for records carrying restricted classifications without explicit approval.
        6. **Automated lifecycle enforcement** — Retention and archival SLAs must be enforced by automation, not policy documents. Backups must carry expiry dates and be purged on schedule. Cryptographic erasure and tombstoning in indexes should be preferred over soft-delete patterns that leave data recoverable.
        7. **Quarterly lineage and classification audits** — Periodic review of data catalogs, lineage graphs, and classification coverage to identify gaps before a regulatory request or incident exposes them. DPIAs should explicitly cover derived AI artifacts, not only raw data flows.

    !!! success "Tier 1 – Foundational"
        1. **Classification propagation** — Sensitivity labels and retention obligations enforced on all derived artifacts — embeddings, logs, backups, fine-tuning datasets — not only source records. Scope: Build.
        2. **Pipeline ingress scanning** — PII, PHI, and secret detection at every ingestion boundary; classification re-evaluated at merge points. Scope: Buy and Build.
        3. **Automated retention enforcement** — Backup expiry, purge scheduling, and cryptographic erasure automated across raw data and derived artifact tiers. Scope: Build.

    !!! info "Tier 2 – Hardening"
        1. **Erasure verification tests** — Simulated deletion tests validating end-to-end removal across DB, logs, embeddings, backups, and agent memory as a standard pipeline validation step. Scope: Build.
        2. **TTL enforcement for agent context** — Time-to-live applied to persistent agent memory, cached retrievals, and ephemeral context windows. Scope: Build.
        3. **Data catalog with mandatory source/license/owner tags** — Lineage events emitted for all pipeline stages; promotion criteria include provenance validation. Scope: Buy and Build.

    !!! abstract "Tier 3 – Advanced"
        1. **Data-to-model lineage registry** — Training runs linked to versioned dataset snapshots in a durable, queryable lineage record enabling targeted retraining and erasure scoping at the weight level. Scope: Build.
        2. **Derived-artifact inventory for DSR workflows** — Live mapping of source records to all derived artifacts enabling erasure propagation without manual enumeration. Scope: Build.

=== ":material-sword-cross: Scenarios"

    A deleted customer's records are removed from the operational database following a GDPR erasure request. The records were ingested into a RAG pipeline three months prior. The derived embeddings remain in the vector store; the nightly backup taken before deletion retains the raw records. Six weeks later, a re-indexing job triggered by a vector store migration ingests the backup, restoring the deleted customer's data to the live retrieval surface. When the compliance team attempts to scope the re-exposure, they discover that no lineage record links the embeddings to the source records, no classification tag on the embeddings indicates they were derived from personal data subject to erasure, and no training run inventory records whether the records were used in a fine-tuning job prior to deletion. The erasure obligation cannot be verified or re-executed.

=== ":material-bug-outline: CVEs (1)"

    - None specific. This is a governance and pipeline architecture failure class rather than a traditional software vulnerability. Regulatory enforcement actions — including investigations triggered by inability to demonstrate lawful basis for training data or to satisfy erasure requests — represent the primary evidence base for the risks described in this entry.

## :material-scale-balance: Compliance frameworks

| Framework | Controls |
|---|---|
| [NIST AI RMF 1.0](https://doi.org/10.6028/NIST.AI.100-1) | `GV-1.6` `MP-1.6` `MS-3.3` `MG-3.2` |
| [ISO/IEC 42001:2023](https://www.iso.org/standard/81230.html) | `A.7.2` `A.7.3` `A.2.2` `6.1` |
| [EU AI Act](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689) | `Art. 10` `Art. 17` `Art. 53(1)(a)` |
| [MITRE ATLAS](https://atlas.mitre.org) | `AML.T0024` `AML.T0024.000` `AML.T0036` |

86 mappings to 24 frameworks in the [OWASP GenAI Security crosswalk](https://genai-security-project.github.io/crosswalk/) v4.0.0, most of them unreviewed proposals. [Every framework, with CSV export](https://akashtalole.github.io/AI-OWASP/grc.html?tab=frameworks&risk=DSGAI07) · [how the frameworks compare](../../governance/frameworks.md).

## :material-file-document-check-outline: OWASP Cheat Sheets

- [Retrieval-Augmented Generation (RAG) Security](https://cheatsheetseries.owasp.org/cheatsheets/RAG_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [Secure AI/ML Model Ops](https://cheatsheetseries.owasp.org/cheatsheets/Secure_AI_Model_Ops_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>

## :material-link-variant: Related risks across OWASP lists

[DSGAI01 · Sensitive Data Leakage](dsgai01.md){ .chip .chip--data }

<div class="page-nav" markdown>
[:material-arrow-left: DSGAI06 Tool, Plugin & Agent Data Exchange Risks](dsgai06.md){ .md-button } [:material-view-grid-outline: All Data Security Risks (DSGAI 2026)](index.md){ .md-button } [DSGAI08 Non-Compliance & Regulatory Violations :material-arrow-right:](dsgai08.md){ .md-button }
</div>

!!! quote "Source"
    Extracted from **[OWASP GenAI Data Security Risks & Mitigations 2026](https://genai.owasp.org/resource/owasp-genai-data-security-risks-mitigations-2026/)**, pages 42–45 ([PDF](https://genai.owasp.org/download/53429/#page=42)) — OWASP GenAI Security Project, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Text was extracted automatically; consult the original for figures and tables.
