---
title: LLM07:2023 Insecure Plugin Design
description: LLM plugins are extensions that, when enabled, are called automatically by the model during user interactions. The model integration platform drives them, and the application may have no control over the execution, especially when the model is hosted by another party.
---

# LLM07:2023 Insecure Plugin Design

<div class="risk-hero" style="--accent:#6f42c1">
<div class="risk-hero__rank">#7</div>
<div class="risk-hero__body">
<div class="risk-hero__list">LLM Top 10 (2023/24)</div>
<p>LLM plugins are extensions that, when enabled, are called automatically by the model during user interactions. The model integration platform drives them, and the application may have no control over the execution, especially when the model is hosted by another party.</p>
<div class="risk-hero__stats"><span class="stat"><b>3</b> examples</span><span class="stat"><b>6</b> mitigations</span><span class="stat"><b>4</b> scenarios</span></div>
</div>
</div>

## :material-text-box-outline: Description

LLM plugins are extensions that, when enabled, are called automatically by the model during user interactions. The model integration platform drives them, and the application may have no control over the execution, especially when the model is hosted by another party. Furthermore, plugins are likely to implement free-text inputs from the model with no validation or type-checking to deal with context-size limitations. This allows a potential attacker to construct a malicious request to the plugin, which could result in a wide range of undesired behaviors, up to and including remote code execution.

The harm of malicious inputs often depends on insufficient access controls and the failure to track authorization across plugins. Inadequate access control allows a plugin to blindly trust other plugins and assume that the end user provided the inputs. Such inadequate access control can enable malicious inputs to have harmful consequences ranging from data exfiltration, remote code execution, and privilege escalation.

This item focuses on creating LLM plugins rather than third-party plugins, which LLM-Supply-Chain-Vulnerabilities cover.

## :material-view-dashboard-outline: Breakdown

=== ":material-alert-outline: Examples (3)"

    1. A plugin accepts all parameters in a single text field instead of distinct input parameters
    2. A plugin accepts configuration strings instead of parameters that can override entire configuration settings
    3. A plugin accepts raw SQL or programming statements instead of parameters Authentication is performed without explicit authorization to a particular plugin A plugin treats all LLM content as being created entirely by the user and performs any requested actions without requiring additional authorization.

=== ":material-shield-check-outline: Mitigations (6)"

    1. Plugins should enforce strict parameterized input wherever possible and include type and range checks on inputs. When this is not possible, a second layer of typed calls should be introduced, parsing requests and applying validation and sanitization. When freeform input must be accepted because of application semantics, it should be carefully inspected to ensure no potentially harmful methods are being called Plugin developers should apply OWASP's recommendations in ASVS (Application Security Verification Standard) to ensure adequate input validation and sanitization.
    2. Plugins should be inspected and tested thoroughly to ensure adequate validation. Use Static Application Security Testing (SAST) scans and Dynamic and Interactive application testing (DAST, IAST) in development pipelines
    3. Plugins should be designed to minimize the impact of any insecure input parameter exploitation following the OWASP ASVS Access Control Guidelines. This includes least-privilege access control, exposing as little functionality as possible while still performing its desired function
    4. Plugins should use appropriate authentication identities, such as OAuth2, to apply effective authorization and access control. Additionally, API Keys should be used to provide context for custom authorization decisions that reflect the plugin route rather than the default interactive user
    5. Require manual user authorization and confirmation of any action taken by sensitive plugins
    6. Plugins are, typically, REST APIs, so developers should apply the recommendations found in OWASP Top 10 API Security Risks – 2023 to minimize generic vulnerabilities.

=== ":material-sword-cross: Scenarios (4)"

    ??? example "Scenario #1"
        A plugin accepts a base URL and instructs the LLM to combine the URL with a query to obtain weather forecasts which are included in handling the user request. A malicious user can craft a request such that the URL points to a domain they control, which allows them to inject their own content into the LLM system via their domain A plugin accepts a free-form input into a single field that it does not validate. An attacker supplies carefully crafted payloads to perform reconnaissance from error messages. It then exploits known third-party vulnerabilities to execute code and perform data exfiltration or privilege escalation

    ??? example "Scenario #2"
        A plugin used to retrieve embeddings from a vector store accepts configuration parameters as a connection string without any validation. This allows an attacker to experiment and access other vector stores by changing names or host parameters and exfiltrate embeddings they should not have access to

    ??? example "Scenario #3"
        A plugin accepts SQL WHERE clauses as advanced filters, which are then appended to the filtering SQL. This allows an attacker to stage a SQL attack

    ??? example "Scenario #4"
        An attacker uses indirect prompt injection to exploit an insecure code management plugin with no input validation and weak access control to transfer repository ownership and lock out the user from their repositories.

=== ":material-book-open-variant: References (9)"

    - **OpenAI ChatGPT Plugins** — ChatGPT Developer's Guid
    - **OpenAI ChatGPT Plugins - Plugin Flow** — OpenAI Documentatio
    - **OpenAI ChatGPT Plugins - Authentication** — OpenAI Documentatio
    - **OpenAI Semantic Search Plugin Sample** — OpenAI Githu
    - **Plugin Vulnerabilities** — Visit a Website and Have Your Source Code Stolen: Embrace The Re
    - **ChatGPT Plugin Exploit Explained** — From Prompt Injection to Accessing Private Data Embrace The Re
    - **OWASP ASVS - 5 Validation, Sanitization and Encoding** — OWASP AASV
    - **OWASP ASVS 4.1 General Access Control Design** — OWASP AASV
    - OWASP Top 10 API Security Risks – 2023: OWASP

## :material-file-document-check-outline: OWASP Cheat Sheets

- [AI Agent Security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [MCP (Model Context Protocol) Security](https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>

<div class="page-nav" markdown>
[:material-arrow-left: LLM06:2023 Sensitive Information Disclosure](llm06.md){ .md-button } [:material-view-grid-outline: All LLM Top 10 (2023/24)](index.md){ .md-button } [LLM08:2023 Excessive Agency :material-arrow-right:](llm08.md){ .md-button }
</div>

!!! quote "Source"
    Extracted from **[OWASP Top 10 for LLM Applications v1.1 (2023/24)](https://genai.owasp.org/llm-top-10-2023-24/)**, pages 22–24 ([PDF](https://owasp.org/www-project-top-10-for-large-language-model-applications/assets/PDF/OWASP-Top-10-for-LLMs-2023-v1_1.pdf#page=22)) — OWASP GenAI Security Project, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Text was extracted automatically; consult the original for figures and tables.
