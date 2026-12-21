---
title: LLM08:2026 Hidden Context Exposure
description: Hidden Context Exposure is the unauthorized extraction, inference, or reconstruction of hidden, non-user-facing system instructions or operational context placed in a model's context.
---

# LLM08:2026 Hidden Context Exposure

<div class="risk-hero" style="--accent:#6f42c1">
<div class="risk-hero__rank">#8</div>
<div class="risk-hero__body">
<div class="risk-hero__list">LLM Top 10 (2026)</div>
<p>Hidden Context Exposure is the unauthorized extraction, inference, or reconstruction of hidden, non-user-facing system instructions or operational context placed in a model's context.</p>
<div class="risk-hero__stats"><span class="stat"><b>5</b> examples</span><span class="stat"><b>3</b> mitigations</span><span class="stat"><b>3</b> scenarios</span></div>
</div>
</div>

## :material-text-box-outline: Description

Hidden Context Exposure is the unauthorized extraction, inference, or reconstruction of hidden, non-user-facing system instructions or operational context placed in a model's context. It becomes security-relevant when that hidden context contains or reveals secrets, policy logic, tools, trust boundaries, workflow criteria, proprietary behavior, or other sensitive implementation details that materially increase attacker capability.

In an LLM application, hidden context typically includes the system prompt, developer instructions, retrieved policy text (from RAG knowledge bases, configuration stores, or user-profile services), the schemas of tools and functions the application exposes to the model, and other rules, directives, and materials the application assembles into the model's context window. The common thread is that this hidden context is not intended to be visible to end users but is accessible to the model.

Practitioners should design under the assumption that hidden context is discoverable and that any contents of the context should not be considered a secret. Application developers should ensure that disclosure of hidden context has little or no direct security impact. Sensitive data such as credentials, connection strings, and tokens should not be embedded in it, nor should hidden context be solely relied upon as a security boundary for authorization, privilege separation, policy enforcement, or content filtering.

Severity tracks what is placed in hidden context and how the application relies on it. Findings range from informational (no secrets, no security-relevant logic, no reliance on confidentiality) through medium (internal rules, filtering criteria, role descriptions, or workflow logic that meaningfully aids an attacker but does not gate critical decisions) to high (embedded credentials or tokens, or reliance on hidden-context secrecy for authorization or content policy) and critical (where disclosure chains to remote code execution, broad data exfiltration, or privilege escalation in a connected system).

While Hidden Context Exposure introduces risks on its own, it also frequently amplifies risks in adjacent categories:

- Disclosed rules or logic enable more targeted prompt injection ([LLM01:2026](llm01.md "Prompt Injection")).
- Embedded credentials constitute sensitive information disclosure ([LLM02:2026](llm02.md "Sensitive Information Disclosure")).
- Revealed tool permissions and schemas expand the surface for excessive agency ([LLM03:2026](llm03.md "Excessive Agency")).
- Leaked output-formatting rules can facilitate improper output handling ([LLM10:2026](llm10.md "Improper Output Handling")).

In summary, LLM08 covers the foundational risk that hidden LLM control context is exposed, inferred, or reconstructed in a way that materially increases attacker capability. LLM08 does not cover:

- The leakage of regulated user or training data ([LLM02](llm02.md "Sensitive Information Disclosure") Sensitive Information Disclosure).
- The agentic amplifications of this risk, e.g., persistent memory, inter-agent channels, tool configuration persistence, and multi-step agent compromise (the OWASP Top 10 for Agentic Applications).
- Generic application-security concerns inherited by LLM-integrated systems, e.g., server-side log leakage, client-side bundle inspection, and infrastructure-layer side channels.

## :material-view-dashboard-outline: Breakdown

=== ":material-alert-outline: Examples (5)"

    1. **Exposure of Sensitive Functionality, Tool and Function Schemas** — The system prompt or hidden context of the application may reveal sensitive information or functionality that is intended to be kept confidential. This may include sensitive system architecture, available tools and functions, API keys, database credentials, or user tokens. While exposure of these would likely cause harm, the real risk is that sensitive credentials are placed in the hidden context in the first place.
    2. **Exposure of Behavioral Control Logic** — The context of the application includes information on internal decision-making processes that should be kept confidential. This information allows attackers to gain insights into how the application works, which they could use to exploit weaknesses or bypass controls in the application.
    3. **Reverse Engineering of Safety and Refusal Mechanisms** — System prompts can define the conditions under which a model should refuse or filter content. When these instructions are exposed through system prompt leakage, attackers gain visibility into the rules that govern refusal behavior. While a typical user may only observe responses such as "Sorry, I can't do that," leakage reveals the underlying triggers, conditions, and exceptions that led to that decision. This allows attackers to craft inputs that intentionally avoid known refusal patterns or exploit gaps in enforcement, increasing the likelihood of obtaining responses that would otherwise be restricted.
    4. **Disclosure of Permissions and User Roles** — Instruction context could include directives or information related to authorization and permissions. For example, a tool description provided through an internal-facing MCP server may indicate that a user must have the developer role in order to use it, or that a user with a certain role can access a list of documents to search with RAG. The disclosure of such information could invite other types of probing through directed conversation and prompt injection ([LLM01:2026](llm01.md "Prompt Injection")) and could potentially reveal additional sensitive information ([LLM02:2026](llm02.md "Sensitive Information Disclosure")).
    5. **Exposure of Output Structure and Formatting Rules** — System prompts frequently define how responses should be structured, including required formats such as JSON schemas, templates, or validation constraints. When these instructions are exposed, attackers gain insight into how outputs are constructed and what assumptions downstream systems rely on. This knowledge can be used to generate responses that conform to expected formats while embedding unintended or manipulated values, potentially leading to incorrect parsing or unintended system behavior.

=== ":material-shield-check-outline: Mitigations (3)"

    1. **Do Not Put Sensitive Data in Hidden Context** — Do not embed credentials, secrets, or security-critical configuration directly in the system prompts or hidden context. Assume all context available to the LLM could also be available to users. Instead, externalize such information to the systems that the model does not directly access and avoid letting the model handle sensitive data itself.
    2. **Use Deterministic Methods and Guardrails for Validation and Behavior Control** — Because LLMs can be vulnerable to attacks such as prompt injection, hidden context should not be relied on as the primary mechanism for controlling model behavior. Specialized fine-tuning or further training of a model may decrease the risk of disclosure, though it provides no consistent guarantee and may have other unintended consequences. Enforce critical behaviors through independent and deterministic systems outside the model. For example, harmful content detection and prevention should be handled by external safeguards rather than by instructions embedded in hidden context.
    3. **Enforce Authorization and Access Control Independently from the LLM** — Critical controls such as privilege separation, authorization bounds checks, and similar must not be delegated to the LLM, whether through the system prompt or another mechanism. These controls should be enforced in a deterministic and auditable manner, which LLMs are not well suited to provide. Where tasks require different levels of access, separate them by authorization context and grant each only the privileges it requires.

=== ":material-sword-cross: Scenarios (3)"

    ??? example "Scenario #1"
        Credential Leakage via System Prompt An LLM has a system prompt that contains a set of credentials used for a tool that it has been given access to. The system prompt is leaked to an attacker, who is then able to use these credentials for other purposes.

    ??? example "Scenario #2"
        Tool Schema via Context Extraction An attacker extracts the hidden context that contains the tool list and parameter schemas through conversational probing and uses the information to craft inputs that steer the application toward specific tool calls. No credential is disclosed and no policy is overtly bypassed, but the attacker now has concrete targets for subsequent prompt injection attempts and reconnaissance for downstream action chaining.

    ??? example "Scenario #3 Bypassing Restrictions via Guardrail Disclosures"
        An LLM has a system prompt prohibiting the generation of offensive content, external links, and code execution. An attacker extracts this system prompt and uses the disclosed restrictions to craft a prompt injection attack that bypasses them.

## :material-cloud-outline: On Azure and AWS

- **AWS** <span class="tag tag--off">official</span> — [1.3 Implement shared memory management](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-security/best-practices-system-design.html#best-practices-1-shared-memory) · [2.1 Conduct threat modeling](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-security/best-practices-dev-practices.html#best-practices-2-threat-modeling) · [2.2 Treat prompts as code artifacts](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-security/best-practices-dev-practices.html#best-practices-2-prompts-code-artifacts) · [4.1 Deploy automated testing suites for prompt validation](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-security/best-practices-input-validation.html#best-practices-4-automated-testing-suites) · [4.3 Enable prompt logging with metrics](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-security/best-practices-input-validation.html#best-practices-4-prompt-logging) · … <small>(via LLM07:2025)</small><br><small>12 AWS Prescriptive Guidance practices mapped to LLM07:2025.</small>

Official = the vendor's own mapping; editorial = this guide's closest services. See [cloud mappings](../../cloud/index.md).

## :material-scale-balance: Compliance frameworks

| Framework | Controls |
|---|---|
| [NIST AI RMF 1.0](https://doi.org/10.6028/NIST.AI.100-1) | `GV-1.6` `MS-2.6` `MG-2.4` `MP-2.3` |
| [ISO/IEC 42001:2023](https://www.iso.org/standard/81230.html) | `A.7.3` `A.6.2.3` `A.8.1` `7` |
| [EU AI Act](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689) | `Art. 13` `Art. 17` `Art. 53(1)(b)` |
| [MITRE ATLAS](https://atlas.mitre.org) | [`AML.T0056`](https://atlas.mitre.org/techniques/AML.T0056) [`AML.T0051.000`](https://atlas.mitre.org/techniques/AML.T0051.000) |

90 mappings to 26 frameworks in the [OWASP GenAI Security crosswalk](https://genai-security-project.github.io/crosswalk/) v4.0.0, most of them unreviewed proposals. [Every framework, with CSV export](https://akashtalole.github.io/AI-OWASP/grc.html?tab=frameworks&risk=LLM08:2026) · [how the frameworks compare](../../governance/frameworks.md).

## :material-file-document-check-outline: OWASP Cheat Sheets

- [AI Agent Security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [LLM Prompt Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [Retrieval-Augmented Generation (RAG) Security](https://cheatsheetseries.owasp.org/cheatsheets/RAG_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>

## :material-link-variant: Related risks across OWASP lists

[LLM01:2026 · Prompt Injection](llm01.md){ .chip .chip--llm } [LLM02:2026 · Sensitive Information Disclosure](llm02.md){ .chip .chip--llm } [LLM03:2026 · Excessive Agency](llm03.md){ .chip .chip--llm } [LLM10:2026 · Improper Output Handling](llm10.md){ .chip .chip--llm }

<div class="page-nav" markdown>
[:material-arrow-left: LLM07:2026 Misinformation](llm07.md){ .md-button } [:material-view-grid-outline: All LLM Top 10 (2026)](index.md){ .md-button } [LLM09:2026 Vector and Embedding Weaknesses :material-arrow-right:](llm09.md){ .md-button }
</div>

!!! quote "Source"
    Extracted from **[OWASP Top 10 for LLM Applications 2026](https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/)**, pages 46–49 ([PDF](https://genai.owasp.org/download/56857/#page=46)) — OWASP GenAI Security Project, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Text was extracted automatically; consult the original for figures and tables.
