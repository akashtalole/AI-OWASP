---
title: LLM02:2025 Sensitive Information Disclosure
description: Sensitive information can affect both the LLM and its application context. This includes personal identifiable information (PII), financial details, health records, confidential business data, security credentials, and legal documents.
---

# LLM02:2025 Sensitive Information Disclosure

<div class="risk-hero" style="--accent:#6f42c1">
<div class="risk-hero__rank">#2</div>
<div class="risk-hero__body">
<div class="risk-hero__list">LLM Top 10 (2025)</div>
<p>Sensitive information can affect both the LLM and its application context. This includes personal identifiable information (PII), financial details, health records, confidential business data, security credentials, and legal documents.</p>
<div class="risk-hero__stats"><span class="stat"><b>3</b> examples</span><span class="stat"><b>18</b> mitigations</span><span class="stat"><b>3</b> scenarios</span></div>
</div>
</div>

## :material-text-box-outline: Description

Sensitive information can affect both the LLM and its application context. This includes personal identifiable information (PII), financial details, health records, confidential business data, security credentials, and legal documents. Proprietary models may also have unique training methods and source code considered sensitive, especially in closed or foundation models.

LLMs, especially when embedded in applications, risk exposing sensitive data, proprietary algorithms, or confidential details through their output. This can result in unauthorized data access, privacy violations, and intellectual property breaches. Consumers should be aware of how to interact safely with LLMs. They need to understand the risks of unintentionally providing sensitive data, which may later be disclosed in the model's output.

To reduce this risk, LLM applications should perform adequate data sanitization to prevent user data from entering the training model. Application owners should also provide clear Terms of Use policies, allowing users to opt out of having their data included in the training model. Adding restrictions within the system prompt about data types that the LLM should return can provide mitigation against sensitive information disclosure. However, such restrictions may not always be honored and could be bypassed via prompt injection or other methods.

## :material-view-dashboard-outline: Breakdown

=== ":material-alert-outline: Examples (3)"

    1. **PII Leakage** — Personal identifiable information (PII) may be disclosed during interactions with the LLM.
    2. **Proprietary Algorithm Exposure** — Poorly configured model outputs can reveal proprietary algorithms or data. Revealing training data can expose models to inversion attacks, where attackers extract sensitive information or reconstruct inputs. For instance, as demonstrated in the 'Proof Pudding' attack (CVE-2019-20634), disclosed training data facilitated model extraction and inversion, allowing attackers to circumvent security controls in machine learning algorithms and bypass email filters.
    3. **Sensitive Business Data Disclosure** — Generated responses might inadvertently include confidential business information.

=== ":material-shield-check-outline: Mitigations (18)"

    1. **Sanitization:**
    2. **Integrate Data Sanitization Techniques** — Implement data sanitization to prevent user data from entering the training model. This includes scrubbing or masking sensitive content before it is used in training.
    3. **Robust Input Validation** — Apply strict input validation methods to detect and filter out potentially harmful or sensitive data inputs, ensuring they do not compromise the model.
    4. **Access Controls:**
    5. **Enforce Strict Access Controls** — Limit access to sensitive data based on the principle of least privilege. Only grant access to data that is necessary for the specific user or process.
    6. **Restrict Data Sources** — Limit model access to external data sources, and ensure runtime data orchestration is securely managed to avoid unintended data leakage.
    7. **Federated Learning and Privacy Techniques:**
    8. **Utilize Federated Learning** — Train models using decentralized data stored across multiple servers or devices. This approach minimizes the need for centralized data collection and reduces exposure risks.
    9. **Incorporate Differential Privacy** — Apply techniques that add noise to the data or outputs, making it difficult for attackers to reverse-engineer individual data points.
    10. **User Education and Transparency:**
    11. **Educate Users on Safe LLM Usage** — Provide guidance on avoiding the input of sensitive information. Offer training on best practices for interacting with LLMs securely.
    12. **Ensure Transparency in Data Usage** — Maintain clear policies about data retention, usage, and deletion. Allow users to opt out of having their data included in training processes.
    13. **Secure System Configuration:**
    14. **Conceal System Preamble** — Limit the ability for users to override or access the system's initial settings, reducing the risk of exposure to internal configurations.
    15. **Reference Security Misconfiguration Best Practices** — Follow guidelines like "OWASP API8:2023 Security Misconfiguration" to prevent leaking sensitive information through error messages or configuration details. (Ref. link:OWASP API8:2023 Security Misconfiguration)
    16. **Advanced Techniques:**
    17. **Homomorphic Encryption** — Use homomorphic encryption to enable secure data analysis and privacy-preserving machine learning. This ensures data remains confidential while being processed by the model.
    18. **Tokenization and Redaction** — Implement tokenization to preprocess and sanitize sensitive information. Techniques like pattern matching can detect and redact confidential content before processing.

=== ":material-sword-cross: Scenarios (3)"

    ??? example "Scenario #1"
        Unintentional Data Exposure A user receives a response containing another user's personal data due to inadequate data sanitization.

    ??? example "Scenario #2"
        Targeted Prompt Injection An attacker bypasses input filters to extract sensitive information.

    ??? example "Scenario #3"
        Data Leak via Training Data Negligent data inclusion in training leads to sensitive information disclosure.

=== ":material-sitemap-outline: Frameworks (3)"

    Refer to this section for comprehensive information, scenarios strategies relating to infrastructure deployment, applied environment controls and other best practices.

    - AML.T0024.000 - Infer Training Data Membership MITRE ATLAS
    - AML.T0024.001 - Invert ML Model MITRE ATLAS
    - AML.T0024.002 - Extract ML Model MITRE ATLAS

=== ":material-book-open-variant: References (5)"

    - **Lessons learned from ChatGPT's Samsung leak** — Cybernews
    - **AI data leak crisis** — New tool prevents company secrets from being fed to ChatGPT: Fox Business
    - ChatGPT Spit Out Sensitive Data When Told to Repeat 'Poem' Forever: Wired
    - **Using Differential Privacy to Build Secure Models** — Neptune Blog
    - Proof Pudding (CVE-2019-20634) AVID (`moohax` & `monoxgas`)

## :material-cloud-outline: On Azure and AWS

- **Azure** <span class="tag tag--off">official</span> — [7. Output Safety and Downstream Handling](https://learn.microsoft.com/en-us/security/zero-trust/catalog-ai-defense-capabilities/output-safety-downstream-handling) · [8. Monitoring, Detection, and Forensics](https://learn.microsoft.com/en-us/security/zero-trust/catalog-ai-defense-capabilities/monitoring-detection-forensics)<br><small>Microsoft Zero Trust AI defense capability families.</small>
- **AWS** <span class="tag tag--off">official</span> — [1.3 Implement shared memory management](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-security/best-practices-system-design.html#best-practices-1-shared-memory) · [2.1 Conduct threat modeling](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-security/best-practices-dev-practices.html#best-practices-2-threat-modeling) · [2.3 Implement adaptive authentication](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-security/best-practices-dev-practices.html#best-practices-2-adaptive-authentication) · [4.2 Deploy Amazon Bedrock Guardrails](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-security/best-practices-input-validation.html#best-practices-4-bedrock-filters) · [5.1 Implement pipelines for fine-tuning data](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-security/best-practices-data.html#best-practices-5-data-pipelines) · …<br><small>17 AWS Prescriptive Guidance practices mapped to LLM02:2025.</small>

Official = the vendor's own mapping; editorial = this guide's closest services. See [cloud mappings](../../cloud/index.md).

## :material-file-document-check-outline: OWASP Cheat Sheets

- [MCP (Model Context Protocol) Security](https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html) <small>(cites LLM02)</small>
- [AI-Powered Advertising Systems Security](https://cheatsheetseries.owasp.org/cheatsheets/AI-Powered_Advertising_Systems_Security_Cheat_Sheet.html) <small>(cites LLM02)</small>
- [LLM Prompt Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [Retrieval-Augmented Generation (RAG) Security](https://cheatsheetseries.owasp.org/cheatsheets/RAG_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [Secure AI/ML Model Ops](https://cheatsheetseries.owasp.org/cheatsheets/Secure_AI_Model_Ops_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>

## :material-link-variant: Related risks across OWASP lists

:material-map-marker-path: **MITRE ATLAS:** [`AML.T0024.000`](https://atlas.mitre.org/techniques/AML.T0024.000) [`AML.T0024.001`](https://atlas.mitre.org/techniques/AML.T0024.001) [`AML.T0024.002`](https://atlas.mitre.org/techniques/AML.T0024.002)

:material-bug-outline: **CVEs:** [`CVE-2019-20634`](https://nvd.nist.gov/vuln/detail/CVE-2019-20634)

<div class="page-nav" markdown>
[:material-arrow-left: LLM01:2025 Prompt Injection](llm01.md){ .md-button } [:material-view-grid-outline: All LLM Top 10 (2025)](index.md){ .md-button } [LLM03:2025 Supply Chain :material-arrow-right:](llm03.md){ .md-button }
</div>

!!! quote "Source"
    Extracted from **[OWASP Top 10 for LLM Applications 2025](https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/)**, pages 11–14 ([PDF](https://genai.owasp.org/download/43299/#page=11)) — OWASP GenAI Security Project, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Text was extracted automatically; consult the original for figures and tables.
