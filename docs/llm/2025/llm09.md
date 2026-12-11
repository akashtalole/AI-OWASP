---
title: LLM09:2025 Misinformation
description: Misinformation from LLMs poses a core vulnerability for applications relying on these models. Misinformation occurs when LLMs produce false or misleading information that appears credible. This vulnerability can lead to security breaches, reputational damage, and legal liability.
---

# LLM09:2025 Misinformation

<div class="risk-hero" style="--accent:#6f42c1">
<div class="risk-hero__rank">#9</div>
<div class="risk-hero__body">
<div class="risk-hero__list">LLM Top 10 (2025)</div>
<p>Misinformation from LLMs poses a core vulnerability for applications relying on these models. Misinformation occurs when LLMs produce false or misleading information that appears credible. This vulnerability can lead to security breaches, reputational damage, and legal liability.</p>
<div class="risk-hero__stats"><span class="stat"><b>4</b> examples</span><span class="stat"><b>8</b> mitigations</span><span class="stat"><b>2</b> scenarios</span></div>
</div>
</div>

## :material-text-box-outline: Description

Misinformation from LLMs poses a core vulnerability for applications relying on these models. Misinformation occurs when LLMs produce false or misleading information that appears credible. This vulnerability can lead to security breaches, reputational damage, and legal liability.

One of the major causes of misinformation is hallucination—when the LLM generates content that seems accurate but is fabricated. Hallucinations occur when LLMs fill gaps in their training data using statistical patterns, without truly understanding the content. As a result, the model may produce answers that sound correct but are completely unfounded. While hallucinations are a major source of misinformation, they are not the only cause; biases introduced by the training data and incomplete information can also contribute.

A related issue is overreliance. Overreliance occurs when users place excessive trust in LLM-generated content, failing to verify its accuracy. This overreliance exacerbates the impact of misinformation, as users may integrate incorrect data into critical decisions or processes without adequate scrutiny.

## :material-view-dashboard-outline: Breakdown

=== ":material-alert-outline: Examples (4)"

    1. **Factual Inaccuracies** — The model produces incorrect statements, leading users to make decisions based on false information. For example, Air Canada's chatbot provided misinformation to travelers, leading to operational disruptions and legal complications. The airline was successfully sued as a result. (Ref. link: BBC)
    2. **Unsupported Claims** — The model generates baseless assertions, which can be especially harmful in sensitive contexts such as healthcare or legal proceedings. For example, ChatGPT fabricated fake legal cases, leading to significant issues in court. (Ref. link: LegalDive)
    3. **Misrepresentation of Expertise** — The model gives the illusion of understanding complex topics, misleading users regarding its level of expertise. For example, chatbots have been found to misrepresent the complexity of health-related issues, suggesting uncertainty where there is none, which misled users into believing that unsupported treatments were still under debate. (Ref. link: KFF)
    4. **Unsafe Code Generation** — The model suggests insecure or non-existent code libraries, which can introduce vulnerabilities when integrated into software systems. For example, LLMs propose using insecure third-party libraries, which, if trusted without verification, leads to security risks. (Ref. link: Lasso)

=== ":material-shield-check-outline: Mitigations (8)"

    1. **Retrieval-Augmented Generation (RAG)** — Use Retrieval-Augmented Generation to enhance the reliability of model outputs by retrieving relevant and verified information from trusted external databases during response generation. This helps mitigate the risk of hallucinations and misinformation.
    2. **Model Fine-Tuning** — Enhance the model with fine-tuning or embeddings to improve output quality. Techniques such as parameter-efficient tuning (PET) and chain-of-thought prompting can help reduce the incidence of misinformation.
    3. **Cross-Verification and Human Oversight** — Encourage users to cross-check LLM outputs with trusted external sources to ensure the accuracy of the information. Implement human oversight and fact-checking processes, especially for critical or sensitive information. Ensure that human reviewers are properly trained to avoid overreliance on AI-generated content.
    4. **Automatic Validation Mechanisms** — Implement tools and processes to automatically validate key outputs, especially output from high-stakes environments.
    5. **Risk Communication** — Identify the risks and possible harms associated with LLM-generated content, then clearly communicate these risks and limitations to users, including the potential for misinformation.
    6. **Secure Coding Practices** — Establish secure coding practices to prevent the integration of vulnerabilities due to incorrect code suggestions.
    7. **User Interface Design** — Design APIs and user interfaces that encourage responsible use of LLMs, such as integrating content filters, clearly labeling AI-generated content and informing users on limitations of reliability and accuracy. Be specific about the intended field of use limitations.
    8. **Training and Education** — Provide comprehensive training for users on the limitations of LLMs, the importance of independent verification of generated content, and the need for critical thinking. In specific contexts, offer domain-specific training to ensure users can effectively evaluate LLM outputs within their field of expertise.

=== ":material-sword-cross: Scenarios (2)"

    ??? example "Scenario #1"
        Attackers experiment with popular coding assistants to find commonly hallucinated package names. Once they identify these frequently suggested but nonexistent libraries, they publish malicious packages with those names to widely used repositories. Developers, relying on the coding assistant's suggestions, unknowingly integrate these poised packages into their software. As a result, the attackers gain unauthorized access, inject malicious code, or establish backdoors, leading to significant security breaches and compromising user data.

    ??? example "Scenario #2"
        A company provides a chatbot for medical diagnosis without ensuring sufficient accuracy. The chatbot provides poor information, leading to harmful consequences for patients. As a result, the company is successfully sued for damages. In this case, the safety and security breakdown did not require a malicious attacker but instead arose from the insufficient oversight and reliability of the LLM system. In this scenario, there is no need for an active attacker for the company to be at risk of reputational and financial damage.

=== ":material-sitemap-outline: Frameworks (1)"

    Refer to this section for comprehensive information, scenarios strategies relating to infrastructure deployment, applied environment controls and other best practices.

    - AML.T0048.002 - Societal Harm MITRE ATLAS

=== ":material-book-open-variant: References (11)"

    - **AI Chatbots as Health Information Sources** — Misrepresentation of Expertise: KFF
    - **Air Canada Chatbot Misinformation** — What Travellers Should Know: BBC
    - **ChatGPT Fake Legal Cases** — Generative AI Hallucinations: LegalDive
    - **Understanding LLM Hallucinations** — Towards Data Science
    - **How Should Companies Communicate the Risks of Large Language Models to Users?** — Techpolicy
    - A news site used AI to write articles. It was a journalistic disaster: Washington Post
    - **Diving Deeper into AI Package Hallucinations** — Lasso Security
    - How Secure is Code Generated by ChatGPT?: Arvix
    - **How to Reduce the Hallucinations from Large Language Models** — The New Stack
    - **Practical Steps to Reduce Hallucination** — Victor Debia
    - **A Framework for Exploring the Consequences of AI-Mediated Enterprise Knowledge** — Microsoft

## :material-cloud-outline: On Azure and AWS

- **Azure** <span class="tag tag--off">official</span> — [1. Govern, Assure, and Respond](https://learn.microsoft.com/en-us/security/zero-trust/catalog-ai-defense-capabilities/govern-assure-respond) · [5. Model Hardening and Alignment](https://learn.microsoft.com/en-us/security/zero-trust/catalog-ai-defense-capabilities/model-hardening-alignment)<br><small>Microsoft Zero Trust AI defense capability families.</small>
- **AWS** <span class="tag tag--off">official</span> — [1.1 Use deterministic execution logic unless AI is needed](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-security/best-practices-system-design.html#best-practices-1-deterministic-execution-logic) · [2.1 Conduct threat modeling](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-security/best-practices-dev-practices.html#best-practices-2-threat-modeling) · [3.1 Conduct model system card reviews](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-security/best-practices-eval-suites.html#best-practices-3-model-card-reviews) · [6.1 Use the AWS Security Reference Architecture for AI systems](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-security/best-practices-infrastructure.html#best-practices-6-sec-ref-arch) · [8.1 Implement comprehensive operational observability](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-security/best-practices-incident-response.html#best-practices-8-operational-observability) · …<br><small>10 AWS Prescriptive Guidance practices mapped to LLM09:2025.</small>

Official = the vendor's own mapping; editorial = this guide's closest services. See [cloud mappings](../../cloud/index.md).

## :material-file-document-check-outline: OWASP Cheat Sheets

- [AI Agent Security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [LLM Prompt Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [Secure AI/ML Model Ops](https://cheatsheetseries.owasp.org/cheatsheets/Secure_AI_Model_Ops_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [AML and Sanctions Compliance for AI Agent Payments](https://cheatsheetseries.owasp.org/cheatsheets/AML_Sanctions_AI_Agent_Payments_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [AI-Powered Advertising Systems Security](https://cheatsheetseries.owasp.org/cheatsheets/AI-Powered_Advertising_Systems_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>

## :material-link-variant: Related risks across OWASP lists

:material-map-marker-path: **MITRE ATLAS:** [`AML.T0048.002`](https://atlas.mitre.org/techniques/AML.T0048.002)

<div class="page-nav" markdown>
[:material-arrow-left: LLM08:2025 Vector and Embedding Weaknesses](llm08.md){ .md-button } [:material-view-grid-outline: All LLM Top 10 (2025)](index.md){ .md-button } [LLM10:2025 Unbounded Consumption :material-arrow-right:](llm10.md){ .md-button }
</div>

!!! quote "Source"
    Extracted from **[OWASP Top 10 for LLM Applications 2025](https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/)**, pages 36–38 ([PDF](https://genai.owasp.org/download/43299/#page=36)) — OWASP GenAI Security Project, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Text was extracted automatically; consult the original for figures and tables.
