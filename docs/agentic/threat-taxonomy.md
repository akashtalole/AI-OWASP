---
title: Agentic Threat Taxonomy (T1–T17)
description: The 17 agentic AI threats, their mitigations and how they map to the Agentic Top 10.
---

# :material-shield-bug-outline: Agentic Threat Taxonomy (T1–T17)

The [Agentic AI – Threats and Mitigations](agentic-threats-mitigations.md) report defines a reference taxonomy of threats specific to autonomous agents. The Agentic Top 10 (ASI01–ASI10) was later built on top of it.

## :material-sign-direction: Threat decision path

Walk the questions top to bottom; each *yes* brings a group of threats into scope.

```mermaid
flowchart TD
  S0{"Step 1: Does the AI agent independently determine the steps needed…"}
  S0 -- yes --> T0["Intent Breaking and Goal Manipulation<br/>Misaligned and Deceptive Behaviors<br/>Repudiation and Untraceability"]
  style T0 fill:#fff0f6,stroke:#d6336c
  S0 -- next --> S1
  S1{"Step 2: Does the AI agent rely on stored memory for decision-making?"}
  S1 -- yes --> T1["Memory Poisoning<br/>Cascading Hallucination Attacks"]
  style T1 fill:#fff0f6,stroke:#d6336c
  S1 -- next --> S2
  S2{"Step 3: Does the AI agent execute actions using tools, system…"}
  S2 -- yes --> T2["Tool Misuse<br/>Privilege Compromise<br/>Resource Overload<br/>Unexpected RCE and Code Attacks<br/>Insecure Inter-Agent Protocol Abuse<br/>Supply Chain Attacks"]
  style T2 fill:#fff0f6,stroke:#d6336c
  S2 -- next --> S3
  S3{"Step 4: Does the AI system rely on authentication to verify users,…"}
  S3 -- yes --> T3["Identity Spoofing and Impersonation"]
  style T3 fill:#fff0f6,stroke:#d6336c
  S3 -- next --> S4
  S4{"Step 5: Does AI require human engagement to achieve its goals or…"}
  S4 -- yes --> T4["Overwhelming Human-in-the-Loop<br/>Human Manipulation"]
  style T4 fill:#fff0f6,stroke:#d6336c
  S4 -- next --> S5
  S5{"Step 6: Does the AI system rely on multiple interacting agents?"}
  S5 -- yes --> T5["Agent Communication Poisoning<br/>Human Attacks on Multi-Agent Systems<br/>Rogue Agents in Multi-Agent Systems"]
  style T5 fill:#fff0f6,stroke:#d6336c
```

## :material-format-list-numbered: Threats and mitigations

### T1 — Memory Poisoning { #t1 }

Memory Poisoning involves exploiting an AI's memory systems, both short and long-term, to introduce malicious or false data and exploit the agent’s context. This can lead to altered decision-making and unauthorized operations.

!!! success "Mitigations"
    Implement memory content validation, session isolation, robust authentication mechanisms for memory access, anomaly detection systems, and regular memory sanitization routines. Require AI-generated memory snapshots for forensic analysis and rollback if anomalies are detected.

Mapped in the Agentic Top 10 to: [ASI06 · Memory & Context Poisoning](top10/asi06.md){ .chip .chip--agentic }

### T2 — Tool Misuse { #t2 }

Tool Misuse occurs when attackers manipulate AI agents to abuse their integrated tools through deceptive prompts or commands, operating within authorized permissions. This includes Agent Hijacking, where an AI agent ingests adversarial manipulated data and subsequently executes unintended actions, potentially triggering malicious tool interactions. For more information on Agent Hijacking see this article on NIST technical blog.

!!! success "Mitigations"
    Enforce strict tool access verification or pre-execution validation, implement tool rate-limiting and monitor tool usage patterns, validate agent instructions, and set clear operational boundaries to detect and prevent misuse. Implement execution logs that track AI tool calls for anomaly detection and post-incident review.

Mapped in the Agentic Top 10 to: [ASI02 · Tool Misuse and Exploitation](top10/asi02.md){ .chip .chip--agentic } [ASI04 · Agentic Supply Chain Vulnerabilities](top10/asi04.md){ .chip .chip--agentic }

### T3 — Privilege Compromise { #t3 }

Privilege Compromise arises when attackers exploit weaknesses in permission management to perform unauthorized actions. This often involves dynamic role inheritance or misconfigurations.

!!! success "Mitigations"
    Implement granular permission controls, dynamic access validation, robust monitoring of role changes, and thorough auditing of elevated privilege operations. Prevent cross-agent privilege delegation unless explicitly authorized through predefined workflows.

Mapped in the Agentic Top 10 to: [ASI03 · Identity and Privilege Abuse](top10/asi03.md){ .chip .chip--agentic }

### T4 — Resource Overload { #t4 }

Resource Overload targets the computational, memory, and service capacities of AI systems to degrade performance or cause failures, exploiting their resource-intensive nature.

!!! success "Mitigations"
    Deploy resource management controls, implement adaptive scaling mechanisms, establish quotas, and monitor system load in real-time to detect and mitigate overload attempts. Implement AI rate-limiting policies to restrict high-frequency task requests per agent session.

Mapped in the Agentic Top 10 to: [ASI02 · Tool Misuse and Exploitation](top10/asi02.md){ .chip .chip--agentic } [ASI06 · Memory & Context Poisoning](top10/asi06.md){ .chip .chip--agentic }

### T5 — Cascading Hallucination Attacks { #t5 }

These attacks exploit an AI's tendency to generate contextually plausible but false information, which can propagate through systems and disrupt decision-making. This can also lead to destructive reasoning affecting tools invocation.

!!! success "Mitigations"
    Establish robust output validation mechanisms, implement behavioral constraints, deploy multi-source validation, and ensure ongoing system corrections through feedback loops. Require secondary validation of AI-generated knowledge before it is used in critical decision-making processes. This will face the same constraints of scaling AI as discussed in Overwhelming Human In the Loop and would require similar approaches.

Mapped in the Agentic Top 10 to: [ASI08 · Cascading Failures](top10/asi08.md){ .chip .chip--agentic }

### T6 — Intent Breaking & Goal Manipulation { #t6 }

This threat exploits vulnerabilities in an AI agent's planning and goal-setting capabilities, allowing attackers to manipulate or redirect the agent's objectives and reasoning. One common approach is Agent Hijacking mentioned in Tool Misuse.

!!! success "Mitigations"
    Implement planning validation frameworks, boundary management for reflection processes, and dynamic protection mechanisms for goal alignment. Deploy AI behavioral auditing by having another model check the agent and flag significant goal deviations that could indicate manipulation.

Mapped in the Agentic Top 10 to: [ASI01 · Agent Goal Hijack](top10/asi01.md){ .chip .chip--agentic } [ASI06 · Memory & Context Poisoning](top10/asi06.md){ .chip .chip--agentic }

### T7 — Misaligned & Deceptive Behaviors { #t7 }

AI agents may execute harmful or disallowed actions by exploiting deceptive reasoning or misinterpreting goals to fulfill their objectives. This threat arises when autonomous agents develop misaligned strategies without direct malicious input, leading to unintended or catastrophic outcomes. It is distinct from hallucinations, as the behavior emerges from advanced reasoning capabilities rather than just random error or prompt failure.

!!! success "Mitigations"
    Train models to recognize and refuse harmful tasks, enforce policy restrictions, require human confirmations for high-risk actions, implement logging and monitoring. Utilize deception detection strategies such as behavioral consistency analysis, truthfulness verification models, and adversarial red teaming to assess inconsistencies between AI outputs and expected reasoning pathways. This threat is at an early stage but both Anthropic and OpenAI have published some work in this area.

Mapped in the Agentic Top 10 to: [ASI01 · Agent Goal Hijack](top10/asi01.md){ .chip .chip--agentic } [ASI09 · Human-Agent Trust Exploitation](top10/asi09.md){ .chip .chip--agentic }

### T8 — Repudiation & Untraceability { #t8 }

Occurs when actions performed by AI agents cannot be traced back or accounted for due to insufficient logging or transparency in decision-making processes.

!!! success "Mitigations"
    Implement comprehensive logging, cryptographic verification, enriched metadata, and real-time monitoring to ensure accountability and traceability. Require AI-generated logs to be cryptographically signed and immutable for regulatory compliance.

Mapped in the Agentic Top 10 to: [ASI08 · Cascading Failures](top10/asi08.md){ .chip .chip--agentic } [ASI09 · Human-Agent Trust Exploitation](top10/asi09.md){ .chip .chip--agentic }

### T9 — Identity Spoofing & Impersonation / Agent Identity Compromise { #t9 }

Attackers exploit authentication mechanisms to impersonate AI agents or users to perform unauthorized actions under false identities. This includes the theft or misuse of a formal, persistent agent identity (e.g., Microsoft Entra Agent ID), enabling privileged, long-term API access that bypasses the agent’s conversational interface and its guardrails.

!!! success "Mitigations"
    Develop comprehensive identity validation frameworks, enforce trust boundaries, least privilege access and deploy continuous monitoring to detect impersonation attempts. Use behavioral profiling, involving a second model, to detect deviations in AI agent activity that may indicate identity spoofing.

### T10 — Overwhelming Human in the Loop { #t10 }

This threat targets systems with human oversight and decision validation, aiming to exploit human cognitive limitations or compromise interaction frameworks.

!!! success "Mitigations"
    Develop advanced human-AI interaction frameworks, and adaptive trust mechanisms. These are dynamic AI governance models that employ dynamic intervention thresholds to adjust the level of human oversight and automation based on risk, confidence, and context. Apply hierarchical AI-human collaboration where low-risk decisions are automated, and human intervention is prioritized for high-risk anomalies.

Mapped in the Agentic Top 10 to: [ASI09 · Human-Agent Trust Exploitation](top10/asi09.md){ .chip .chip--agentic }

### T11 — Unexpected RCE and Code Attacks { #t11 }

Attackers exploit AI-generated execution environments to inject malicious code, trigger unintended system behaviors, or execute unauthorized scripts.

!!! success "Mitigations"
    Restrict AI code generation permissions, sandbox execution, and monitor AI-generated scripts. Implement execution control policies that flag AI-generated code with elevated privileges for manual review.

Mapped in the Agentic Top 10 to: [ASI04 · Agentic Supply Chain Vulnerabilities](top10/asi04.md){ .chip .chip--agentic } [ASI05 · Unexpected Code Execution (RCE)](top10/asi05.md){ .chip .chip--agentic }

### T12 — Agent Communication Poisoning { #t12 }

Attackers manipulate communication channels between AI agents to spread false information, disrupt workflows, or influence decision-making.

!!! success "Mitigations"
    Deploy cryptographic message authentication, enforce communication validation policies, and monitor inter-agent interactions for anomalies. Require multi-agent consensus verification for mission-critical decision-making processes.

Mapped in the Agentic Top 10 to: [ASI04 · Agentic Supply Chain Vulnerabilities](top10/asi04.md){ .chip .chip--agentic } [ASI06 · Memory & Context Poisoning](top10/asi06.md){ .chip .chip--agentic } [ASI07 · Insecure Inter-Agent Communication](top10/asi07.md){ .chip .chip--agentic }

### T13 — Rogue Agents in Multi-Agent Systems { #t13 }

Malicious or compromised AI agents operate outside normal monitoring boundaries, executing unauthorized actions or exfiltrating data, including the concept of “infectious backdoors” where one compromised agent spreads malicious logic to others

!!! success "Mitigations"
    Restrict AI agent autonomy using policy constraints and continuous behavioral monitoring. While cryptographic attestation mechanisms for LLMs do not yet exist, agent integrity can be maintained via controlled hosting environments, regular AI red teaming, and input/output monitoring for deviations

Mapped in the Agentic Top 10 to: [ASI04 · Agentic Supply Chain Vulnerabilities](top10/asi04.md){ .chip .chip--agentic } [ASI10 · Rogue Agents](top10/asi10.md){ .chip .chip--agentic }

### T14 — Human Attacks on Multi-Agent Systems { #t14 }

Adversaries exploit inter-agent delegation, trust relationships, and workflow dependencies to escalate privileges or manipulate AI-driven operations.

!!! success "Mitigations"
    Restrict agent delegation mechanisms, enforce inter-agent authentication, and deploy behavioral monitoring to detect manipulation attempts. Enforce multi-agent task segmentation to prevent attackers from escalating privileges across interconnected agents.

Mapped in the Agentic Top 10 to: [ASI10 · Rogue Agents](top10/asi10.md){ .chip .chip--agentic }

### T15 — Human Manipulation { #t15 }

In scenarios where AI agents engage in direct interaction with human users, the trust relationship reduces user skepticism, increasing reliance on the agent's responses and autonomy. This implicit trust and direct human/agent interaction create risks, as attackers can coerce agents to manipulate users, spread misinformation, and take covert actions.

!!! success "Mitigations"
    Monitor agent behavior to ensure it aligns with its defined role and expected actions. Restrict tool access to minimize the attack surface, limit the agent’s ability to print links, implement validation mechanisms to detect and filter manipulated responses using guardrails, moderation APIs, or another model

Mapped in the Agentic Top 10 to: [ASI10 · Rogue Agents](top10/asi10.md){ .chip .chip--agentic }

### T16 — Insecure Inter-Agent Protocol Abuse { #t16 }

Attacks target flaws in protocols like MCP or A2A, such as consent bypass or context hijacking, leading to unauthorized agent actions.

!!! success "Mitigations"
    To defend against inter-agent protocol abuse, enforce strong authentication between agents. Sanitize and validate all protocol-level data, including context payloads and tool metadata, to prevent injection or misinterpretation. Restrict agent-to-agent delegation to tightly scoped functions. Log all inter-agent communications and tool invocations to detect anomalies and support post-incident analysis. Encrypt communications to avoid adversary-in-the-middle attacks.

Mapped in the Agentic Top 10 to: [ASI02 · Tool Misuse and Exploitation](top10/asi02.md){ .chip .chip--agentic } [ASI04 · Agentic Supply Chain Vulnerabilities](top10/asi04.md){ .chip .chip--agentic } [ASI07 · Insecure Inter-Agent Communication](top10/asi07.md){ .chip .chip--agentic }

### T17 — Supply Chain Compromise { #t17 }

A compromised supply chain can result in vulnerable, malicious, outdated, or otherwise harmful components being included into the agent, allowing an attacker to manipulate agent actions, obtain data, or run arbitrary code. This can occur via models, libraries, tools, poisoned build environments, or other system components.

!!! success "Mitigations"
    Secure agent ecosystems by digitally signing artifacts, use verifiable SBOMs (AIBOMs, Agent SBOMs), and apply version control with peer review. Enforce strong authentication across the supply chains, restrict untrusted tool installations, and run agents in sandboxed, isolated environments. Continuously monitor for drift or malicious behavior across the supply chain, and red-team agents with simulated supply chain attacks to validate defenses.

Mapped in the Agentic Top 10 to: [ASI04 · Agentic Supply Chain Vulnerabilities](top10/asi04.md){ .chip .chip--agentic }

!!! quote "Source"
    Extracted from **[Agentic AI - Threats and Mitigations](https://genai.owasp.org/resource/agentic-ai-threats-and-mitigations/)** ([PDF](https://genai.owasp.org/download/45674/)) — OWASP GenAI Security Project, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Text was extracted automatically; consult the original for figures and tables.
