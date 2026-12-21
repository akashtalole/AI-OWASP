---
title: LLM04:2026 Supply Chain
description: LLM supply chains are susceptible to vulnerabilities that affect the integrity of training data, models, adapters, conversion pipelines, and deployment platforms, resulting in biased outputs, security breaches, or system failures.
---

# LLM04:2026 Supply Chain

<div class="risk-hero" style="--accent:#6f42c1">
<div class="risk-hero__rank">#4</div>
<div class="risk-hero__body">
<div class="risk-hero__list">LLM Top 10 (2026)</div>
<p>LLM supply chains are susceptible to vulnerabilities that affect the integrity of training data, models, adapters, conversion pipelines, and deployment platforms, resulting in biased outputs, security breaches, or system failures.</p>
<div class="risk-hero__stats"><span class="stat"><b>7</b> examples</span><span class="stat"><b>7</b> mitigations</span><span class="stat"><b>8</b> scenarios</span></div>
</div>
</div>

## :material-text-box-outline: Description

LLM supply chains are susceptible to vulnerabilities that affect the integrity of training data, models, adapters, conversion pipelines, and deployment platforms, resulting in biased outputs, security breaches, or system failures. While traditional software vulnerabilities focus on code flaws and dependencies, in ML the risks extend to third-party pre-trained models, datasets, and model artifacts, which can be manipulated through tampering, poisoning, or malicious artifact replacement.

Creating LLMs is specialized work that depends on third-party models, datasets, and reusable adapters built with parameter-efficient fine-tuning (PEFT) techniques such as LoRA (Low-Rank Adaptation) and shared on platforms like Hugging Face. The supply chain now includes model artifacts, provenance, and conversion/merge workflows as first-class attack surfaces, and on-device LLMs widen it further.

Some of the risks covered here are also discussed in [LLM05:2026](llm05.md "Data and Model Poisoning") Data and Model Poisoning. This entry focuses on their supply-chain aspect. Supply-chain risks specific to agentic applications, including MCP servers and tool registries, are covered by [ASI04](../../agentic/top10/asi04.md "Agentic Supply Chain Vulnerabilities") Agentic Supply Chain Vulnerabilities in the OWASP Top 10 for Agentic Applications (OWASP GenAI Security Project, 2026), and MITRE ATLAS catalogs the corresponding adversary techniques under AML.T0010 AI Supply Chain Compromise (MITRE, n.d.).

Figure 3: A simple LLM supply-chain threat model illustrates supply chain attack surfaces.

## :material-view-dashboard-outline: Breakdown

=== ":material-alert-outline: Examples (7)"

    1. **Vulnerable or Outdated Third-Party Components and Models** — Outdated or deprecated components, including packages, serving frameworks, and models themselves, can be exploited to compromise LLM applications. This is similar to A06:2021 Vulnerable and Outdated Components with increased risks when components are used during model development, fine-tuning, or inference. LLM coding assistants add a new variant: they hallucinate plausible but nonexistent package names at scale (Spracklen et al., 2025), which attackers register in advance ("slopsquatting") so that unverified AI-suggested dependencies resolve to malicious code.
    2. **Licensing Risks** — AI development involves diverse software and dataset licenses that impose different usage, distribution, and commercialization requirements. If not properly managed, they create legal and compliance exposure.
    3. **Vulnerable or Tampered Pre-Trained Models** — Model artifacts are difficult to inspect comprehensively, and static analysis alone cannot establish behavioral safety. A pre-trained model can contain hidden biases or backdoors introduced through poisoned datasets or direct tampering. Migrating away from unsafe serialization formats such as Python pickle, which can execute arbitrary code on load, reduces but does not eliminate this risk: a backdoor can be embedded directly in a model's computational graph and persist in formats widely considered safe, such as ONNX, and a crafted model file can exploit memory-corruption bugs in a format's native parser, as shown by heap overflows in llama.cpp's GGUF parsing (CVE-2024-23496) (Cisco Talos, 2024).
    4. **Weak Provenance and Unsigned Model Artifacts** — Published models carry no strong provenance assurances: Model Cards document a model but do not prove its origin, and a compromised or lookalike supplier account can publish a malicious model under a trusted name. When models, adapters, datasets, fine-tuned checkpoints, and conversion outputs are not signed or hash-pinned, an attacker can replace or silently alter artifacts in transit, in storage, or at the promotion boundary where automated pipelines accept artifacts into trusted environments, especially when pipelines resolve artifacts by a mutable reference (for example, a latest tag) instead of an immutable digest.
    5. **Vulnerable Adapters and Compromised Conversion, Merge, and Quantization Workflows** — LoRA adapters make fine-tuning modular and efficient, but a malicious adapter can compromise the integrity of the pre-trained base model, whether in collaborative model merge environments or on inference platforms that download and apply adapters to a deployed model. Model conversion and merge services can introduce malicious changes during transformation between formats, bypassing review controls. Quantization is a related transformation risk: model weights can be crafted so the full-precision model evaluates benignly while the quantized artifact exhibits attacker-chosen behavior (Egashira et al., 2025), so full-precision assurances do not transfer to the deployed quantized artifact.
    6. **On-Device LLM Supply-Chain Vulnerabilities** — LLMs shipped on devices add compromised manufacturing processes, exploitation of device OS or firmware vulnerabilities, and re-packaged applications with tampered models to the attack surface, making device integrity and firmware trust part of the LLM supply chain.
    7. **Unclear T&Cs and Data Privacy Policies** — Unclear terms and conditions (T&Cs) and data privacy policies of model operators can lead to sensitive application data being used for model training and subsequent exposure, and may create copyright risk from material provided by the model supplier.

=== ":material-shield-check-outline: Mitigations (7)"

    1. Carefully vet data sources and suppliers, including T&Cs and privacy policies, and only use trusted suppliers. Regularly review and audit supplier security and access, and re-assess on changes in their security posture or T&Cs.
    2. Apply the mitigations in the OWASP Top Ten's A06:2021 Vulnerable and Outdated Components: vulnerability scanning, management, and a patching policy that keeps the application on maintained versions of components, APIs, and underlying models. Apply the same controls to development environments with access to sensitive data, and verify that AI-suggested dependencies exist and are the intended package before adopting them.
    3. Apply AI red teaming and evaluations when selecting third-party models, focused on the use cases in scope, and continue in production with anomaly detection and adversarial robustness testing in MLOps and LLM pipelines to detect tampering and poisoning.
    4. Maintain an up-to-date, signed inventory of components using a Software Bill of Materials (SBOM), extended to models, adapters, and datasets with AI BOMs (AIBOMs) and ML SBOMs, evaluating options such as the OWASP CycloneDX ML-BOM (OWASP CycloneDX, n.d.) and the OWASP AIBOM project (OWASP GenAI Security Project, 2025). Track licenses in the same inventory and audit it regularly for compliance and transparency.
    5. Only use models from verifiable sources and compensate for weak provenance with third-party integrity checks, signing, and file hashes. Cryptographic model signing backed by a transparency log (for example, the OpenSSF Model Signing project and Sigstore) binds a model artifact to a signer identity (Open Source Security Foundation, 2025). Reproducible builds are not guaranteed for model training, and the Coalition for Secure AI (CoSAI) provides a maturity model for signing ML artifacts (OASIS Open, 2025). Signing proves integrity and origin, not safety (a validly signed model from a compromised or trusted-but-malicious supplier can still be backdoored), so combine it with immutable artifact references, provenance policy, policy-based release gates (for example, SLSA) (Open Source Security Foundation, n.d.), behavioral evaluation, and continuous validation of upstream model integrity. Similarly, use code signing for externally supplied code.
    6. Strictly monitor and audit collaborative model development environments, and treat model conversion and merge services as high-risk promotion points.
    7. Encrypt models deployed at the edge with integrity checks, use vendor attestation APIs to prevent tampered apps and models, and reject unrecognized firmware and untrusted device states.

=== ":material-sword-cross: Scenarios (8)"

    ??? example "Scenario #1"
        Compromised Packages and Serving Frameworks A compromised dependency reaches a model development or inference environment, as in the December 2022 PyTorch supply-chain attack, where a malicious torchtriton package on the PyPI registry shadowed the legitimate PyTorch-nightly dependency and exfiltrated data (PyTorch Foundation, 2022). The serving stack is part of the same attack surface: the ShadowRay attacks exploited the disputed CVE-2023-48022 (unauthenticated dashboards on production Ray servers) in the wild, later escalating into a self-propagating botnet across exposed clusters (Lumelsky & Elbaz, 2025), and in Ollama, CVE-2024-37032 allowed remote code execution through a malicious model manifest pulled from a registry (Wiz, 2024).

    ??? example "Scenario #2"
        Tampered Model Published to a Hub An attacker publishes a tampered model under a trusted-looking name, as demonstrated by the PoisonGPT proof-of-concept, in which a model with surgically modified parameters spread misinformation while evading detection by standard benchmark evaluation (Huynh & Hardouin, 2023). The same trust gap covers attacker fine-tunes that strip a popular model's safety features while preserving its performance on benign tasks (Zhan et al., 2023), any pre-trained model deployed without verification, and shared AI-as-a-service platforms, where researchers escaped an inference container via a malicious model to reach other customers' models and data (Tamari & Tzadik, 2024).

    ??? example "Scenario #3"
        Compromised Supplier LoRA Adapter An attacker infiltrates a third-party supplier and subtly alters a LoRA adapter that is later merged into a deployed LLM through a model-merge workflow. Once merged, the adapter provides a covert entry point into the system.

    ??? example "Scenario #4"
        Hijacked Model Conversion or Merge Service An attacker stages an attack through a model merge or format conversion service to compromise a publicly available model and inject malicious behavior, as shown by HiddenLayer's research on hijacking the Safetensors conversion bot on Hugging Face (HiddenLayer, 2024).

    ??? example "Scenario #5"
        Model Namespace Reuse An organization deploys a model from a public hub by referencing it solely by its Author/ModelName identifier. The original author deletes or transfers the account, freeing the namespace, and an attacker re-registers the same name and publishes a malicious model under the original path. Pipelines and managed model catalogs that resolve the model by name alone then pull the attacker's model, leading to remote code execution (Saraf & Balassiano, 2025).

    ??? example "Scenario #6"
        Scanner, Safe-Loader, and Safe-Format Bypass An organization gates third-party models behind a malware scanner and a loader option documented as safe against code execution. An attacker defeats both. Corrupted or compression-wrapped pickle streams execute their payload before the scanner reaches the broken byte, as in the nullifAI models found on Hugging Face (Zanki, 2025). Model scanners and safe-loader flags have had bypasses assigned CVEs, such as the PickleScan zero-days (Cohen, 2025) and torch.load with weights\_only (CVE-2025-32434) (GitHub Security Advisories, 2025). A ShadowLogic-style backdoor in the computational graph (Wickens et al., 2024) of a "safe" format like ONNX attaches no executable code for a serialization scanner to flag. Treat scanners and safe-loader flags as defense-in-depth layers rather than guarantees, alongside provenance verification and patched loaders and parsers.

    ??? example "Scenario #7"
        Compromised Build Pipeline for Model Artifacts An attacker compromises the CI/CD pipeline an organization uses to fine-tune and publish models, through a malicious build-workflow dependency, a stolen artifact-registry credential, or cache poisoning, as in the Ultralytics attack, where GitHub Actions cache injection published trojanized PyPI releases of a flagship AI library (Python Package Index, 2024), including a compromised "fix" release. This is the same build-time substitution seen in classical incidents such as the xz-utils backdoor and the Codecov breach. Because the backdoored artifact is built and signed by the organization's own release infrastructure, it passes downstream provenance checks, internal attestation, and supply-chain scanners that only flag externally sourced components.

    ??? example "Scenario #8"
        Reverse-Engineered Mobile App An attacker reverse-engineers a mobile app to replace the on-device model with a tampered version that leads users to scam sites, distributing the re-packaged app through social engineering.

## :material-cloud-outline: On Azure and AWS

- **Azure** <span class="tag tag--off">official</span> — [2. Supply-chain and Provenance](https://learn.microsoft.com/en-us/security/zero-trust/catalog-ai-defense-capabilities/supply-chain-provenance) <small>(via LLM03:2025)</small><br><small>Microsoft Zero Trust AI defense capability families.</small>
- **AWS** <span class="tag tag--off">official</span> — [2.1 Conduct threat modeling](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-security/best-practices-dev-practices.html#best-practices-2-threat-modeling) · [6.1 Use the AWS Security Reference Architecture for AI systems](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-security/best-practices-infrastructure.html#best-practices-6-sec-ref-arch) · [8.1 Implement comprehensive operational observability](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-security/best-practices-incident-response.html#best-practices-8-operational-observability) · [2.5 Perform static code analysis and maintain software bill of materials](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-security/best-practices-dev-practices.html#best-practices-2-static-code-analysis) · [2.7 Balance access control granularity with development efficiency](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-security/best-practices-dev-practices.html#best-practices-2-access-control-granularity) · … <small>(via LLM03:2025)</small><br><small>10 AWS Prescriptive Guidance practices mapped to LLM03:2025.</small>

Official = the vendor's own mapping; editorial = this guide's closest services. See [cloud mappings](../../cloud/index.md).

## :material-scale-balance: Compliance frameworks

| Framework | Controls |
|---|---|
| [NIST AI RMF 1.0](https://doi.org/10.6028/NIST.AI.100-1) | `GV-1.6` `MP-5.1` `MS-2.5` `MG-3.2` |
| [ISO/IEC 42001:2023](https://www.iso.org/standard/81230.html) | `A.10.1` `A.10.2` `A.6.1.2` `A.7.2` |
| [EU AI Act](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689) | `Art. 9` `Art. 17` `Art. 25` `Art. 53(1)(a)` |
| [MITRE ATLAS](https://atlas.mitre.org) | [`AML.T0056`](https://atlas.mitre.org/techniques/AML.T0056) [`AML.T0048`](https://atlas.mitre.org/techniques/AML.T0048) [`AML.T0018`](https://atlas.mitre.org/techniques/AML.T0018) |

103 mappings to 26 frameworks in the [OWASP GenAI Security crosswalk](https://genai-security-project.github.io/crosswalk/) v4.0.0, most of them unreviewed proposals. [Every framework, with CSV export](https://akashtalole.github.io/AI-OWASP/grc.html?tab=frameworks&risk=LLM04:2026) · [how the frameworks compare](../../governance/frameworks.md).

## :material-file-document-check-outline: OWASP Cheat Sheets

- [LLM Prompt Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [Secure AI/ML Model Ops](https://cheatsheetseries.owasp.org/cheatsheets/Secure_AI_Model_Ops_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [Secure Coding with AI](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [AI-Powered Advertising Systems Security](https://cheatsheetseries.owasp.org/cheatsheets/AI-Powered_Advertising_Systems_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>

## :material-link-variant: Related risks across OWASP lists

[LLM05:2026 · Data and Model Poisoning](llm05.md){ .chip .chip--llm } [ASI04 · Agentic Supply Chain Vulnerabilities](../../agentic/top10/asi04.md){ .chip .chip--agentic }

:material-map-marker-path: **MITRE ATLAS:** [`AML.T0010`](https://atlas.mitre.org/techniques/AML.T0010)

:material-bug-outline: **CVEs:** [`CVE-2023-48022`](https://nvd.nist.gov/vuln/detail/CVE-2023-48022) [`CVE-2024-23496`](https://nvd.nist.gov/vuln/detail/CVE-2024-23496) [`CVE-2024-37032`](https://nvd.nist.gov/vuln/detail/CVE-2024-37032) [`CVE-2025-32434`](https://nvd.nist.gov/vuln/detail/CVE-2025-32434)

<div class="page-nav" markdown>
[:material-arrow-left: LLM03:2026 Excessive Agency](llm03.md){ .md-button } [:material-view-grid-outline: All LLM Top 10 (2026)](index.md){ .md-button } [LLM05:2026 Data and Model Poisoning :material-arrow-right:](llm05.md){ .md-button }
</div>

!!! quote "Source"
    Extracted from **[OWASP Top 10 for LLM Applications 2026](https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/)**, pages 27–32 ([PDF](https://genai.owasp.org/download/56857/#page=27)) — OWASP GenAI Security Project, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Text was extracted automatically; consult the original for figures and tables.
