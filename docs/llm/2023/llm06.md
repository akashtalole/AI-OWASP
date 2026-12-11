---
title: LLM06:2023 Sensitive Information Disclosure
description: LLM applications have the potential to reveal sensitive information, proprietary algorithms, or other confidential details through their output. This can result in unauthorized access to sensitive data, intellectual property, privacy violations, and other security breaches.
---

# LLM06:2023 Sensitive Information Disclosure

<div class="risk-hero" style="--accent:#6f42c1">
<div class="risk-hero__rank">#6</div>
<div class="risk-hero__body">
<div class="risk-hero__list">LLM Top 10 (2023/24)</div>
<p>LLM applications have the potential to reveal sensitive information, proprietary algorithms, or other confidential details through their output. This can result in unauthorized access to sensitive data, intellectual property, privacy violations, and other security breaches.</p>
<div class="risk-hero__stats"><span class="stat"><b>5</b> mitigations</span><span class="stat"><b>3</b> scenarios</span></div>
</div>
</div>

## :material-text-box-outline: Description

LLM applications have the potential to reveal sensitive information, proprietary algorithms, or other confidential details through their output. This can result in unauthorized access to sensitive data, intellectual property, privacy violations, and other security breaches. It is important for consumers of LLM applications to be aware of how to safely interact with LLMs and identify the risks associated with unintentionally inputting sensitive data that may be subsequently returned by the LLM in output elsewhere.

To mitigate this risk, LLM applications should perform adequate data sanitization to prevent user data from entering the training model data. LLM application owners should also have appropriate Terms of Use policies available to make consumers aware of how their data is processed and the ability to opt out of having their data included in the training model.

The consumer-LLM application interaction forms a two-way trust boundary, where we cannot inherently trust the client-&gt;LLM input or the LLM-&gt;client output. It is important to note that this vulnerability assumes that certain prerequisites are out of scope, such as threat modeling exercises, securing infrastructure, and adequate sandboxing. Adding restrictions within the system prompt around the types of data the LLM should return can provide some mitigation against sensitive information disclosure, but the unpredictable nature of LLMs means such restrictions may not always be honored and could be circumvented via prompt injection or other vectors.

## :material-view-dashboard-outline: Breakdown

=== ":material-alert-outline: Examples"

    Incomplete or improper filtering of sensitive information in the LLM's responses Overfitting or memorization of sensitive data in the LLM's training process Unintended disclosure of confidential information due to LLM misinterpretation, lack of data scrubbing methods or errors.

=== ":material-shield-check-outline: Mitigations (5)"

    1. Integrate adequate data sanitization and scrubbing techniques to prevent user data from entering the training model data
    2. Implement robust input validation and sanitization methods to identify and filter out potential malicious inputs to prevent the model from being poisoned.
    3. **When enriching the model with data and if fine-tuning a model** — (I.E, data fed into the model before or during deployment
    4. Anything that is deemed sensitive in the fine-tuning data has the potential to be revealed to a user. Therefore, apply the rule of least privilege and do not train the model on information that the highest-privileged user can access which may be displayed to a lower-privileged user
    5. Access to external data sources (orchestration of data at runtime) should be limited Apply strict access control methods to external data sources and a rigorous approach to maintaining a secure supply chain.

=== ":material-sword-cross: Scenarios (3)"

    ??? example "Scenario #1"
        Unsuspecting legitimate user A is exposed to certain other user data via the LLM when interacting with the LLM application in a non-malicious manner

    ??? example "Scenario #2"
        User A targets a well-crafted set of prompts to bypass input filters and sanitization from the LLM to cause it to reveal sensitive information (PII) about other users of the application

    ??? example "Scenario #3"
        Personal data such as PII is leaked into the model via training data due to either negligence from the user themselves, or the LLM application. This case could increase the risk and probability of scenario 1 or 2 above.

=== ":material-book-open-variant: References (5)"

    - **AI data leak crisis** — New tool prevents company secrets from being fed to ChatGPT: Fox Busines
    - **Lessons learned from ChatGPT's Samsung leak** — Cybernew
    - Cohere - Terms Of Use: Coher
    - **A threat modeling example** — AI Villag
    - **OWASP AI Security and Privacy Guide** — OWASP AI Security & Privacy Guid Ensuring the Security of Large Language Models: Experts Exchange

## :material-file-document-check-outline: OWASP Cheat Sheets

- [LLM Prompt Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [Retrieval-Augmented Generation (RAG) Security](https://cheatsheetseries.owasp.org/cheatsheets/RAG_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [Secure AI/ML Model Ops](https://cheatsheetseries.owasp.org/cheatsheets/Secure_AI_Model_Ops_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [AI-Powered Advertising Systems Security](https://cheatsheetseries.owasp.org/cheatsheets/AI-Powered_Advertising_Systems_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>

<div class="page-nav" markdown>
[:material-arrow-left: LLM05:2023 Supply Chain Vulnerabilities](llm05.md){ .md-button } [:material-view-grid-outline: All LLM Top 10 (2023/24)](index.md){ .md-button } [LLM07:2023 Insecure Plugin Design :material-arrow-right:](llm07.md){ .md-button }
</div>

!!! quote "Source"
    Extracted from **[OWASP Top 10 for LLM Applications v1.1 (2023/24)](https://genai.owasp.org/llm-top-10-2023-24/)**, pages 20–21 ([PDF](https://owasp.org/www-project-top-10-for-large-language-model-applications/assets/PDF/OWASP-Top-10-for-LLMs-2023-v1_1.pdf#page=20)) — OWASP GenAI Security Project, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Text was extracted automatically; consult the original for figures and tables.
