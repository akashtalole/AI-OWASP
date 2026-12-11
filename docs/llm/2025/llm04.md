---
title: LLM04:2025 Data and Model Poisoning
description: Data poisoning occurs when pre-training, fine-tuning, or embedding data is manipulated to introduce vulnerabilities, backdoors, or biases. This manipulation can compromise model security, performance, or ethical behavior, leading to harmful outputs or impaired capabilities.
---

# LLM04:2025 Data and Model Poisoning

<div class="risk-hero" style="--accent:#6f42c1">
<div class="risk-hero__rank">#4</div>
<div class="risk-hero__body">
<div class="risk-hero__list">LLM Top 10 (2025)</div>
<p>Data poisoning occurs when pre-training, fine-tuning, or embedding data is manipulated to introduce vulnerabilities, backdoors, or biases. This manipulation can compromise model security, performance, or ethical behavior, leading to harmful outputs or impaired capabilities.</p>
<div class="risk-hero__stats"><span class="stat"><b>7</b> examples</span><span class="stat"><b>10</b> mitigations</span><span class="stat"><b>5</b> scenarios</span></div>
</div>
</div>

## :material-text-box-outline: Description

Data poisoning occurs when pre-training, fine-tuning, or embedding data is manipulated to introduce vulnerabilities, backdoors, or biases. This manipulation can compromise model security, performance, or ethical behavior, leading to harmful outputs or impaired capabilities. Common risks include degraded model performance, biased or toxic content, and exploitation of downstream systems.

Data poisoning can target different stages of the LLM lifecycle, including pre-training (learning from general data), fine-tuning (adapting models to specific tasks), and embedding (converting text into numerical vectors). Understanding these stages helps identify where vulnerabilities may originate. Data poisoning is considered an integrity attack since tampering with training data impacts the model's ability to make accurate predictions. The risks are particularly high with external data sources, which may contain unverified or malicious content.

Moreover, models distributed through shared repositories or open-source platforms can carry risks beyond data poisoning, such as malware embedded through techniques like malicious pickling, which can execute harmful code when the model is loaded. Also, consider that poisoning may allow for the implementation of a backdoor. Such backdoors may leave the model's behavior untouched until a certain trigger causes it to change. This may make such changes hard to test for and detect, in effect creating the opportunity for a model to become a sleeper agent.

## :material-view-dashboard-outline: Breakdown

=== ":material-alert-outline: Examples (7)"

    1. Malicious actors introduce harmful data during training, leading to biased outputs. Techniques like "Split-View Data Poisoning" or "Frontrunning Poisoning" exploit model training dynamics to achieve this.
    2. **(Ref. link** — Split-View Data Poisoning)
    3. **(Ref. link** — Frontrunning Poisoning)
    4. Attackers can inject harmful content directly into the training process, compromising the model's output quality.
    5. Users unknowingly inject sensitive or proprietary information during interactions, which could be exposed in subsequent outputs.
    6. Unverified training data increases the risk of biased or erroneous outputs.
    7. Lack of resource access restrictions may allow the ingestion of unsafe data, resulting in biased outputs.

=== ":material-shield-check-outline: Mitigations (10)"

    1. Track data origins and transformations using tools like OWASP CycloneDX or ML-BOM. Verify data legitimacy during all model development stages.
    2. Vet data vendors rigorously, and validate model outputs against trusted sources to detect signs of poisoning.
    3. Implement strict sandboxing to limit model exposure to unverified data sources. Use anomaly detection techniques to filter out adversarial data.
    4. Tailor models for different use cases by using specific datasets for fine-tuning. This helps produce more accurate outputs based on defined goals.
    5. Ensure sufficient infrastructure controls to prevent the model from accessing unintended data sources.
    6. Use data version control (DVC) to track changes in datasets and detect manipulation. Versioning is crucial for maintaining model integrity.
    7. Store user-supplied information in a vector database, allowing adjustments without re-training the entire model.
    8. Test model robustness with red team campaigns and adversarial techniques, such as federated learning, to minimize the impact of data perturbations.
    9. Monitor training loss and analyze model behavior for signs of poisoning. Use thresholds to detect anomalous outputs.
    10. During inference, integrate Retrieval-Augmented Generation (RAG) and grounding techniques to reduce risks of hallucinations.

=== ":material-sword-cross: Scenarios (5)"

    ??? example "Scenario #1"
        An attacker biases the model's outputs by manipulating training data or using prompt injection techniques, spreading misinformation.

    ??? example "Scenario #2"
        Toxic data without proper filtering can lead to harmful or biased outputs, propagating dangerous information.

    ??? example "Scenario # 3"
        A malicious actor or competitor creates falsified documents for training, resulting in model outputs that reflect these inaccuracies.

    ??? example "Scenario #4"
        Inadequate filtering allows an attacker to insert misleading data via prompt injection, leading to compromised outputs.

    ??? example "Scenario #5"
        An attacker uses poisoning techniques to insert a backdoor trigger into the model. This could leave you open to authentication bypass, data exfiltration or hidden command execution.

=== ":material-sitemap-outline: Frameworks (2)"

    Refer to this section for comprehensive information, scenarios strategies relating to infrastructure deployment, applied environment controls and other best practices.

    - AML.T0018 | Backdoor ML Model MITRE ATLAS
    - **NIST AI Risk Management Framework** — Strategies for ensuring AI integrity. NIST

=== ":material-book-open-variant: References (11)"

    - **How data poisoning attacks corrupt machine learning models** — CSO Online
    - **MITRE ATLAS (framework) Tay Poisoning** — MITRE ATLAS
    - **PoisonGPT** — How we hid a lobotomized LLM on Hugging Face to spread fake news: Mithril Security
    - **Poisoning Language Models During Instruction** — Arxiv White Paper 2305.00944
    - **Poisoning Web-Scale Training Datasets - Nicholas Carlini | Stanford MLSys #75** — Stanford MLSys Seminars YouTube Video
    - **ML Model Repositories** — The Next Big Supply Chain Attack Target OffSecML
    - Data Scientists Targeted by Malicious Hugging Face ML Models with Silent Backdoor JFrog
    - **Backdoor Attacks on Language Models** — Towards Data Science
    - **Never a dill moment** — Exploiting machine learning pickle files TrailofBits
    - arXiv:2401.05566 Sleeper Agents: Training Deceptive LLMs that Persist Through Safety Training Anthropic (arXiv)
    - Backdoor Attacks on AI Models Cobalt

## :material-cloud-outline: On Azure and AWS

- **Azure** <span class="tag tag--off">official</span> — [2. Supply-chain and Provenance](https://learn.microsoft.com/en-us/security/zero-trust/catalog-ai-defense-capabilities/supply-chain-provenance) · [5. Model Hardening and Alignment](https://learn.microsoft.com/en-us/security/zero-trust/catalog-ai-defense-capabilities/model-hardening-alignment)<br><small>Microsoft Zero Trust AI defense capability families.</small>
- **AWS** <span class="tag tag--off">official</span> — [2.1 Conduct threat modeling](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-security/best-practices-dev-practices.html#best-practices-2-threat-modeling) · [3.1 Conduct model system card reviews](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-security/best-practices-eval-suites.html#best-practices-3-model-card-reviews) · [5.1 Implement pipelines for fine-tuning data](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-security/best-practices-data.html#best-practices-5-data-pipelines) · [6.1 Use the AWS Security Reference Architecture for AI systems](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-security/best-practices-infrastructure.html#best-practices-6-sec-ref-arch) · [8.1 Implement comprehensive operational observability](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-security/best-practices-incident-response.html#best-practices-8-operational-observability) · …<br><small>13 AWS Prescriptive Guidance practices mapped to LLM04:2025.</small>

Official = the vendor's own mapping; editorial = this guide's closest services. See [cloud mappings](../../cloud/index.md).

## :material-file-document-check-outline: OWASP Cheat Sheets

- [Retrieval-Augmented Generation (RAG) Security](https://cheatsheetseries.owasp.org/cheatsheets/RAG_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [Secure AI/ML Model Ops](https://cheatsheetseries.owasp.org/cheatsheets/Secure_AI_Model_Ops_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>

## :material-link-variant: Related risks across OWASP lists

:material-map-marker-path: **MITRE ATLAS:** [`AML.T0018`](https://atlas.mitre.org/techniques/AML.T0018)

<div class="page-nav" markdown>
[:material-arrow-left: LLM03:2025 Supply Chain](llm03.md){ .md-button } [:material-view-grid-outline: All LLM Top 10 (2025)](index.md){ .md-button } [LLM05:2025 Improper Output Handling :material-arrow-right:](llm05.md){ .md-button }
</div>

!!! quote "Source"
    Extracted from **[OWASP Top 10 for LLM Applications 2025](https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/)**, pages 20–22 ([PDF](https://genai.owasp.org/download/43299/#page=20)) — OWASP GenAI Security Project, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Text was extracted automatically; consult the original for figures and tables.
