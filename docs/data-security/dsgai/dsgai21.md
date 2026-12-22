---
title: DSGAI21 Disinformation & Integrity Attacks via Data Poisoning
description: 'Disinformation becomes a data security attack when an adversary deliberately introduces false, misleading, or manipulated data into a source that an AI system trusts — a training corpus, a vector knowledge store, a retrieval index, a tool output, or a live data feed — with the intent of causing the '
---

# DSGAI21 Disinformation & Integrity Attacks via Data Poisoning

<div class="risk-hero" style="--accent:#1c7ed6">
<div class="risk-hero__rank">#21</div>
<div class="risk-hero__body">
<div class="risk-hero__list">Data Security Risks (DSGAI 2026)</div>
<p>Disinformation becomes a data security attack when an adversary deliberately introduces false, misleading, or manipulated data into a source that an AI system trusts — a training corpus, a vector knowledge store, a retrieval index, a tool output, or a live data feed — with the intent of causing the system to encode…</p>
<div class="risk-hero__stats"><span class="stat"><b>16</b> mitigations</span><span class="stat"><b>1</b> CVEs</span></div>
</div>
</div>

## :material-text-box-outline: Description

Disinformation becomes a data security attack when an adversary deliberately introduces false, misleading, or manipulated data into a source that an AI system trusts — a training corpus, a vector knowledge store, a retrieval index, a tool output, or a live data feed — with the intent of causing the system to encode and surface that false information as authoritative to downstream users or automated decision processes.

The attack surface spans the full data ingestion lifecycle. At training time, malicious contributors inject misleading samples into open, crowdsourced, or scraped datasets — subtly altered facts, fabricated citations, poisoned embeddings — that cause the base or fine-tuned model to internalize false beliefs that are difficult to detect post-training and technically challenging to remove without full retraining. At retrieval time, the attack surface shifts to the knowledge stores feeding RAG pipelines: an adversary who can write to, contribute to, or compromise a trusted data source — an internal wiki, a public knowledge base, a threat intelligence feed, a news aggregator — can introduce false records that are retrieved with high semantic relevance and surfaced to users with the implicit authority of the retrieval system behind them. The model does not hallucinate; it accurately retrieves and presents what it was given. The disinformation carries the appearance of grounded, cited output.

A particularly dangerous amplification pattern emerges during crisis and high-tempo decision contexts — active incident response, zero-day vulnerability frenzies, breaking threat intelligence cycles — where operators are querying AI systems rapidly, under pressure, and with reduced capacity for source verification. An adversary who seeds false technical details (incorrect CVE descriptions, fabricated patch statuses, misleading IOCs) into sources that RAG systems index in near real-time can cause those systems to confidently surface and propagate the disinformation precisely when it will cause the most operational damage and be least likely to be challenged. The Grok incident, where a production RAG system ingested and parroted externally introduced false information, illustrates that this is not a theoretical attack path.

The integrity failure is compounded when AI systems are embedded in automated decision pipelines — threat triage, clinical decision support, financial risk scoring — where a human verification step has been removed or compressed. In these contexts, disinformation injected into a trusted data source propagates directly into operational decisions without a meaningful opportunity for correction.

## :material-view-dashboard-outline: Breakdown

=== ":material-incognito: Attacker"

    Adversaries executing disinformation attacks against AI systems do not need to compromise infrastructure — they need only to write to a source that the target system trusts. This is a fundamentally different threat model from most entries in this framework: the attacker's primary capability is content creation and distribution, not technical exploitation, and the AI system itself becomes the amplification mechanism.

    At the most accessible end, an adversary with the ability to contribute to any publicly indexed source — a wiki, a threat intelligence aggregator, a public forum, a crowdsourced dataset — can introduce false information that RAG pipelines will retrieve and present as authoritative without any network-layer breach. The barrier to entry is low; the blast radius is determined by how many downstream systems trust the poisoned source. More sophisticated adversaries target the timing and context of injection as carefully as the content itself.

    A disinformation payload seeded into a threat intelligence feed during a zero-day disclosure window, or into a clinical knowledge base ahead of a disease outbreak, is designed to be retrieved precisely when operators are under the most pressure and least able to verify sources — maximizing operational impact while minimizing the window for detection. At the most capable end, nation-state and well-resourced actors can execute coordinated cross-source poisoning campaigns, seeding consistent false narratives across multiple independently indexed sources simultaneously so that retrieval systems surface corroborating results from what appear to be independent authorities, defeating source diversity as a verification heuristic.

    In automated decision pipelines — where AI output flows directly into threat triage, clinical recommendations, or financial scoring without a human review step — the attacker achieves operational effect without ever needing to interact with the target organization's systems directly. The AI pipeline delivers the attack.

=== ":material-flash-alert-outline: Impact"

    Encoding of false beliefs in model weights that persist through deployment and resist targeted removal; surfacing of adversary-controlled false information to users with the implicit authority of a grounded, retrieval-backed AI response; operational damage in high-stakes decision contexts where AI output informs incident response, clinical decisions, or financial actions; erosion of trust in AI-assisted decision-making once integrity compromise is discovered; and regulatory exposure where AI systems operating in high-risk categories under the EU AI Act are found to have produced incorrect outputs derived from compromised training or retrieval data.

=== ":material-shield-check-outline: Mitigations (16)"

    !!! tip "General"
        1. **Source provenance and trust scoring for RAG pipelines** — Not all sources in a retrieval index should be treated as equally authoritative. Implement source provenance tracking — origin, curation method, last verified date, trust tier — and propagate trust scores to retrieval results. Degrade confidence signaling on low-provenance sources; do not allow unverified external contributions to achieve the same retrieval weight as internally curated, verified sources.
        2. **Write-access controls on knowledge stores** — Treat write access to any data source indexed by a RAG pipeline with the same sensitivity as write access to production infrastructure. Unauthorized or unreviewed writes to knowledge stores are integrity attacks, not just data management failures. Apply approval workflows and audit logging to knowledge store contributions.
        3. **Dataset integrity validation and anomaly detection at ingestion** — Scan incoming training and retrieval data for statistical anomalies, semantic outliers, and structural inconsistencies that may indicate poisoning. For fine-tuning datasets sourced from open or crowdsourced corpora, apply adversarial sample detection and provenance checks before ingestion.
        4. **Retrieval result citation and source transparency** — AI systems surfacing retrieved content should expose source metadata — origin, recency, trust tier — to users, particularly in high-stakes contexts. Do not present retrieved content as undifferentiated model output. Making the provenance chain visible gives human operators the information needed to challenge suspicious outputs.
        5. **Heightened vigilance gates during crisis or high-tempo periods** — When AI systems are operating in known high-pressure contexts — active incident response, zero-day cycles, breaking threat intelligence — apply additional validation gates on recently indexed or low-provenance sources. Rate-limit or quarantine new external source contributions during active crisis windows.
        6. **Integrity testing for training corpora** — Include adversarial integrity evaluation as part of model validation — test whether models trained on a given dataset can be induced to surface known false claims that were injected at low frequency into the training corpus. This is the training-time analog of red-teaming for safety.
        7. **Human-in-the-loop checkpoints for high-stakes automated decisions** — Where AI systems feed directly into automated operational decisions, insert verification checkpoints — particularly when the decision is irreversible or the AI output cites recently indexed or external sources. Remove the assumption that retrieval-grounded output is inherently trustworthy.
        8. **Dataset Bill of Materials with integrity attestation** — Extend the Dataset Bill of Materials (see [DSGAI13](dsgai13.md "Vector Store Platform Data Security")) to include integrity attestation records for training corpora and retrieval sources — documenting curation method, contributor vetting, and anomaly scan results as first-class provenance artifacts.

    !!! success "Tier 1 – Foundational"
        1. **Write-access controls on knowledge stores** — Approval workflows, contributor vetting, and audit logging for all writes to RAG-indexed sources. Scope: Build.
        2. **Source provenance tracking** — Origin, curation method, and trust tier recorded for all retrieval sources; propagated to retrieval results. Scope: Build.
        3. **Retrieval source transparency** — Source metadata surfaced to users alongside retrieved content in high-stakes contexts. Scope: Build.

    !!! info "Tier 2 – Hardening"
        1. **Ingestion anomaly detection** — Statistical and semantic anomaly scanning for training and retrieval data at ingestion boundaries. Scope: Build.
        2. **Trust-tiered retrieval weighting** — Retrieval ranking incorporating source provenance and trust score, not solely semantic similarity. Scope: Build.
        3. **Crisis-period ingestion gates** — Elevated validation controls on new or external source contributions during active high-tempo operational periods. Scope: Build.

    !!! abstract "Tier 3 – Advanced"
        1. **Adversarial integrity evaluation** — Red-team testing of fine-tuned models for susceptibility to low-frequency poisoning in training corpora, as a standard pre-deployment validation step. Scope: Build.
        2. **Automated human-in-the-loop triggers** — Automated checkpoints routing AI-informed decisions to human review when output is derived from low-provenance or recently indexed sources in irreversible decision contexts. Scope: Build.

=== ":material-sword-cross: Scenarios"

    During an active zero-day disclosure, an adversary seeds fabricated remediation guidance — plausible-looking but technically incorrect patch instructions — into a publicly accessible threat intelligence aggregator that multiple organizations' RAG pipelines index as a trusted source. Within hours, enterprise security assistants queried by incident responders retrieve and present the false guidance as authoritative, citing the aggregator as a source. Teams deploy the incorrect remediation, believing their systems are patched. The disinformation is not detected until a second-order incident occurs. No model hallucinated; every system performed exactly as designed — the integrity failure was entirely in the data.

=== ":material-bug-outline: CVEs (1)"

    - No specific CVE. The Grok RAG incident — where a production retrieval-augmented system ingested and surfaced externally introduced false information as authoritative output — is the primary real-world reference for this entry. Crowdsourced dataset poisoning campaigns targeting open training corpora represent an active and documented attack class in academic literature, though public attribution of production incidents remains limited.

=== ":material-book-open-variant: References (3)"

    - Jamieson O'Reilly — "Crisis Time Disinformation and the New Reality of Information Warfare": <https://x.com/theonejvo/status/2001532301260525604>
    - For adjacent content on AI-generated disinformation as a content and narrative risk (out of scope for this entry): see GenAI Risk project documentation.
    - **For dataset integrity and provenance controls** — see [DSGAI13](dsgai13.md "Vector Store Platform Data Security") (Synthetic Data, Anonymization & Transformation Pitfalls) and the Dataset Bill of Materials framework.

## :material-scale-balance: Compliance frameworks

| Framework | Controls |
|---|---|
| [NIST AI RMF 1.0](https://doi.org/10.6028/NIST.AI.100-1) | `GV-1.7` `MS-2.5` `MS-3.3` `MG-2.2` |
| [ISO/IEC 42001:2023](https://www.iso.org/standard/81230.html) | `A.7.2` `A.7.3` `A.5.2` `A.8.1` |
| [EU AI Act](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689) | `Art. 10` `Art. 15` `Art. 55(1)(a)` `Art. 50` |
| [MITRE ATLAS](https://atlas.mitre.org) | `AML.T0045` `AML.T0020` `AML.T0043` |

85 mappings to 24 frameworks in the [OWASP GenAI Security crosswalk](https://genai-security-project.github.io/crosswalk/) v4.0.0, most of them unreviewed proposals. [Every framework, with CSV export](https://akashtalole.github.io/AI-OWASP/grc.html?tab=frameworks&risk=DSGAI21) · [how the frameworks compare](../../governance/frameworks.md).

## :material-file-document-check-outline: OWASP Cheat Sheets

- [LLM Prompt Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [Retrieval-Augmented Generation (RAG) Security](https://cheatsheetseries.owasp.org/cheatsheets/RAG_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [Secure AI/ML Model Ops](https://cheatsheetseries.owasp.org/cheatsheets/Secure_AI_Model_Ops_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>

## :material-link-variant: Related risks across OWASP lists

[DSGAI13 · Vector Store Platform Data Security](dsgai13.md){ .chip .chip--data }

<div class="page-nav" markdown>
[:material-arrow-left: DSGAI20 Model Exfiltration & IP Replication](dsgai20.md){ .md-button } [:material-view-grid-outline: All Data Security Risks (DSGAI 2026)](index.md){ .md-button }
</div>

!!! quote "Source"
    Extracted from **[OWASP GenAI Data Security Risks & Mitigations 2026](https://genai.owasp.org/resource/owasp-genai-data-security-risks-mitigations-2026/)**, pages 96–100 ([PDF](https://genai.owasp.org/download/53429/#page=96)) — OWASP GenAI Security Project, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Text was extracted automatically; consult the original for figures and tables.
