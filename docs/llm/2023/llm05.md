---
title: LLM05:2023 Supply Chain Vulnerabilities
description: The supply chain in LLMs can be vulnerable, impacting the integrity of training data, ML models, and deployment platforms. These vulnerabilities can lead to biased outcomes, security breaches, or even complete system failures.
---

# LLM05:2023 Supply Chain Vulnerabilities

<div class="risk-hero" style="--accent:#6f42c1">
<div class="risk-hero__rank">#5</div>
<div class="risk-hero__body">
<div class="risk-hero__list">LLM Top 10 (2023/24)</div>
<p>The supply chain in LLMs can be vulnerable, impacting the integrity of training data, ML models, and deployment platforms. These vulnerabilities can lead to biased outcomes, security breaches, or even complete system failures.</p>
<div class="risk-hero__stats"><span class="stat"><b>5</b> examples</span><span class="stat"><b>9</b> mitigations</span><span class="stat"><b>6</b> scenarios</span></div>
</div>
</div>

## :material-text-box-outline: Description

The supply chain in LLMs can be vulnerable, impacting the integrity of training data, ML models, and deployment platforms. These vulnerabilities can lead to biased outcomes, security breaches, or even complete system failures. Traditionally, vulnerabilities are focused on software components, but Machine Learning extends this with the pre-trained models and training data supplied by third parties susceptible to tampering and poisoning attacks.

Finally, LLM Plugin extensions can bring their own vulnerabilities. These are described in [LLM07](llm07.md "Insecure Plugin Design") - Insecure Plugin Design, which covers writing LLM Plugins and provides helpful information to evaluate third-party plugins.

## :material-view-dashboard-outline: Breakdown

=== ":material-alert-outline: Examples (5)"

    1. Traditional third-party package vulnerabilities, including outdated or deprecated components
    2. Using a vulnerable pre-trained model for fine-tuning
    3. Use of poisoned crowd-sourced data for training
    4. Using outdated or deprecated models that are no longer maintained leads to security issues
    5. Unclear T&Cs and data privacy policies of the model operators lead to the application's sensitive data being used for model training and subsequent sensitive information exposure. This may also apply to risks from using copyrighted material by the model supplier.

=== ":material-shield-check-outline: Mitigations (9)"

    1. Carefully vet data sources and suppliers, including T&Cs and their privacy policies, only using trusted suppliers. Ensure adequate and independently audited security is in place and that model operator policies align with your data protection policies, i.e., your data is not used for training their models; similarly, seek assurances and legal mitigations against using copyrighted material from model maintainers
    2. Only use reputable plugins and ensure they have been tested for your application requirements. LLM-Insecure Plugin Design provides information on the LLM-aspects of Insecure Plugin design you should test against to mitigate risks from using third-party plugins.
    3. Understand and apply the mitigations found in the OWASP Top Ten's A06:2021 – Vulnerable and Outdated Components. This includes vulnerability scanning, management, and patching components. For development environments with access to sensitive data, apply these controls in those environments, too
    4. Maintain an up-to-date inventory of components using a Software Bill of Materials (SBOM) to ensure you have an up-to-date, accurate, and signed inventory, preventing tampering with deployed packages. SBOMs can be used to detect and alert for new, zero-date vulnerabilities quickly
    5. At the time of writing, SBOMs do not cover models, their artifacts, and datasets. If your LLM application uses its own model, you should use MLOps best practices and platforms offering secure model repositories with data, model, and experiment tracking
    6. You should also use model and code signing when using external models and suppliers
    7. Anomaly detection and adversarial robustness tests on supplied models and data can help detect tampering and poisoning as discussed in Training Data Poisoning; ideally, this should be part of MLOps pipelines; however, these are emerging techniques and may be easier to implement as part of red teaming exercises
    8. Implement sufficient monitoring to cover component and environment vulnerabilities scanning, use of unauthorized plugins, and out-of-date components, including the model and its artifacts
    9. Implement a patching policy to mitigate vulnerable or outdated components. Ensure the application relies on a maintained version of APIs and the underlying model Regularly review and audit supplier Security and Access, ensuring no changes in their security posture or T&Cs.

=== ":material-sword-cross: Scenarios (6)"

    ??? example "Scenario #1"
        An attacker exploits a vulnerable Python library to compromise a system. This happened in the first Open AI data breach

    ??? example "Scenario #2"
        An attacker provides an LLM plugin to search for flights, generating fake links that lead to scamming users

    ??? example "Scenario #3"
        An attacker exploits the PyPi package registry to trick model developers into downloading a compromised package and exfiltrating data or escalating privilege in a model development environment. This was an actual attack

    ??? example "Scenario #4"
        An attacker poisons a publicly available pre-trained model specializing in economic analysis and social research to create a back door that generates misinformation and fake news. They deploy it on a model marketplace (e.g., Hugging Face) for victims to use

    ??? example "Scenario #5"
        An attacker poisons publicly available datasets to help create a back door when fine-tuning models. The back door subtly favors certain companies in different markets A compromised employee of a supplier (outsourcing developer, hosting company, etc.) exfiltrates data, model, or code stealing IP.

    ??? example "Scenario #6"
        An LLM operator changes its T&Cs and Privacy Policy to require an explicit opt out from using application data for model training, leading to the memorization of sensitive data.

=== ":material-book-open-variant: References (10)"

    - **ChatGPT Data Breach Confirmed as Security Firm Warns of Vulnerable Component Exploitation** — Security Wee
    - Plugin review process: OpenA
    - Compromised PyTorch-nightly dependency chain: PyTorc
    - **PoisonGPT** — How we hid a lobotomized LLMs on Hugging Face to spread fake news: Mithril Securit
    - **Army looking at the possibility of 'AI BOMs** — Defense Scoo
    - **Failure Modes in Machine Learning** — Microsof
    - ML Supply Chain Compromise: MITR
    - **Transferability in Machine Learning** — from Phenomena to Black-Box Attacks using Adversarial Samples: Cornell Universit
    - **BadNets** — Identifying Vulnerabilities in the Machine Learning Model Supply Chain: Cornell Universit
    - VirusTotal Poisoning: MITRE

## :material-file-document-check-outline: OWASP Cheat Sheets

- [LLM Prompt Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [Secure AI/ML Model Ops](https://cheatsheetseries.owasp.org/cheatsheets/Secure_AI_Model_Ops_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [Secure Coding with AI](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [AI-Powered Advertising Systems Security](https://cheatsheetseries.owasp.org/cheatsheets/AI-Powered_Advertising_Systems_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>

## :material-link-variant: Related risks across OWASP lists

[LLM07:2023 · Insecure Plugin Design](llm07.md){ .chip .chip--llm }

<div class="page-nav" markdown>
[:material-arrow-left: LLM04:2023 Model Denial of Service](llm04.md){ .md-button } [:material-view-grid-outline: All LLM Top 10 (2023/24)](index.md){ .md-button } [LLM06:2023 Sensitive Information Disclosure :material-arrow-right:](llm06.md){ .md-button }
</div>

!!! quote "Source"
    Extracted from **[OWASP Top 10 for LLM Applications v1.1 (2023/24)](https://genai.owasp.org/llm-top-10-2023-24/)**, pages 17–19 ([PDF](https://owasp.org/www-project-top-10-for-large-language-model-applications/assets/PDF/OWASP-Top-10-for-LLMs-2023-v1_1.pdf#page=17)) — OWASP GenAI Security Project, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Text was extracted automatically; consult the original for figures and tables.
