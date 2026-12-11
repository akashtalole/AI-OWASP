---
title: LLM10:2025 Unbounded Consumption
description: Unbounded Consumption refers to the process where a Large Language Model (LLM) generates outputs based on input queries or prompts. Inference is a critical function of LLMs, involving the application of learned patterns and knowledge to produce relevant responses or predictions.
---

# LLM10:2025 Unbounded Consumption

<div class="risk-hero" style="--accent:#6f42c1">
<div class="risk-hero__rank">#10</div>
<div class="risk-hero__body">
<div class="risk-hero__list">LLM Top 10 (2025)</div>
<p>Unbounded Consumption refers to the process where a Large Language Model (LLM) generates outputs based on input queries or prompts. Inference is a critical function of LLMs, involving the application of learned patterns and knowledge to produce relevant responses or predictions.</p>
<div class="risk-hero__stats"><span class="stat"><b>7</b> examples</span><span class="stat"><b>15</b> mitigations</span><span class="stat"><b>6</b> scenarios</span></div>
</div>
</div>

## :material-text-box-outline: Description

Unbounded Consumption refers to the process where a Large Language Model (LLM) generates outputs based on input queries or prompts. Inference is a critical function of LLMs, involving the application of learned patterns and knowledge to produce relevant responses or predictions.

Attacks designed to disrupt service, deplete the target's financial resources, or even steal intellectual property by cloning a model's behavior all depend on a common class of security vulnerability in order to succeed. Unbounded Consumption occurs when a Large Language Model (LLM) application allows users to conduct excessive and uncontrolled inferences, leading to risks such as denial of service (DoS), economic losses, model theft, and service degradation. The high computational demands of LLMs, especially in cloud environments, make them vulnerable to resource exploitation and unauthorized usage.

## :material-view-dashboard-outline: Breakdown

=== ":material-alert-outline: Examples (7)"

    1. **Variable-Length Input Flood** — Attackers can overload the LLM with numerous inputs of varying lengths, exploiting processing inefficiencies. This can deplete resources and potentially render the system unresponsive, significantly impacting service availability.
    2. **Denial of Wallet (DoW)** — By initiating a high volume of operations, attackers exploit the cost-per-use model of cloud-based AI services, leading to unsustainable financial burdens on the provider and risking financial ruin.
    3. **Continuous Input Overflow** — Continuously sending inputs that exceed the LLM's context window can lead to excessive computational resource use, resulting in service degradation and operational disruptions.
    4. **Resource-Intensive Queries** — Submitting unusually demanding queries involving complex sequences or intricate language patterns can drain system resources, leading to prolonged processing times and potential system failures.
    5. **Model Extraction via API** — Attackers may query the model API using carefully crafted inputs and prompt injection techniques to collect sufficient outputs to replicate a partial model or create a shadow model. This not only poses risks of intellectual property theft but also undermines the integrity of the original model.
    6. **Functional Model Replication** — Using the target model to generate synthetic training data can allow attackers to fine-tune another foundational model, creating a functional equivalent. This circumvents traditional query-based extraction methods, posing significant risks to proprietary models and technologies.
    7. **Side-Channel Attacks** — Malicious attackers may exploit input filtering techniques of the LLM to execute side-channel attacks, harvesting model weights and architectural information. This could compromise the model's security and lead to further exploitation.

=== ":material-shield-check-outline: Mitigations (15)"

    1. **Input Validation** — Implement strict input validation to ensure that inputs do not exceed reasonable size limits.
    2. **Limit Exposure of Logits and Logprobs** — Restrict or obfuscate the exposure of `logit_bias` and `logprobs` in API responses. Provide only the necessary information without revealing detailed probabilities.
    3. **Rate Limiting** — Apply rate limiting and user quotas to restrict the number of requests a single source entity can make in a given time period.
    4. **Resource Allocation Management** — Monitor and manage resource allocation dynamically to prevent any single user or request from consuming excessive resources.
    5. **Timeouts and Throttling** — Set timeouts and throttle processing for resource-intensive operations to prevent prolonged resource consumption.
    6. **6.Sandbox Techniques** — Restrict the LLM's access to network resources, internal services, and APIs.
        - This is particularly significant for all common scenarios as it encompasses insider risks and threats. Furthermore, it governs the extent of access the LLM application has to data and resources, thereby serving as a crucial control mechanism to mitigate or prevent side-channel attacks.
    7. **Comprehensive Logging, Monitoring and Anomaly Detection** — Continuously monitor resource usage and implement logging to detect and respond to unusual patterns of resource consumption.
    8. **Watermarking** — Implement watermarking frameworks to embed and detect unauthorized use of LLM outputs.
    9. **Graceful Degradation** — Design the system to degrade gracefully under heavy load, maintaining partial functionality rather than complete failure.
    10. **Limit Queued Actions and Scale Robustly** — Implement restrictions on the number of queued actions and total actions, while incorporating dynamic scaling and load balancing to handle varying demands and ensure consistent system performance.
    11. **Adversarial Robustness Training** — Train models to detect and mitigate adversarial queries and extraction attempts.
    12. **Glitch Token Filtering** — Build lists of known glitch tokens and scan output before adding it to the model's context window.
    13. **Access Controls** — Implement strong access controls, including role-based access control (RBAC) and the principle of least privilege, to limit unauthorized access to LLM model repositories and training environments.
    14. **Centralized ML Model Inventory** — Use a centralized ML model inventory or registry for models used in production, ensuring proper governance and access control.
    15. **Automated MLOps Deployment** — Implement automated MLOps deployment with governance, tracking, and approval workflows to tighten access and deployment controls within the infrastructure.

=== ":material-sword-cross: Scenarios (6)"

    ??? example "Scenario #1"
        Uncontrolled Input Size An attacker submits an unusually large input to an LLM application that processes text data, resulting in excessive memory usage and CPU load, potentially crashing the system or significantly slowing down the service.

    ??? example "Scenario #2"
        Repeated Requests An attacker transmits a high volume of requests to the LLM API, causing excessive consumption of computational resources and making the service unavailable to legitimate users.

    ??? example "Scenario #3"
        Resource-Intensive Queries An attacker crafts specific inputs designed to trigger the LLM's most computationally expensive processes, leading to prolonged CPU usage and potential system failure.

    ??? example "Scenario #4"
        Denial of Wallet (DoW) An attacker generates excessive operations to exploit the pay-per-use model of cloud-based AI services, causing unsustainable costs for the service provider.

    ??? example "Scenario #5"
        Functional Model Replication An attacker uses the LLM's API to generate synthetic training data and fine-tunes another model, creating a functional equivalent and bypassing traditional model extraction limitations.

    ??? example "Scenario #6"
        Bypassing System Input Filtering A malicious attacker bypasses input filtering techniques and preambles of the LLM to perform a side-channel attack and retrieve model information to a remote controlled resource under their control.

=== ":material-sitemap-outline: Frameworks (13)"

    Refer to this section for comprehensive information, scenarios strategies relating to infrastructure deployment, applied environment controls and other best practices.

    - **MITRE CWE-400** — Uncontrolled Resource Consumption MITRE Common Weakness Enumeration
    - **AML.TA0000 ML Model Access** — Mitre ATLAS & AML.T0024 Exfiltration via ML Inference API MITRE ATLAS
    - AML.T0029 - Denial of ML Service MITRE ATLAS
    - AML.T0034 - Cost Harvesting MITRE ATLAS
    - AML.T0025 - Exfiltration via Cyber Means MITRE ATLAS
    - OWASP Machine Learning Security Top Ten - ML05:2023 Model Theft OWASP ML Top 10
    - API4:2023 - Unrestricted Resource Consumption OWASP Web Application Top 10
    - OWASP Resource Management OWASP Secure Coding Practices
    - **Appendix 1** — LLM Application Architecture and Threat Modeling ggeennaaii..oowwaasspp..oorrgg 39
    - **Project Sponsors**
    - **P(cid:741)(cid:738)jec(cid:743) S(cid:739)(cid:738)(cid:737)(cid:742)(cid:738)(cid:741)(cid:742)** — We a(cid:296)(cid:296)(cid:299)ecia(cid:308)e (cid:271)(cid:311)(cid:299) P(cid:299)(cid:271)jec(cid:308) S(cid:296)(cid:271)(cid:266)(cid:302)(cid:271)(cid:299)(cid:302)(cid:428) f(cid:311)(cid:266)di(cid:266)g c(cid:271)(cid:266)(cid:308)(cid:299)ib(cid:311)(cid:308)i(cid:271)(cid:266)(cid:302) (cid:308)(cid:271) he(cid:259)(cid:296) (cid:302)(cid:311)(cid:296)(cid:296)(cid:271)(cid:299)(cid:308) (cid:308)he (cid:271)bjec(cid:308)i(cid:338)e(cid:302) (cid:271)f (cid:308)he (cid:296)(cid:299)(cid:271)jec(cid:308) a(cid:266)d he(cid:259)(cid:296) (cid:308)(cid:271) c(cid:271)(cid:338)e(cid:299) (cid:271)(cid:296)e(cid:299)a(cid:308)i(cid:271)(cid:266)a(cid:259) a(cid:266)d (cid:271)(cid:311)(cid:308)(cid:299)each c(cid:271)(cid:302)(cid:308)(cid:302) a(cid:311)g(cid:265)e(cid:266)(cid:308)i(cid:266)g (cid:308)he (cid:299)e(cid:302)(cid:271)(cid:311)(cid:299)ce(cid:302) (cid:308)he OWASP(cid:427)(cid:271)(cid:299)g f(cid:271)(cid:311)(cid:266)da(cid:308)i(cid:271)(cid:266) (cid:296)(cid:299)(cid:271)(cid:338)ide(cid:302)(cid:427) The (cid:296)(cid:299)(cid:271)jec(cid:308) (cid:265)ai(cid:266)(cid:308)ai(cid:266)(cid:302) a (cid:338)e(cid:266)d(cid:271)(cid:299) (cid:266)e(cid:311)(cid:308)(cid:299)a(cid:259) a(cid:266)d (cid:311)(cid:266)bia(cid:302)ed a(cid:296)(cid:296)(cid:299)(cid:271)ach(cid:427) S(cid:296)(cid:271)(cid:266)(cid:302)(cid:271)(cid:299)(cid:302) d(cid:271) (cid:266)(cid:271)(cid:308) (cid:299)ecei(cid:338)e (cid:302)(cid:296)ecia(cid:259) g(cid:271)(cid:338)e(cid:299)(cid:266)a(cid:266)ce c(cid:271)(cid:266)(cid:302)ide(cid:299)a(cid:308)i(cid:271)(cid:266)(cid:302) a(cid:302) (cid:296)a(cid:299)(cid:308) (cid:271)f (cid:308)hei(cid:299) (cid:302)(cid:311)(cid:296)(cid:296)(cid:271)(cid:299)(cid:308)(cid:427) S(cid:296)(cid:271)(cid:266)(cid:302)(cid:271)(cid:299)(cid:302) d(cid:271) (cid:299)ecei(cid:338)e (cid:299)ec(cid:271)g(cid:266)i(cid:308)i(cid:271)(cid:266) f(cid:271)(cid:299) (cid:308)hei(cid:299) c(cid:271)(cid:266)(cid:308)(cid:299)ib(cid:311)(cid:308)i(cid:271)(cid:266)(cid:302) i(cid:266) (cid:271)(cid:311)(cid:299) (cid:265)a(cid:308)e(cid:299)ia(cid:259)(cid:302) a(cid:266)d (cid:339)eb (cid:296)(cid:299)(cid:271)(cid:296)e(cid:299)(cid:308)ie(cid:302)(cid:427) If (cid:345)(cid:271)(cid:311) a(cid:299)e i(cid:266)(cid:308)e(cid:299)e(cid:302)(cid:308)ed i(cid:266) (cid:302)(cid:296)(cid:271)(cid:266)(cid:302)(cid:271)(cid:299)i(cid:266)g (cid:308)he (cid:296)(cid:299)(cid:271)jec(cid:308) (cid:338)i(cid:302)i(cid:308) (cid:271)(cid:311)(cid:299) (cid:302)pon(cid:302)o(cid:299)(cid:302)hip page(cid:427) ggeennaaii..oowwaasspp..oorrgg 40
    - **Supporters**
    - **S(cid:744)(cid:739)(cid:739)(cid:738)(cid:741)(cid:743)e(cid:741)(cid:742)** — P(cid:299)(cid:271)jec(cid:308) (cid:302)(cid:311)(cid:296)(cid:296)(cid:271)(cid:299)(cid:308)e(cid:299)(cid:302) (cid:259)e(cid:266)d (cid:308)hei(cid:299) (cid:299)e(cid:302)(cid:271)(cid:311)(cid:299)ce(cid:302) a(cid:266)d e(cid:344)(cid:296)e(cid:299)(cid:308)i(cid:302)e (cid:308)(cid:271) (cid:302)(cid:311)(cid:296)(cid:296)(cid:271)(cid:299)(cid:308) (cid:308)he g(cid:271)a(cid:259)(cid:302) (cid:271)f (cid:308)he (cid:296)(cid:299)(cid:271)jec(cid:308)(cid:427) HADESS P(cid:299)(cid:271)(cid:265)(cid:296)(cid:308)A(cid:299)(cid:265)(cid:271)(cid:299) KLAVAN E(cid:344)abea(cid:265) P(cid:299)eci(cid:353)e M(cid:271)d(cid:311)(cid:302) C(cid:299)ea(cid:308)e AWS I(cid:299)(cid:271)(cid:266)C(cid:271)(cid:299)e Lab(cid:302) S(cid:266)(cid:345)k C(cid:259)(cid:271)(cid:311)d(cid:302)ec(cid:427)ai A(cid:302)(cid:308)(cid:299)a Sec(cid:311)(cid:299)i(cid:308)(cid:345) La(cid:345)e(cid:299)(cid:311)(cid:296) AWARE(cid:377) G(cid:265)bH Me(cid:266)d(cid:427)i(cid:271) iF(cid:271)(cid:271)d Gi(cid:302)ka(cid:299)d Kai(cid:266)(cid:271)(cid:302) BBVA Aig(cid:271)(cid:302) RHITE C(cid:259)(cid:271)(cid:311)d Sec(cid:311)(cid:299)i(cid:308)(cid:345) P(cid:271)dca(cid:302)(cid:308) P(cid:299)ae(cid:308)(cid:271)(cid:299)ia(cid:266) T(cid:299)e(cid:259)(cid:259)i(cid:344) C(cid:271)ba(cid:259)(cid:308) C(cid:271)a(cid:259)(cid:357)(cid:299)e Nigh(cid:308)fa(cid:259)(cid:259) AI Hacke(cid:299)O(cid:266)e IBM Bea(cid:299)e(cid:299) Bi(cid:308)(cid:377)(cid:379) S(cid:308)acka(cid:299)(cid:265)(cid:271)(cid:299) C(cid:271)he(cid:299)e Q(cid:311)i(cid:298) Lake(cid:299)a C(cid:299)eda(cid:259)(cid:427)ai Pa(cid:259)(cid:271)(cid:302)ade P(cid:299)(cid:271)(cid:265)(cid:296)(cid:308) Sec(cid:311)(cid:299)i(cid:308)(cid:345) N(cid:311)Bi(cid:266)a(cid:299)(cid:345) Ba(cid:259)bi(cid:344) SAFE Sec(cid:311)(cid:299)i(cid:308)(cid:345) BeDi(cid:302)(cid:299)(cid:311)(cid:296)(cid:308)i(cid:338)e P(cid:299)ea(cid:265)b(cid:259)e Ne(cid:344)(cid:311)(cid:302) ggeennaaii..oowwaasspp..oorrgg 41

=== ":material-book-open-variant: References (10)"

    - Proof Pudding (CVE-2019-20634) AVID (`moohax` & `monoxgas`)
    - arXiv:2403.06634 Stealing Part of a Production Language Model arXiv
    - **Runaway LLaMA | How Meta's LLaMA NLP model leaked** — Deep Learning Blog
    - I Know What You See:: Arxiv White Paper
    - A Comprehensive Defense Framework Against Model Extraction Attacks: IEEE
    - **Alpaca** — A Strong, Replicable Instruction-Following Model: Stanford Center on Research for Foundation Models (CRFM)
    - **How Watermarking Can Help Mitigate The Potential Risks Of LLMs?** — KD Nuggets
    - Securing AI Model Weights Preventing Theft and Misuse of Frontier Models
    - **Sponge Examples** — Energy-Latency Attacks on Neural Networks: Arxiv White Paper arXiv
    - Sourcegraph Security Incident on API Limits Manipulation and DoS Attack Sourcegraph

## :material-cloud-outline: On Azure and AWS

- **Azure** <span class="tag tag--off">official</span> — [8. Monitoring, Detection, and Forensics](https://learn.microsoft.com/en-us/security/zero-trust/catalog-ai-defense-capabilities/monitoring-detection-forensics) · [9. Resource Governance and Abuse Prevention](https://learn.microsoft.com/en-us/security/zero-trust/catalog-ai-defense-capabilities/resource-governance-abuse-prevention)<br><small>Microsoft Zero Trust AI defense capability families.</small>
- **AWS** <span class="tag tag--off">official</span> — [2.1 Conduct threat modeling](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-security/best-practices-dev-practices.html#best-practices-2-threat-modeling) · [6.1 Use the AWS Security Reference Architecture for AI systems](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-security/best-practices-infrastructure.html#best-practices-6-sec-ref-arch) · [8.1 Implement comprehensive operational observability](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-security/best-practices-incident-response.html#best-practices-8-operational-observability) · [2.7 Balance access control granularity with development efficiency](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-security/best-practices-dev-practices.html#best-practices-2-access-control-granularity) · [6.2 Apply defense-in-depth principles](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-security/best-practices-infrastructure.html#best-practices-6-defense-in-depth) · …<br><small>9 AWS Prescriptive Guidance practices mapped to LLM10:2025.</small>

Official = the vendor's own mapping; editorial = this guide's closest services. See [cloud mappings](../../cloud/index.md).

## :material-file-document-check-outline: OWASP Cheat Sheets

- [AI-Powered Advertising Systems Security](https://cheatsheetseries.owasp.org/cheatsheets/AI-Powered_Advertising_Systems_Security_Cheat_Sheet.html) <small>(cites LLM10)</small>
- [LLM Prompt Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [Secure AI/ML Model Ops](https://cheatsheetseries.owasp.org/cheatsheets/Secure_AI_Model_Ops_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>

## :material-link-variant: Related risks across OWASP lists

:material-map-marker-path: **MITRE ATLAS:** [`AML.T0024`](https://atlas.mitre.org/techniques/AML.T0024) [`AML.T0025`](https://atlas.mitre.org/techniques/AML.T0025) [`AML.T0029`](https://atlas.mitre.org/techniques/AML.T0029) [`AML.T0034`](https://atlas.mitre.org/techniques/AML.T0034)

:material-bug-outline: **CVEs:** [`CVE-2019-20634`](https://nvd.nist.gov/vuln/detail/CVE-2019-20634)

<div class="page-nav" markdown>
[:material-arrow-left: LLM09:2025 Misinformation](llm09.md){ .md-button } [:material-view-grid-outline: All LLM Top 10 (2025)](index.md){ .md-button }
</div>

!!! quote "Source"
    Extracted from **[OWASP Top 10 for LLM Applications 2025](https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/)**, pages 39–45 ([PDF](https://genai.owasp.org/download/43299/#page=39)) — OWASP GenAI Security Project, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Text was extracted automatically; consult the original for figures and tables.
