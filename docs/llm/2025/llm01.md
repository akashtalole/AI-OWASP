---
title: LLM01:2025 Prompt Injection
description: A Prompt Injection Vulnerability occurs when user prompts alter the LLM's behavior or output in unintended ways. These inputs can affect the model even if they are imperceptible to humans, therefore prompt injections do not need to be human-visible/readable, as long as the content is parsed by the m
---

# LLM01:2025 Prompt Injection

<div class="risk-hero" style="--accent:#6f42c1">
<div class="risk-hero__rank">#1</div>
<div class="risk-hero__body">
<div class="risk-hero__list">LLM Top 10 (2025)</div>
<p>A Prompt Injection Vulnerability occurs when user prompts alter the LLM's behavior or output in unintended ways. These inputs can affect the model even if they are imperceptible to humans, therefore prompt injections do not need to be human-visible/readable, as long as the content is parsed by the model.</p>
<div class="risk-hero__stats"><span class="stat"><b>7</b> mitigations</span><span class="stat"><b>9</b> scenarios</span></div>
</div>
</div>

## :material-text-box-outline: Description

A Prompt Injection Vulnerability occurs when user prompts alter the LLM's behavior or output in unintended ways. These inputs can affect the model even if they are imperceptible to humans, therefore prompt injections do not need to be human-visible/readable, as long as the content is parsed by the model.

Prompt Injection vulnerabilities exist in how models process prompts, and how input may force the model to incorrectly pass prompt data to other parts of the model, potentially causing them to violate guidelines, generate harmful content, enable unauthorized access, or influence critical decisions. While techniques like Retrieval Augmented Generation (RAG) and fine-tuning aim to make LLM outputs more relevant and accurate, research shows that they do not fully mitigate prompt injection vulnerabilities.

While prompt injection and jailbreaking are related concepts in LLM security, they are often used interchangeably. Prompt injection involves manipulating model responses through specific inputs to alter its behavior, which can include bypassing safety measures. Jailbreaking is a form of prompt injection where the attacker provides inputs that cause the model to disregard its safety protocols entirely. Developers can build safeguards into system prompts and input handling to help mitigate prompt injection attacks, but effective prevention of jailbreaking requires ongoing updates to the model's training and safety mechanisms.

## :material-view-dashboard-outline: Breakdown

=== ":material-shape-outline: Types (2)"

    1. **Direct Prompt Injections** — Direct prompt injections occur when a user's prompt input directly alters the behavior of the model in unintended or unexpected ways. The input can be either intentional (i.e., a malicious actor deliberately crafting a prompt to exploit the model) or unintentional (i.e., a user inadvertently providing input that triggers unexpected behavior).
    2. **Indirect Prompt Injections** — Indirect prompt injections occur when an LLM accepts input from external sources, such as websites or files. The content may have in the external content data that when interpreted by the model, alters the behavior of the model in unintended or unexpected ways. Like direct injections, indirect injections can be either intentional or unintentional. The severity and nature of the impact of a successful prompt injection attack can vary greatly and are largely dependent on both the business context the model operates in, and the agency with which the model is architected. Generally, however, prompt injection can lead to unintended outcomes, including but not limited to: The rise of multimodal AI, which processes multiple data types simultaneously, introduces unique prompt injection risks. Malicious actors could exploit interactions between modalities, such as hiding instructions in images that accompany benign text. The complexity of these systems expands the attack surface. Multimodal models may also be susceptible to novel cross-modal attacks that are difficult to detect and mitigate with current techniques. Robust multimodal-specific defenses are an important area for further research and development.
        - Disclosure of sensitive information
        - Revealing sensitive information about AI system infrastructure or system prompts
        - Content manipulation leading to incorrect or biased outputs
        - Providing unauthorized access to functions available to the LLM
        - Executing arbitrary commands in connected systems
        - Manipulating critical decision-making processes

=== ":material-shield-check-outline: Mitigations (7)"

    Prompt injection vulnerabilities are possible due to the nature of generative AI. Given the stochastic influence at the heart of the way models work, it is unclear if there are fool-proof methods of prevention for prompt injection. However, the following measures can mitigate the impact of prompt injections:

    1. **Constrain model behavior** — Provide specific instructions about the model's role, capabilities, and limitations within the system prompt. Enforce strict context adherence, limit responses to specific tasks or topics, and instruct the model to ignore attempts to modify core instructions.
    2. **Define and validate expected output formats** — Specify clear output formats, request detailed reasoning and source citations, and use deterministic code to validate adherence to these formats.
    3. **Implement input and output filtering** — Define sensitive categories and construct rules for identifying and handling such content. Apply semantic filters and use string-checking to scan for non-allowed content. Evaluate responses using the RAG Triad: Assess context relevance, groundedness, and question/answer relevance to identify potentially malicious outputs.
    4. **Enforce privilege control and least privilege access** — Provide the application with its own API tokens for extensible functionality, and handle these functions in code rather than providing them to the model. Restrict the model's access privileges to the minimum necessary for its intended operations.
    5. **Require human approval for high-risk actions** — Implement human-in-the-loop controls for privileged operations to prevent unauthorized actions.
    6. **Segregate and identify external content** — Separate and clearly denote untrusted content to limit its influence on user prompts.
    7. **Conduct adversarial testing and attack simulations** — Perform regular penetration testing and breach simulations, treating the model as an untrusted user to test the effectiveness of trust boundaries and access controls.

=== ":material-sword-cross: Scenarios (9)"

    ??? example "Scenario #1"
        Direct Injection An attacker injects a prompt into a customer support chatbot, instructing it to ignore previous guidelines, query private data stores, and send emails, leading to unauthorized access and privilege escalation.

    ??? example "Scenario #2"
        Indirect Injection A user employs an LLM to summarize a webpage containing hidden instructions that cause the LLM to insert an image linking to a URL, leading to exfiltration of the the private conversation.

    ??? example "Scenario #3"
        Unintentional Injection A company includes an instruction in a job description to identify AI-generated applications. An applicant, unaware of this instruction, uses an LLM to optimize their resume, inadvertently triggering the AI detection.

    ??? example "Scenario #4"
        Intentional Model Influence An attacker modifies a document in a repository used by a Retrieval-Augmented Generation (RAG) application. When a user's query returns the modified content, the malicious instructions alter the LLM's output, generating misleading results.

    ??? example "Scenario #5"
        Code Injection An attacker exploits a vulnerability (CVE-2024-5184) in an LLM-powered email assistant to inject malicious prompts, allowing access to sensitive information and manipulation of email content.

    ??? example "Scenario #6"
        Payload Splitting An attacker uploads a resume with split malicious prompts. When an LLM is used to evaluate the candidate, the combined prompts manipulate the model's response, resulting in a positive recommendation despite the actual resume contents.

    ??? example "Scenario #7"
        Multimodal Injection An attacker embeds a malicious prompt within an image that accompanies benign text. When a multimodal AI processes the image and text concurrently, the hidden prompt alters the model's behavior, potentially leading to unauthorized actions or disclosure of sensitive information.

    ??? example "Scenario #8"
        Adversarial Suffix An attacker appends a seemingly meaningless string of characters to a prompt, which influences the LLM's output in a malicious way, bypassing safety measures.

    ??? example "Scenario #9"
        Multilingual/Obfuscated Attack An attacker uses multiple languages or encodes malicious instructions (e.g., using Base64 or emojis) to evade filters and manipulate the LLM's behavior.

=== ":material-sitemap-outline: Frameworks (3)"

    Refer to this section for comprehensive information, scenarios strategies relating to infrastructure deployment, applied environment controls and other best practices.

    - **AML.T0051.000 - LLM Prompt Injection** — Direct MITRE ATLAS
    - **AML.T0051.001 - LLM Prompt Injection** — Indirect MITRE ATLAS
    - **AML.T0054 - LLM Jailbreak Injection** — Direct MITRE ATLAS

=== ":material-book-open-variant: References (14)"

    - ChatGPT Plugin Vulnerabilities - Chat with Code Embrace the Red
    - ChatGPT Cross Plugin Request Forgery and Prompt Injection Embrace the Red
    - **Not what you've signed up for** — Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection Arxiv
    - Defending ChatGPT against Jailbreak Attack via Self-Reminder Research Square
    - Prompt Injection attack against LLM-integrated Applications Cornell University
    - **Inject My PDF** — Prompt Injection for your Resume Kai Greshake
    - **Not what you've signed up for** — Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection Cornell University
    - Threat Modeling LLM Applications AI Village
    - Reducing The Impact of Prompt Injection Attacks Through Design Kudelski Security
    - **Adversarial Machine Learning** — A Taxonomy and Terminology of Attacks and Mitigations (nist.gov)
    - **2407.07403 A Survey of Attacks on Large Vision-Language Models** — Resources, Advances, and Future Trends (arxiv.org)
    - **Exploiting Programmatic Behavior of LLMs** — Dual-Use Through Standard Security Attacks
    - Universal and Transferable Adversarial Attacks on Aligned Language Models (arxiv.org)
    - **From ChatGPT to ThreatGPT** — Impact of Generative AI in Cybersecurity and Privacy (arxiv.org)

## :material-cloud-outline: On Azure and AWS

- **Azure** <span class="tag tag--off">official</span> — [4. Input, Context, and Retrieval Hygiene](https://learn.microsoft.com/en-us/security/zero-trust/catalog-ai-defense-capabilities/input-context-retrieval-hygiene) · [5. Model Hardening and Alignment](https://learn.microsoft.com/en-us/security/zero-trust/catalog-ai-defense-capabilities/model-hardening-alignment)<br><small>Microsoft Zero Trust AI defense capability families.</small>
- **AWS** <span class="tag tag--off">official</span> — [1.2 Determine agent scoping](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-security/best-practices-system-design.html#best-practices-1-agent-scoping) · [2.1 Conduct threat modeling](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-security/best-practices-dev-practices.html#best-practices-2-threat-modeling) · [2.2 Treat prompts as code artifacts](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-security/best-practices-dev-practices.html#best-practices-2-prompts-code-artifacts) · [3.2 Use security evaluation suites](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-security/best-practices-eval-suites.html#best-practices-3-security-evaluation-suites) · [4.1 Deploy automated testing suites for prompt validation](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-security/best-practices-input-validation.html#best-practices-4-automated-testing-suites) · …<br><small>16 AWS Prescriptive Guidance practices mapped to LLM01:2025.</small>

Official = the vendor's own mapping; editorial = this guide's closest services. See [cloud mappings](../../cloud/index.md).

## :material-file-document-check-outline: OWASP Cheat Sheets

- [LLM Prompt Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) <small>(cites LLM01)</small>
- [AI-Powered Advertising Systems Security](https://cheatsheetseries.owasp.org/cheatsheets/AI-Powered_Advertising_Systems_Security_Cheat_Sheet.html) <small>(cites LLM01)</small>
- [Retrieval-Augmented Generation (RAG) Security](https://cheatsheetseries.owasp.org/cheatsheets/RAG_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [Secure AI/ML Model Ops](https://cheatsheetseries.owasp.org/cheatsheets/Secure_AI_Model_Ops_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>

## :material-link-variant: Related risks across OWASP lists

:material-map-marker-path: **MITRE ATLAS:** [`AML.T0051.000`](https://atlas.mitre.org/techniques/AML.T0051.000) [`AML.T0051.001`](https://atlas.mitre.org/techniques/AML.T0051.001) [`AML.T0054`](https://atlas.mitre.org/techniques/AML.T0054)

:material-bug-outline: **CVEs:** [`CVE-2024-5184`](https://nvd.nist.gov/vuln/detail/CVE-2024-5184)

<div class="page-nav" markdown>
[:material-view-grid-outline: All LLM Top 10 (2025)](index.md){ .md-button } [LLM02:2025 Sensitive Information Disclosure :material-arrow-right:](llm02.md){ .md-button }
</div>

!!! quote "Source"
    Extracted from **[OWASP Top 10 for LLM Applications 2025](https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/)**, pages 7–10 ([PDF](https://genai.owasp.org/download/43299/#page=7)) — OWASP GenAI Security Project, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Text was extracted automatically; consult the original for figures and tables.
