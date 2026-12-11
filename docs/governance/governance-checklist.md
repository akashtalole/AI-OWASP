---
title: LLM AI Cybersecurity & Governance Checklist v1.1
description: 'Every internet user and company should prepare for the upcoming wave of powerful generative artificial intelligence (GenAI) applications. GenAI has enormous promise for innovation, efficiency, and commercial success across a variety of industries. Still, like any powerful early stage technology, it '
---

# LLM AI Cybersecurity & Governance Checklist v1.1

<div class="meta-row" style="--accent:#f08c00"><span class="pill">Governance & Response</span><span class="pill pill--ghost">v1.1</span><span class="pill pill--ghost">Published 2024-05-07</span><span class="pill pill--ghost">32 pages</span><span class="pill pill--ghost">8,129 words</span></div>

[:material-file-pdf-box: Download PDF](https://genai.owasp.org/download/42720/){ .md-button .md-button--primary } [:material-open-in-new: Report page](https://genai.owasp.org/resource/llm-applications-cybersecurity-and-governance-checklist-english/){ .md-button }

!!! abstract "In one paragraph"
    Every internet user and company should prepare for the upcoming wave of powerful generative artificial intelligence (GenAI) applications. GenAI has enormous promise for innovation, efficiency, and commercial success across a variety of industries. Still, like any powerful early stage technology, it brings its own set of obvious and unexpected challenges. Artificial intelligence has advanced greatly over the last years, inconspicuously supporting a variety of corporate processes until ChatGPT's public appearance drove the development and use of Large Language Models (LLMs) among both individuals and enterprises. Initially, these technologies were limited to academic study or the execution of certain, but vital, activities within corporations, visible only to a select few.

## :material-map-outline: Chapter map

```mermaid
flowchart LR
  R(["Cybersecurity and Governance…"])
  R --> C0["Introduction"]
  R --> C1["Overview"]
  R --> C2["Determining LLM Strategy"]
  R --> C3["Checklist"]
  R --> C4["Resources"]
  style R fill:#f08c0022,stroke:#f08c00,stroke-width:2px
```

## :material-clipboard-check-outline: Checklist

Use these as a working checklist (ticks are not saved).

### Adversarial Risk

- [ ] Scrutinize how competitors are investing in artificial intelligence. Although there are risks in AI adoption, there are also business benefits that may impact future market positions.
- [ ] Investigate the impact of current controls, such as password resets, which use voice recognition which may no longer provide the appropriate defensive security from new GenAI enhanced attacks.
- [ ] Update the Incident Response Plan and playbooks for GenAI enhanced attacks and AIML specific incidents.

### Threat Modeling

- [ ] How will attackers accelerate exploit attacks against the organization, employees, executives, or users? Organizations should anticipate "hyper-personalized" attacks at scale using Generative AI. LLM-assisted Spear Phishing attacks are now exponentially more effective, targeted, and weaponized for an attack.
- [ ] How could GenAI be used for attacks on the business's customers or clients through spoofing or GenAI generated content?
- [ ] Can the business detect and neutralize harmful or malicious inputs or queries to LLM solutions?
- [ ] Can the business safeguard connections with existing systems and databases with secure integrations at all LLM trust boundaries?
- [ ] Does the business have insider threat mitigation to prevent misuse by authorized users?
- [ ] Can the business prevent unauthorized access to proprietary models or data to protect Intellectual Property?
- [ ] Can the business prevent the generation of harmful or inappropriate content with automated content ltering?

### AI Asset Inventory

- [ ] Catalog existing AI services, tools, and owners. Designate a tag in asset management for specific inventory.
- [ ] Include AI components in the Software Bill of Material (SBOM), a comprehensive list of all the software components, dependencies, and metadata associated with applications.
- [ ] Catalog AI data sources and the sensitivity of the data (protected, confidential, public)
- [ ] Establish if pen testing or red teaming of deployed AI solutions is required to determine the current attack surface risk.
- [ ] Create an AI solution onboarding process.
- [ ] Ensure skilled IT admin staff is available either internally or externally, following SBoM requirements.

### AI Security and Privacy Training

- [ ] Actively engage with employees to understand and address concerns with planned LLM initiatives.
- [ ] Establish a culture of open, and transparent communication on the organization's use of predictive or generative AI within the organization process, systems, employee management and support, and customer engagements and how its use is governed, managed, and risks addressed.
- [ ] Train all users on ethics, responsibility, and legal issues such as warranty, license, and copyright.
- [ ] Update security awareness training to include GenAI related threats. Voice cloning and image cloning, as well as in anticipation of increased spear phishing attacks
- [ ] Any adopted GenAI solutions should include training for both DevOps and cybersecurity for the deployment pipeline to ensure AI safety and security assurances.

### Establish Business Cases

- [ ] Enhance customer experience
- [ ] Better operational efficiency
- [ ] Better knowledge management
- [ ] Enhanced innovation
- [ ] Market Research and Competitor Analysis
- [ ] Document creation, translation, summarization, and analysis

### Governance

- [ ] Establish the organizationś AI RACI chart (who is responsible, who is accountable, who should be consulted, and who should be informed)
- [ ] Document and assign AI risk, risk assessments, and governance responsibility within the organization.
- [ ] Establish data management policies, including technical enforcement, regarding data classification and usage limitations. Models should only leverage data classified for the minimum access level of any user of the system. For example, update the data protection policy to emphasize not to input protected or confidential data into nonbusiness-managed tools.
- [ ] Create an AI Policy supported by established policy (e.g., standard of good conduct, data protection, software use)
- [ ] Publish an acceptable use matrix for various generative AI tools for employees to use.
- [ ] Document the sources and management of any data that the organization uses from the generative LLM models.

### Legal

- [ ] Confirm product warranties are clear in the product development stream to assign who is responsible for product warranties with AI.
- [ ] Review and update existing terms and conditions for any GenAI considerations.
- [ ] Review AI EULA agreements. End-user license agreements for GenAI platforms are very different in how they handle user prompts, output rights and ownership, data privacy, compliance, liability, privacy, and limits on how output can be used.
- [ ] Organizations EULA for customers, Modify end-user agreements to prevent the organization from incurring liabilities related to plagiarism, bias propagation, or intellectual property infringement through AI-generated content.
- [ ] Review existing AI-assisted tools used for code development. A chatbot's ability to write code can threaten a company's ownership rights to its product if a chatbot is used to generate code for the product. For example, it could call into question the status and protection of the generated content and who holds the right to use the generated content.
- [ ] Review any risks to intellectual property. Intellectual property generated by a chatbot could be in jeopardy if improperly obtained data was used during the generative process, which is subject to copyright, trademark, or patent protection. If AI products use infringing material, it creates a risk for the outputs of the AI, which may result in intellectual property infringement.
- [ ] Review any contracts with indemnification provisions. Indemnification clauses try to put the responsibility for an event that leads to liability on the person who was more at fault for it or who had the best chance of stopping it. Establish guardrails to determine whether the provider of the AI or its user caused the event, giving rise to liability.
- [ ] Review liability for potential injury and property damage caused by AI systems.
- [ ] Review insurance coverage. Traditional (D&O) liability and commercial general liability insurance policies are likely insufficient to fully protect AI use.
- [ ] Identify any copyright issues. Human authorship is required for copyright. An organization may also be liable for plagiarism, propagation of bias, or intellectual property infringement if LLM tools are misused.
- [ ] Ensure agreements are in place for contractors and appropriate use of AI for any development or provided services.
- [ ] Restrict or prohibit the use of generative AI tools for employees or contractors where enforceable rights may be an issue or where there are IP infringement concerns.
- [ ] Assess and AI solutions used for employee management or hiring could result in disparate treatment claims or disparate impact claims.
- [ ] Make sure the AI solutions do not collect or share sensitive information without proper consent or authorization.

### Regulatory

- [ ] Determine Country, State, or other Government specific AI compliance requirements.
- [ ] Determine compliance requirements for restricting electronic monitoring of employees and employment-related automated decision systems (Vermont, California, Maryland, New York, New Jersey)
- [ ] Determine compliance requirements for consent for facial recognition and the AI video analysis required (Illinois, Maryland, Washington, Vermont)
- [ ] Review any AI tools in use or being considered for employee hiring or management.
- [ ] Confirm the vendorś compliance with applicable AI laws and best practices.
- [ ] Ask and document any products using AI during the hiring process. Ask how the model was trained, and how it is monitored, and track any corrections made to avoid discrimination and bias.
- [ ] Ask and document what accommodation options are included.
- [ ] Ask and document whether the vendor collects confidential data.
- [ ] Ask how the vendor or tool stores and deletes data and regulates the use of facial recognition and video analysis tools during pre-employment.
- [ ] Review other organization-specific regulatory requirements with AI that may raise compliance issues. The Employee Retirement Income Security Act of, for instance, has duciary duty requirements for retirement plans that a chatbot might not be able to meet.

### Using or Implementing Large Language Model Solutions

- [ ] Threat Model LLM components and architecture trust boundaries.
- [ ] Data Security, verify how data is classified and protected based on sensitivity, including personal and proprietary business data. (How are user permissions managed, and what safeguards are in place?)
- [ ] Access Control, implement least privilege access controls and implement defense-in-depth measures
- [ ] Training Pipeline Security, require rigorous control around training data governance, pipelines, models, and algorithms.
- [ ] Input and Output Security, evaluate input validation methods, as well as how outputs are ltered, sanitized, and approved.
- [ ] Monitoring and Response, map workfiows, monitoring, and responses to understand automation, logging, and auditing. Confirm audit records are secure.
- [ ] Include application testing, source code review, vulnerability assessments, and red teaming in the production release process.
- [ ] Check for existing vulnerabilities in the LLM model or supply chain.
- [ ] Look into the effects of threats and attacks on LLM solutions, such as prompt injection, the release of sensitive information, and process manipulation.
- [ ] Investigate the impact of attacks and threats to LLM models, including model poisoning, improper data handling, supply chain attacks, and model theft.
- [ ] Supply Chain Security, request third-party audits, penetration testing, and code reviews for third-party providers. (both initially and on an ongoing basis)
- [ ] Infrastructure Security, ask how often a vendor performs resilience testing? What are their SLAs in terms of availability, scalability, and performance?
- [ ] Update incident response playbooks and include an LLM incident in tabletop exercises.
- [ ] Identify or expand metrics to benchmark generative cybersecurity AI against other approaches to measure expected productivity improvements.

### Testing, Evaluation, Verification, and Validation T EVV

- [ ] Establish continuous testing, evaluation, verification, and validation throughout the AI model lifecycle.
- [ ] Provide regular executive metrics and updates on AI Model functionality, security, reliability, and robustness.

### Model Cards and Risk Cards

- [ ] Basic information about the model, i.e., name, version, and type ( neural network, decision tree, etc.), and the intended use case.
- [ ] Includes a description of the structure of the model, such as the number and type of layers, activation functions, and other key architectural choices.
- [ ] Information about the data used to train the model, such as the size of the dataset, the data sources, and any preprocessing or data augmentation techniques used. It also includes details about the training methodology, such as the optimizer used, the loss function, and any hyperparameters that were tuned.
- [ ] Information about the model's performance on various metrics, such as accuracy, precision, recall, and F score. It may also include information about how the model performs on different subsets of the data.
- [ ] Lists potential biases or limitations of the model, such as imbalanced training data, overfitting, or biases in the model's predictions. It may also include information about the model's limitations, such as its ability to generalize to new data or its suitability for certain use cases.
- [ ] Any ethical or responsible AI considerations related to the model, such as privacy concerns, fairness, and transparency, or potential societal impacts of the model's use. It may also include recommendations for further testing, validation, or monitoring of the model.
- [ ] Review a modelś model card
- [ ] Review risk card if available
- [ ] Establish a process to track and maintain model cards for any deployed model including models used through a third party.

### RAG: Large Language Model Optimization

- [ ] RAG Reference
- [ ] Examples
- [ ] RAG Pain Points and Proposed Solutions

### AI Red Teaming

- [ ] Incorporate Red Team testing as a standard practice for AI Models and applications.

## :material-book-open-page-variant-outline: Chapter digest

### Introduction

??? note "Revision History — Revision Date Author(s) Description"
    . -- Sandy Dunn initial draft. --6 SD, Team public draft. -- SD, Team pre-release draft. -- SD, Team public release v.. -- SD, Team public release v. The information provided in this document does not, and is not intended to, constitute legal advice. All information is for general informational purposes only.

    - **Overview..............................................................** — . Responsible and Trustworthy Artificial Intelligence............................. 6. Who is This For?.......................................................... Why a Checklist?.......................................................... Not Comprehensive.......................................................
    - **.8 Incorporate LLM Security and governance with Existing, Established Practices and Controls** — . Fundamental Security Principles............................................. Risk................................................................... Vulnerability and Mitigation Taxonomy......................................
    - **Determining LLM Strategy..............................................** — . Deployment Strategy....................................................
    - **Checklist.............................................................** — . Adversarial Risk......................................................... Threat Modeling......................................................... AI Asset Inventory........................................................ AI Security and Privacy Training............................................
    - **Resources............................................................ A Team.................................................................**

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 2)](https://genai.owasp.org/download/42720/#page=2)</small>

### Overview

Every internet user and company should prepare for the upcoming wave of powerful generative artificial intelligence (GenAI) applications. GenAI has enormous promise for innovation, efficiency, and commercial success across a variety of industries. Still, like any powerful early stage technology, it brings its own set of obvious and unexpected challenges. Artificial intelligence has advanced greatly over the last years, inconspicuously supporting a variety of corporate processes until ChatGPT's public appearance drove the development and use of Large Language Models (LLMs) among both individuals and enterprises. Initially, these technologies were limited to academic study or the execution of certain, but vital, activities within corporations, visible only to a select few.

- Artificial intelligence (AI) is a broad term that encompasses all elds of computer science that enable machines to accomplish tasks that would normally require human intelligence. Machine learning and generative AI are two subcategories of AI.
- Machine learning (ML) is a subset of AI that focuses on creating algorithms that can learn from data. Machine learning algorithms are trained on a set of data, and then they can use that data to make predictions or decisions about new data.
- Generative AI is a type of machine learning that focuses on creating new data. Often, GenAI relies on the use of large language models to perform the tasks needed to create the new data.
- A large language model (LLM) is a type of AI model that processes and generates human-like text. In the context of artificial intelligence a "model" refers to a system that is trained to make predictions based on input data. LLMs are specifically trained on large data sets of natural language and the name large language models.

??? note "Responsible and Trustworthy Artificial Intelligence"
    As challenges and benefits of Artificial Intelligence emerge - and regulations and laws are passed -the principles and pillars of responsible and trustworthy AI usage are evolving from idealistic objects and concerns to established standards. The OWASP AI Exchange Working Group is monitoring these changes and addressing the broader and more challenging considerations for all aspects of artificial intelligence.


??? note "Who is This For?"
    The OWASP Top for LLM Applications Cybersecurity and Governance Checklist is for leaders across executive, tech, cybersecurity, privacy, compliance, and legal areas, DevSecOps, MLSecOps, and Cybersecurity teams and defenders. It is intended for people who are striving to stay ahead in the fast-moving AI world, aiming not just to leverage AI for corporate success but also to protect against the risks of hasty or insecure AI implementations.


??? note "Why a Checklist?"
    Checklists used to formulate strategies improve accuracy, define objectives, preserve uniformity, and promote focused deliberate work, reducing oversights and missed details. Following a check list not only increases trust in a safe adoption journey, but also encourages future organizations innovations by providing a simple and effective strategy for continuous improvement.


??? note "Not Comprehensive"
    Although this document intends to support organizations in developing an initial LLM strategy in a rapidly changing technical, legal, and regulatory environment, it is not exhaustive and does not cover every use case or obligation. While using this document is Organizations should extend assessments and practices beyond the scope of the provided checklist as required for their use case or jurisdiction.


??? note "Large Language Model Challenges"
    Large Language models face several serious and unique issues. One of the most important is that while working with LLMs, the control and data planes cannot be strictly isolated or separable. Another significant challenge is that LLMs are nondeterministic by design, yielding a different outcome when prompted or requested. LLMs employ semantic search rather than keyword search. The key distinction between the two is that the model's algorithm prioritizes the terms in its response.


??? note "LLM Threat Categories"
    Figure.: Image depicting the types of AI threats: credit sdunn


??? note "Artificial Intelligence Security and Privacy Training"
    Employees throughout organizations benefit from training to understand artificial intelligence, generative artificial intelligence, and the future potential consequences of building, buying, or utilizing LLMs. Training for permissible use and security awareness should target all employees as well as be more specialized for certain positions such as human resources, legal, developers, data teams, and security teams.


??? note "Incorporate LLM Security and governance with Existing, Established Practices and Controls"
    While AI and generated AI add a new dimension to cybersecurity, resilience, privacy, and meeting legal and regulatory requirements, the best practices that have been around for a long time are still the best way to identify issues, nd vulnerabilities, x them, and mitigate potential security issues.

    - Confirm the management of artificial intelligence systems is integrated with existing organizational practices.
    - Confirm AIML systems follow existing privacy, governance, and security practices, with AI specific privacy, governance, and security practices implemented when required.

??? note "Fundamental Security Principles"
    LLM capabilities introduce a different type of attack and attack surface. LLMs are vulnerable to complex business logic bugs, such as prompt injection, insecure plugin design, and remote code execution. Existing best practices are the best way to solve these issues.


??? note "Risk"
    Reference to risk uses the ISO definition: Risk = "effect of uncertainty on objectives." LLM risks included in the checklist includes a targeted list of LLM risks that address adversarial, safety, legal, regulatory, reputation, nancial, and competitive risks.


??? note "Vulnerability and Mitigation Taxonomy"
    Current systems for classifying vulnerabilities and sharing threat information, like OVAL, STIX, CVE, and CWE, are still developing the ability to monitor and alert defenders about vulnerabilities and threats specific to Large Language Models (LLMs) and Predictive Models.


<small>:material-file-document-outline: [Read this chapter in the PDF (p. 5)](https://genai.owasp.org/download/42720/#page=5)</small>

### Determining LLM Strategy

The rapid expansion of Large Language Model (LLM) applications has heightened the attention and examination of all AI/ML systems used in business operations, encompassing both Generative AI and long-established Predictive AI/ML systems. This increased focus exposes potential risks, such as attackers targeting systems that were previously overlooked and governance or legal challenges that may have been disregarded in terms of legal, privacy, liability, or warranty issues. For any organization leveraging AI/ML systems in its operations, it's critical to assess and establish comprehensive policies, governance, security protocols, privacy measures, and accountability standards to ensure these technologies align with business processes securely and ethically. Attackers, or adversaries, provide the most immediate and harmful threat to enterprises, people, and government agencies.

??? note "Deployment Strategy"
    The scopes range from leveraging public consumer applications to training proprietary models on private data. Factors like use case sensitivity, capabilities needed, and resources available help determine the right balance of convenience vs. control. However, understanding these ve model types provides a framework for evaluating options. Figure.: Image of options for deployment types: credit sdunn


<small>:material-file-document-outline: [Read this chapter in the PDF (p. 11)](https://genai.owasp.org/download/42720/#page=11)</small>

### Checklist

??? note "Adversarial Risk"
    Adversarial Risk includes competitors and attackers.

    - Scrutinize how competitors are investing in artificial intelligence. Although there are risks in AI adoption, there are also business benefits that may impact future market positions.
    - Investigate the impact of current controls, such as password resets, which use voice recognition which may no longer provide the appropriate defensive security from new GenAI enhanced attacks.
    - Update the Incident Response Plan and playbooks for GenAI enhanced attacks and AIML specific incidents.

??? note "Threat Modeling"
    Threat modeling is highly recommended to identify threats and examine processes and security defenses. Threat modeling is a set of systematic, repeatable processes that enable making reasonable security decisions for applications, software, and systems. Threat modeling for GenAI accelerated attacks and before deploying LLMs is the most cost effective way to Identify and mitigate risks, protect data, protect privacy, and ensure a secure, compliant integration within the business.

    - How will attackers accelerate exploit attacks against the organization, employees, executives, or users? Organizations should anticipate "hyper-personalized" attacks at scale using Generative AI. LLM-assisted Spear Phishing attacks are now exponentially more effective, targeted, and weaponized for an attack.
    - How could GenAI be used for attacks on the business's customers or clients through spoofing or GenAI generated content?
    - Can the business detect and neutralize harmful or malicious inputs or queries to LLM solutions?
    - Can the business safeguard connections with existing systems and databases with secure integrations at all LLM trust boundaries?
    - Does the business have insider threat mitigation to prevent misuse by authorized users?
    - Can the business prevent unauthorized access to proprietary models or data to protect Intellectual Property?
    - Can the business prevent the generation of harmful or inappropriate content with automated content ltering?

??? note "AI Asset Inventory"
    An AI asset inventory should apply to both internally developed and external or third-party solutions.

    - Catalog existing AI services, tools, and owners. Designate a tag in asset management for specific inventory.
    - Include AI components in the Software Bill of Material (SBOM), a comprehensive list of all the software components, dependencies, and metadata associated with applications.
    - Catalog AI data sources and the sensitivity of the data (protected, confidential, public)
    - Establish if pen testing or red teaming of deployed AI solutions is required to determine the current attack surface risk.
    - Create an AI solution onboarding process.
    - Ensure skilled IT admin staff is available either internally or externally, following SBoM requirements.

??? note "AI Security and Privacy Training"
    - Actively engage with employees to understand and address concerns with planned LLM initiatives.
    - Establish a culture of open, and transparent communication on the organization's use of predictive or generative AI within the organization process, systems, employee management and support, and customer engagements and how its use is governed, managed, and risks addressed.
    - Train all users on ethics, responsibility, and legal issues such as warranty, license, and copyright.
    - Update security awareness training to include GenAI related threats. Voice cloning and image cloning, as well as in anticipation of increased spear phishing attacks
    - Any adopted GenAI solutions should include training for both DevOps and cybersecurity for the deployment pipeline to ensure AI safety and security assurances.

??? note "Establish Business Cases"
    Solid business cases are essential to determining the business value of any proposed AI solution, balancing risk and benefits, and evaluating and testing return on investment. There are an enormous number of potential use cases; a few examples are provided.

    - Enhance customer experience
    - Better operational efficiency
    - Better knowledge management
    - Enhanced innovation
    - Market Research and Competitor Analysis
    - Document creation, translation, summarization, and analysis

??? note "Governance"
    Corporate governance in LLM is needed to provide organizations with transparency and accountability. Identifying AI platform or process owners who are potentially familiar with the technology or the selected use cases for the business is not only advised but also necessary to ensure adequate reaction speed that prevents collateral damages to well established enterprise digital processes.

    - Establish the organizationś AI RACI chart (who is responsible, who is accountable, who should be consulted, and who should be informed)
    - Document and assign AI risk, risk assessments, and governance responsibility within the organization.
    - Establish data management policies, including technical enforcement, regarding data classification and usage limitations. Models should only leverage data classified for the minimum access level of any user of the system. For example, update the data protection policy to emphasize not to input protected or confidential data into nonbusiness-managed tools.
    - Create an AI Policy supported by established policy (e.g., standard of good conduct, data protection, software use)
    - Publish an acceptable use matrix for various generative AI tools for employees to use.
    - Document the sources and management of any data that the organization uses from the generative LLM models.

??? note "Legal"
    Many of the legal implications of AI are undefined and potentially very costly. An IT, security, and legal partnership is critical to identifying gaps and addressing obscure decisions.

    - Confirm product warranties are clear in the product development stream to assign who is responsible for product warranties with AI.
    - Review and update existing terms and conditions for any GenAI considerations.
    - Review AI EULA agreements. End-user license agreements for GenAI platforms are very different in how they handle user prompts, output rights and ownership, data privacy, compliance, liability, privacy, and limits on how output can be used.
    - Organizations EULA for customers, Modify end-user agreements to prevent the organization from incurring liabilities related to plagiarism, bias propagation, or intellectual property infringement through AI-generated content.
    - Review existing AI-assisted tools used for code development. A chatbot's ability to write code can threaten a company's ownership rights to its product if a chatbot is used to generate code for the product. For example, it could call into question the status and protection of the generated content and who holds the right to use the generated content.
    - Review any risks to intellectual property. Intellectual property generated by a chatbot could be in jeopardy if improperly obtained data was used during the generative process, which is subject to copyright, trademark, or patent protection. If AI products use infringing material, it creates a risk for the outputs of the AI, which may result in intellectual property infringement.
    - Review any contracts with indemnification provisions. Indemnification clauses try to put the responsibility for an event that leads to liability on the person who was more at fault for it or who had the best chance of stopping it. Establish guardrails to determine whether the provider of the AI or its user caused the event, giving rise to liability.
    - Review liability for potential injury and property damage caused by AI systems.
    - Review insurance coverage. Traditional (D&O) liability and commercial general liability insurance policies are likely insufficient to fully protect AI use.
    - Identify any copyright issues. Human authorship is required for copyright. An organization may also be liable for plagiarism, propagation of bias, or intellectual property infringement if LLM tools are misused.
    - Ensure agreements are in place for contractors and appropriate use of AI for any development or provided services.
    - Restrict or prohibit the use of generative AI tools for employees or contractors where enforceable rights may be an issue or where there are IP infringement concerns.
    - Assess and AI solutions used for employee management or hiring could result in disparate treatment claims or disparate impact claims.
    - Make sure the AI solutions do not collect or share sensitive information without proper consent or authorization.

??? note "Regulatory"
    The EU AI Act is anticipated to be the rst comprehensive AI law but will apply in at the earliest. The EU's General Data Protection Regulation (GDPR) does not specifically address AI but includes rules for data collection, data security, fairness and transparency, accuracy and reliability, and accountability, which can impact GenAI use. In the United States, AI regulation is included within broader consumer privacy laws. Ten US states have passed laws or have laws that will go into effect by the end of.

    - Determine Country, State, or other Government specific AI compliance requirements.
    - Determine compliance requirements for restricting electronic monitoring of employees and employment-related automated decision systems (Vermont, California, Maryland, New York, New Jersey)
    - Determine compliance requirements for consent for facial recognition and the AI video analysis required (Illinois, Maryland, Washington, Vermont)
    - Review any AI tools in use or being considered for employee hiring or management.
    - Confirm the vendorś compliance with applicable AI laws and best practices.
    - Ask and document any products using AI during the hiring process. Ask how the model was trained, and how it is monitored, and track any corrections made to avoid discrimination and bias.
    - Ask and document what accommodation options are included.
    - Ask and document whether the vendor collects confidential data.
    - Ask how the vendor or tool stores and deletes data and regulates the use of facial recognition and video analysis tools during pre-employment.
    - Review other organization-specific regulatory requirements with AI that may raise compliance issues. The Employee Retirement Income Security Act of, for instance, has duciary duty requirements for retirement plans that a chatbot might not be able to meet.

??? note "Using or Implementing Large Language Model Solutions"
    - Threat Model LLM components and architecture trust boundaries.
    - Data Security, verify how data is classified and protected based on sensitivity, including personal and proprietary business data. (How are user permissions managed, and what safeguards are in place?)
    - Access Control, implement least privilege access controls and implement defense-in-depth measures
    - Training Pipeline Security, require rigorous control around training data governance, pipelines, models, and algorithms.
    - Input and Output Security, evaluate input validation methods, as well as how outputs are ltered, sanitized, and approved.
    - Monitoring and Response, map workfiows, monitoring, and responses to understand automation, logging, and auditing. Confirm audit records are secure.
    - Include application testing, source code review, vulnerability assessments, and red teaming in the production release process.
    - Check for existing vulnerabilities in the LLM model or supply chain.
    - Look into the effects of threats and attacks on LLM solutions, such as prompt injection, the release of sensitive information, and process manipulation.
    - Investigate the impact of attacks and threats to LLM models, including model poisoning, improper data handling, supply chain attacks, and model theft.
    - Supply Chain Security, request third-party audits, penetration testing, and code reviews for third-party providers. (both initially and on an ongoing basis)
    - Infrastructure Security, ask how often a vendor performs resilience testing? What are their SLAs in terms of availability, scalability, and performance?
    - Update incident response playbooks and include an LLM incident in tabletop exercises.
    - Identify or expand metrics to benchmark generative cybersecurity AI against other approaches to measure expected productivity improvements.

??? note "Testing, Evaluation, Verification, and Validation T EVV"
    NIST AI Framework recommends a continuous TEVV process throughout the AI lifecycle which includes the AI system operators, domain experts, AI designers, users, product developers, evaluators, and auditors. TEVV includes a range of tasks such as system validation, integration, testing, recalibration, and ongoing monitoring for periodic updates to navigate the risks and changes of the AI system.

    - Establish continuous testing, evaluation, verification, and validation throughout the AI model lifecycle.
    - Provide regular executive metrics and updates on AI Model functionality, security, reliability, and robustness.

??? note "Model Cards and Risk Cards"
    Model cards and risk cards are foundational elements for increasing the transparency, accountability, and ethical deployment of Large Language Models (LLMs). Model cards help users understand and trust AI systems by providing standardized documentation on their design, capabilities, and constraints, leading them to make educated and safe applications.

    - **Model details** — Basic information about the model, i.e., name, version, and type ( neural network, decision tree, etc.), and the intended use case.
    - **Model architecture** — Includes a description of the structure of the model, such as the number and type of layers, activation functions, and other key architectural choices.
    - **Training data and methodology** — Information about the data used to train the model, such as the size of the dataset, the data sources, and any preprocessing or data augmentation techniques used. It also includes details about the training methodology, such as the optimizer used, the loss function, and any hyperparameters that were tuned.
    - **Performance metrics** — Information about the model's performance on various metrics, such as accuracy, precision, recall, and F score. It may also include information about how the model performs on different subsets of the data.
    - **Potential biases and limitations** — Lists potential biases or limitations of the model, such as imbalanced training data, overfitting, or biases in the model's predictions. It may also include information about the model's limitations, such as its ability to generalize to new data or its suitability for certain use cases.
    - **Responsible AI considerations** — Any ethical or responsible AI considerations related to the model, such as privacy concerns, fairness, and transparency, or potential societal impacts of the model's use. It may also include recommendations for further testing, validation, or monitoring of the model.
    - Review a modelś model card
    - Review risk card if available
    - Establish a process to track and maintain model cards for any deployed model including models used through a third party.

??? note "RAG: Large Language Model Optimization"
    Fine tuning, the traditional method for optimizing a pre-trained model, involved retraining an existing model on new, and domain-specific data, modifying it for performance on a task or application. Fine-tuning is expensive but essential to improve performance. Retrieval-Augmented Generation RAG has evolved as a more effective way of optimizing and augmenting the capabilities of large language models by retrieving pertinent data from up to date available knowledge sources.

    - **RAG Reference**
    - **Retrieval Augmented Generation RAG & LLM** — Examples
    - RAG Pain Points and Proposed Solutions

??? note "AI Red Teaming"
    AI Red Teaming is an adversarial attack test simulation of the AI System to validate there arent´ any existing vulnerabilities which can be exploited by an attacker. It is a recommended practice by many regulatory and AI governing bodies including the Biden administration.

    - Incorporate Red Team testing as a standard practice for AI Models and applications.

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 14)](https://genai.owasp.org/download/42720/#page=14)</small>

### Resources

??? note "OWASP Top for Large Language Model Applications"
    Figure.: Image of OWASP Top for Large Language Model Applications OWASP AI Security and OWASP Project with a The OWASP AI Security and Privacy Privacy Guide goal of connecting Guide is a comprehensive list of worldwide for an the most important AI security and exchange on AI security, privacy considerations.

    - **OWASP Top for Large Language Model Applications Visualized** — Figure.: Image of OWASP Top for Large Language Model Applications Visualized OWASP Resources Using LLM solutions expands an organizationś attack surface and presents new challenges, requiring special tactics and defenses. It also poses problems that are similar to known issues, and where there are already established cybersecurity procedures and mitigations.
    - **OWASP Resource Description Why It Is Recommended & Where To Use It** — OWASP SAMM Software Assurance Provides an effective and Maturity Model measurable way to analyze and improve an organization's secure development lifecycle. SAMM supports the complete software lifecycle.
    - **OWASP Resource Description Why It Is Recommended & Where To Use It** — OWASP Machine OWASP Machine The OWASP Machine Learning Security Learning Security Learning Security Top is a Top Top security issues community-driven effort to collect of machine learning and present the most important systems. security issues of machine learning systems in a format that is easy to understand by both a security expert and a data scientist.
    - **OWASP Resource Description Why It Is Recommended & Where To Use It** — OWASP Software A community-driven Use SCVS to develop a common Component Verification effort to establish a set of activities, controls, and Standard (SCVS) framework for identifying best-practices that can reduce activities, controls, and risk in a software supply chain best practices can help in and identify a baseline and path identifying and reducing to mature software supply chain risk in a software supply…
    - **MITRE Resource Description Why It Is Recommended & Where To Use It** — MITRE ATT&CK Knowledge base of The ATT&CK knowledge base adversary tactics and is used as a foundation for the techniques based on development of specific threat real-world observations models and methodologies. Map existing controls within the organization to adversary tactics and techniques to identify gaps or areas to test.
    - **MITRE Resource Description Why It Is Recommended & Where To Use It** — MITRE ATLAS MITRE ATLAS Use it to map known ML (Adversarial Threat vulnerabilities and map checks Landscape for and controls for proposed projects Artificial-Intelligence or existing systems.
    - **MITRE Resource Description Why It Is Recommended & Where To Use It** — Atomic Red Team Library of tests mapped Use to validate and test controls to the MITRE ATT&CK in an environment. Security teams framework. can use Atomic Red Team to quickly, portably, and reproducibly test their environments. You can execute atomic tests directly from the command line; no installation is required.
    - **AI Vulnerability Repositories**
    - **Name Description** — AI Incident Database A repository of articles about different times AI has failed in real-world applications and is maintained by a college research group and crowds sourced. OECD AI Incidents Monitor (AIM) Offers an accessible starting point for comprehending the landscape of AI-related challenges.
    - **Three of the leading companies tracking AI Model vulnerabilities** — Huntr Bug Bounty : ProtectAI Bug bounty platform for AI/ML
    - **AI Procurement Guidance**
    - **Name Description** — World Economic Forum: Adopting AI The standard benchmarks and assessment criteria for Responsibly: Guidelines for Procurement of procuring Artificial systems are in early development. AI Solutions by the Private Sector: Insight The procurement guidelines provide organizations Report June with a baseline of considerations for the end-to-end procurement process.

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 22)](https://genai.owasp.org/download/42720/#page=22)</small>

!!! quote "Source"
    Extracted from **[LLM AI Cybersecurity & Governance Checklist v1.1](https://genai.owasp.org/resource/llm-applications-cybersecurity-and-governance-checklist-english/)** ([PDF](https://genai.owasp.org/download/42720/)) — OWASP GenAI Security Project, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Text was extracted automatically; consult the original for figures and tables.
