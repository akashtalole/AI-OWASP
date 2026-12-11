---
title: SDLC wayfinder for AI security
description: OWASP projects mapped to the software development life cycle, with the OWASP AI security resources for each stage, and use cases for securing AI-generated code end to end.
---

# :material-sign-direction: SDLC wayfinder

<p class="lead" style="--accent:#1f3c88">OWASP's <a href="https://owasp.org/projects">Application Security Wayfinder</a> maps its projects to the stages of the SDLC (from the <a href="https://owasp.org/projects/integration-standards">Integration Standards Project</a>). Each stage below lists those projects and, beside them, the OWASP AI security resources that belong there.</p>

[:material-view-dashboard-variant-outline: Open the interactive wayfinder](https://akashtalole.github.io/AI-OWASP/sdlc.html){ .md-button .md-button--primary }

!!! tip "Securing code written by AI agents"
    Six use cases, from an IDE assistant to autonomous agents and CI bots, with the controls for each stage and the failures they stop: [jump to the use cases](#secure-ai-generated-code-end-to-end).

```mermaid
flowchart LR
  R[Requirements] --> D[Design] --> I[Implementation] --> V[Verification] --> P[Policy gap evaluation]
  P -. after N iterations .-> R
  O[Operation] -. iterate .-> R
  C((OpenCRE.org)) --- R & D & I & V
  T[Training and education] --- C
  M[Metrics] --- C
  click C "https://www.opencre.org/"
  style R fill:#1f3c88,color:#fff,stroke:none
  style D fill:#1f3c88,color:#fff,stroke:none
  style I fill:#1f3c88,color:#fff,stroke:none
  style V fill:#1f3c88,color:#fff,stroke:none
  style P fill:#1f3c88,color:#fff,stroke:none
```

## Requirements

<div class="grid cards" markdown>

-   **Requirements** <small>OWASP AppSec</small>

    ---

    [Security RAT](https://owasp.org/projects/securityrat) · [SKF](https://owasp.org/projects) · [MSVS](https://owasp.org/projects/mobile-application-security) · [ASVS](https://owasp.org/projects/asvs)

-   **AI security** <small>editorial</small>

    ---

    [LLM Top 10 (2026)](llm/2026/index.md) · [Agentic Top 10 (2026)](agentic/top10/index.md) · [MCP Top 10 (2025)](mcp/top10/index.md) · [Agentic Skills Top 10](agentic/skills/index.md) · [Data Security Risks (DSGAI 2026)](data-security/dsgai/index.md) · [AIVSS (AI risk scoring)](https://aivss.owasp.org/)

</div>

## Design

<div class="grid cards" markdown>

-   **Threat Modeling** <small>OWASP AppSec</small>

    ---

    [Threat Dragon](https://owasp.org/projects/threat-dragon) · [PyTM](https://owasp.org/projects/pytm) · [Threat Modeling Talks](https://owasp.org/projects/threat-modeling-project) · [Cornucopia](https://owasp.org/projects/cornucopia)

-   **AI security** <small>editorial</small>

    ---

    [Explorer risk board](https://akashtalole.github.io/AI-OWASP/board.html) · [Explorer threat-model builder](https://akashtalole.github.io/AI-OWASP/assess.html) · [Agentic Threats & Mitigations](agentic/agentic-threats-mitigations.md) · [Multi-Agent Threat Modeling](agentic/multi-agent-threat-modeling.md) · [Securing Agentic Apps v2](agentic/securing-agentic-apps-v2.md) · [Agent Name Service (ANS)](agentic/agent-name-service.md) · [Threat Modeling cheat sheet](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html)

</div>

## Implementation

<div class="grid cards" markdown>

-   **Docs** <small>OWASP AppSec</small>

    ---

    [Proactive Controls](https://owasp.org/projects/proactive-controls) · [Go SCP](https://owasp.org/projects/go-secure-coding-practices-guide) · [CheatSheet Series](https://owasp.org/projects/cheat-sheet-series)

-   **Dependencies** <small>OWASP AppSec</small>

    ---

    [Dependency Check](https://owasp.org/projects/dependency-check) · [Dependency Track](https://owasp.org/projects/dependency-track) · [CycloneDX](https://owasp.org/projects/cyclonedx-ecma-424)

-   **Secure Libraries** <small>OWASP AppSec</small>

    ---

    [Secure Headers](https://owasp.org/projects/secure-headers-project) · [ESAPI](https://owasp.org/projects/enterprise-security-api-esapi) · [CSRFGuard](https://owasp.org/projects/csrfguard)

-   **AI security** <small>editorial</small>

    ---

    [Secure MCP Server Development](mcp/mcp-secure-server-dev.md) · [Using Third-Party MCP Servers](mcp/mcp-third-party-cheatsheet.md) · [Data Security BP v2 - Part 1](data-security/data-security-bp-v2-part1.md) · [AI Agent Security cheat sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) · [LLM Prompt Injection Prevention cheat sheet](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) · [MCP (Model Context Protocol) Security cheat sheet](https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html) · [Retrieval-Augmented Generation (RAG) Security cheat sheet](https://cheatsheetseries.owasp.org/cheatsheets/RAG_Security_Cheat_Sheet.html) · [Secure Coding with AI cheat sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html) · [Secure AI/ML Model Ops cheat sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secure_AI_Model_Ops_Cheat_Sheet.html) · [AIBOM (AI bill of materials)](https://genai.owasp.org/resource/owasp-aibom-generator/) · [Explorer control families](https://akashtalole.github.io/AI-OWASP/controls.html) · [Explorer cloud controls (Azure / AWS)](https://akashtalole.github.io/AI-OWASP/cloud.html)

</div>

## Verification

<div class="grid cards" markdown>

-   **Guides** <small>OWASP AppSec</small>

    ---

    [WSTG](https://owasp.org/projects/web-security-testing-guide) · [MSTG](https://owasp.org/projects/mobile-application-security)

-   **Tools** <small>OWASP AppSec</small>

    ---

    [Code Pulse](https://owasp.org/projects/code-pulse) · [OWTF](https://owasp.org/projects/owtf) · [Amass](https://owasp.org/projects/amass) · [Nettacker](https://owasp.org/projects/nettacker)

-   **Frameworks** <small>OWASP AppSec</small>

    ---

    [Glue](https://owasp.org/projects) · [Dracon](https://owasp.org/projects)

-   **Vulnerability Management** <small>OWASP AppSec</small>

    ---

    [Defect Dojo](https://owasp.org/projects/defectdojo)

-   **AI security** <small>editorial</small>

    ---

    [GenAI Red Teaming Guide](red-teaming/red-teaming-guide.md) · [GenAI Red Teaming Manual](red-teaming/red-teaming-manual.md) · [Red Team Vendor Evaluation](red-teaming/red-team-vendor-eval.md) · [LLM Exploit Generation](red-teaming/exploit-generation-v2.md) · [AI Testing Guide](https://owasp.org/projects/ai-testing-guide)

</div>

## Policy Gap Evaluation

<div class="grid cards" markdown>

-   **Guides** <small>OWASP AppSec</small>

    ---

    [SAMM](https://owasp.org/projects/samm) · [ASVS](https://owasp.org/projects/asvs) · [MASVS](https://owasp.org/projects/mobile-application-security)

-   **AI security** <small>editorial</small>

    ---

    [Cybersecurity & Governance Checklist](governance/governance-checklist.md) · [AIUC-1 Agentic Crosswalk](agentic/aiuc1-agentic-crosswalk.md) · [Crosswalk between the AI lists](crosswalk.md)

</div>

## Operation

<div class="grid cards" markdown>

-   **Runtime protection** <small>OWASP AppSec</small>

    ---

    [Coraza](https://owasp.org/projects/coraza-web-application-firewall) · [ModSecurity CRS](https://owasp.org/projects/modsecurity)

-   **AI security** <small>editorial</small>

    ---

    [GenAI Incident Response](governance/incident-response-guide.md) · [State of Agentic Security](agentic/state-of-agentic-security.md) · [Agentic exploits and incidents](agentic/incidents.md)

</div>

## Culture Building & Process Maturing

<div class="grid cards" markdown>

-   **Programmes** <small>OWASP AppSec</small>

    ---

    [Security Champions Playbook](https://owasp.org/projects/security-champions-guide) · [MASVS](https://owasp.org/projects/mobile-application-security) · [SAMM](https://owasp.org/projects/samm) · [ASVS](https://owasp.org/projects/asvs)

-   **AI security** <small>editorial</small>

    ---

    [Cybersecurity & Governance Checklist](governance/governance-checklist.md) · [OWASP AI Exchange](https://owaspai.org/)

</div>

## Training / Education

<div class="grid cards" markdown>

-   **Learn and practise** <small>OWASP AppSec</small>

    ---

    [Juice Shop](https://owasp.org/projects/juice-shop) · [API Top 10](https://owasp.org/projects/api-security-project) · [Top 10](https://owasp.org/projects/top-ten) · [WebGoat](https://owasp.org/projects/webgoat) · [Snakes & Ladders](https://owasp.org/projects/snakes-and-ladders) · [PyGoat](https://owasp.org/projects/pygoat) · [Mobile Top 10](https://owasp.org/projects/mobile-top-10) · [Wrong Secrets](https://owasp.org/projects/wrongsecrets) · [Security Shepherd](https://owasp.org/projects/security-shepherd)

-   **AI security** <small>editorial</small>

    ---

    [FinBot agentic AI CTF](https://genai.owasp.org/resource/finbot-agentic-ai-capture-the-flag-ctf-application/) · [Explorer system types](https://akashtalole.github.io/AI-OWASP/index.html) · [All AI top 10 lists on one page](cheatsheet.md) · [ML Security Top 10](https://owasp.org/www-project-machine-learning-security-top-10/)

</div>

## Metrics

<div class="grid cards" markdown>

-   **AI security** <small>editorial</small>

    ---

    [AIVSS (AI risk scoring)](https://aivss.owasp.org/) · [State of Agentic Security](agentic/state-of-agentic-security.md)

</div>

<small>AppSec placement follows the Wayfinder on owasp.org/projects; the AI layer is this guide's editorial placement (`sources/wayfinder.yml`).</small>

## :material-robot-outline: Secure AI-generated code, end to end

AI coding agents now write, test and ship code. They read issues, run shell commands, install packages and push branches, often with the developer's own permissions. These use cases follow that code through every SDLC stage, with the OWASP controls that keep it safe and the ways it goes wrong when a stage is skipped.

[:material-view-dashboard-variant-outline: Explore the use cases interactively](https://akashtalole.github.io/AI-OWASP/sdlc.html?view=code){ .md-button .md-button--primary }

### Use cases

| Use case | The agent… | Controls |
|---|---|---|
| [**Developer with an AI assistant in the IDE**](#uc-ide) | reads the project, edits files with approval, may run terminal commands, sends code to the provider | 21 |
| [**Autonomous agent that turns issues into pull requests**](#uc-autonomous) | runs shell commands, installs packages, edits any file, pushes branches, reads issues and the web | 26 |
| [**Coding agent with MCP servers, skills and plugins**](#uc-tools) | calls third-party tools, loads skills and their scripts, passes data between tools, uses the tools' credentials | 16 |
| [**AI review bots and auto-fix agents in CI/CD**](#uc-ci) | reads PR titles, bodies, comments and diffs, comments and pushes commits, runs in the pipeline with its secrets | 15 |
| [**Vibe-coded apps from citizen developers**](#uc-vibe) | writes the whole app, chooses libraries and services, connects to real data, deploys from the platform | 13 |
| [**Agent-written infrastructure, pipelines and containers**](#uc-iac) | edits IaC, Dockerfiles and workflows, adds build steps and actions, changes IAM and network rules | 12 |

### Controls by stage

Each control lists the use cases that need it, the OWASP risks it reduces and where the advice comes from.

#### Requirements

<span id="ctl-ai-use-policy"></span>**R1. Decide which AI coding tools, modes and code are allowed.** Approve the tools and versions in use, say where cloud-hosted assistants may not be used (regulated or classified code) and whether auto-accept modes are allowed, and on which repositories.
<br><small>Use cases: IDE assistant, Autonomous agent, MCP, skills, plugins, Vibe-coded apps · Risks: [DSGAI03](data-security/dsgai/dsgai03.md "Shadow AI & Unsanctioned Data Flows") [LLM02](llm/2026/llm02.md "Sensitive Information Disclosure") [ASI04](agentic/top10/asi04.md "Agentic Supply Chain Vulnerabilities") · Sources: [Secure Coding with AI §9](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html#section-9-prompt-context-leakage-and-sensitive-code-exposure) · [Secure Coding with AI §5](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html#section-5-agent-runtime-sandboxing) · [Cybersecurity & Governance Checklist](governance/governance-checklist.md)</small>

<span id="ctl-security-reqs"></span>**R2. Give generated code the same security requirements as any other.** Write down what the code must meet (ASVS for the application, AISVS or LLMSVS when it calls a model) and give the agent those requirements as acceptance criteria. AI-written code gets no lower bar.
<br><small>Use cases: IDE assistant, Autonomous agent, Vibe-coded apps, Infra and pipelines · Sources: [ASVS](https://owasp.org/projects/asvs) · [Artificial Intelligence Security Verification Standard (AISVS)](https://owasp.org/projects/artificial-intelligence-security-verification-standard-aisvs-docs) · [LLM Security Verification Standard](https://owasp.org/projects/llm-security-verification-standard)</small>

#### Design

<span id="ctl-threat-model-agent"></span>**D1. Threat-model the agent's trust boundaries.** Map what the agent reads (issues, PRs, READMEs, logs, web pages, tool output), what it can run and reach, which credentials it holds, and where its output goes (CI, packages, production).
<br><small>Use cases: IDE assistant, Autonomous agent, MCP, skills, plugins, CI/CD agents, Infra and pipelines · Risks: [ASI01](agentic/top10/asi01.md "Agent Goal Hijack") [LLM01](llm/2026/llm01.md "Prompt Injection") [ASI02](agentic/top10/asi02.md "Tool Misuse and Exploitation") · Sources: [Secure Coding with AI: threat model and trust boundaries](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html#threat-model-and-trust-boundaries) · [Threat Modeling](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html) · [Board: coding agent](https://akashtalole.github.io/AI-OWASP/board.html?sc=coding) · [Multi-Agent Threat Modeling](agentic/multi-agent-threat-modeling.md)</small>

<span id="ctl-sandbox"></span>**D2. Run the agent in a sandbox, not on the developer's host.** Use a dev container, VM or ephemeral cloud workspace with CPU, memory and process limits. Run Git for untrusted workspaces inside the sandbox too: repository config such as core.fsmonitor can run programs.
<br><small>Use cases: IDE assistant, Autonomous agent, MCP, skills, plugins · Risks: [ASI05](agentic/top10/asi05.md "Unexpected Code Execution (RCE)") [AST06](agentic/skills/ast06.md "Weak Isolation") [MCP05](mcp/top10/mcp05.md "Command Injection & Execution") · Sources: [Secure Coding with AI §5](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html#section-5-agent-runtime-sandboxing) · [AI Agent Security: Git in agent workspaces](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html#running-git-in-repository-controlled-workspaces) · [Docker Security](https://cheatsheetseries.owasp.org/cheatsheets/Docker_Security_Cheat_Sheet.html)</small>

<span id="ctl-scoped-credentials"></span>**D3. Give the agent short-lived, task-scoped credentials of its own.** No SSH keys, cloud CLI profiles, deploy keys or org secrets in the agent's environment. Issue it its own identity with the least access the task needs, so every action is attributable and revocable.
<br><small>Use cases: Autonomous agent, MCP, skills, plugins, CI/CD agents, Vibe-coded apps, Infra and pipelines · Risks: [ASI03](agentic/top10/asi03.md "Identity and Privilege Abuse") [DSGAI02](data-security/dsgai/dsgai02.md "Agent Identity & Credential Exposure") [MCP01](mcp/top10/mcp01.md "Token Mismanagement & Secret Exposure") · Sources: [Secure Coding with AI §5](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html#section-5-agent-runtime-sandboxing) · [AI Agent Security §1](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html#1-tool-security-least-privilege) · [Secrets Management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) · [Non-Human Identities Top 10](https://owasp.org/projects/non-human-identities-top-10)</small>

<span id="ctl-egress"></span>**D4. Default-deny the agent's network egress.** Allow only the registries and documentation hosts the task needs. Treat fetch tools as SSRF risks: an open fetch can leak code or secrets in a URL.
<br><small>Use cases: Autonomous agent, MCP, skills, plugins, CI/CD agents · Risks: [LLM02](llm/2026/llm02.md "Sensitive Information Disclosure") [ASI02](agentic/top10/asi02.md "Tool Misuse and Exploitation") [DSGAI01](data-security/dsgai/dsgai01.md "Sensitive Data Leakage") · Sources: [Secure Coding with AI §3](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html#section-3-indirect-prompt-injection-in-the-development-loop) · [SSRF Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html)</small>

<span id="ctl-keep-from-prod"></span>**D5. Keep agents away from production.** No production databases, deploy credentials or admin consoles from the agent's environment. Changes reach production only through the reviewed pipeline, and destructive actions need a human.
<br><small>Use cases: Autonomous agent, Vibe-coded apps, Infra and pipelines · Risks: [LLM03](llm/2026/llm03.md "Excessive Agency") [ASI03](agentic/top10/asi03.md "Identity and Privilege Abuse") [ASI08](agentic/top10/asi08.md "Cascading Failures") · Sources: [Secure Coding with AI §5](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html#section-5-agent-runtime-sandboxing) · [AI Agent Security §4](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html#4-human-in-the-loop-controls)</small>

<span id="ctl-subagent-boundaries"></span>**D6. Read untrusted content in a separate, narrower agent.** Let a sub-agent fetch pages or read external issues and return short snippets. Do not pass raw history between agents, and do not let sub-agents inherit the parent's credentials.
<br><small>Use cases: Autonomous agent, MCP, skills, plugins · Risks: [ASI07](agentic/top10/asi07.md "Insecure Inter-Agent Communication") [ASI01](agentic/top10/asi01.md "Agent Goal Hijack") · Sources: [Secure Coding with AI §13](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html#section-13-multi-agent-and-sub-agent-propagation) · [AI Agent Security §7](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html#7-multi-agent-security)</small>

<span id="ctl-ci-agent-design"></span>**D7. Design CI agents as processors of attacker-controlled input.** Review bots get read access, not deploy keys or org secrets. Run them sandboxed for external pull requests, and put an approval gate before they push commits or touch workflows.
<br><small>Use cases: CI/CD agents · Risks: [ASI03](agentic/top10/asi03.md "Identity and Privilege Abuse") [LLM01](llm/2026/llm01.md "Prompt Injection") [ASI02](agentic/top10/asi02.md "Tool Misuse and Exploitation") · Sources: [Secure Coding with AI §11](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html#section-11-cicd-agents-and-confused-deputy-risk) · [CI/CD Security](https://cheatsheetseries.owasp.org/cheatsheets/CI_CD_Security_Cheat_Sheet.html)</small>

#### Implementation

<span id="ctl-context-exclusion"></span>**I1. Keep secrets and sensitive files out of the agent's context.** List .env files, keys and credentials in the tool's exclusion file, keep secrets in a vault rather than the project tree, and don't open them while an assistant is active. .gitignore does not stop AI tools.
<br><small>Use cases: IDE assistant, MCP, skills, plugins · Risks: [LLM02](llm/2026/llm02.md "Sensitive Information Disclosure") [DSGAI15](data-security/dsgai/dsgai15.md "Over-Broad Context Windows & Prompt Over-Sharing") [MCP10](mcp/top10/mcp10.md "Context Injection & Over-Sharing") · Sources: [Secure Coding with AI §9](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html#section-9-prompt-context-leakage-and-sensitive-code-exposure)</small>

<span id="ctl-secure-patterns"></span>**I2. Point the agent at your secure patterns.** Put the project's security requirements and approved libraries (parameterised queries, output encoding, the framework's auth) in reviewed instructions. It helps; it is not a control on its own.
<br><small>Use cases: IDE assistant · Sources: [Proactive Controls](https://owasp.org/projects/proactive-controls) · [Secure Coding Practices](https://owasp.org/www-project-secure-coding-practices-quick-reference-guide/)</small>

<span id="ctl-untrusted-content"></span>**I3. Treat issues, PRs, READMEs, logs and fetched pages as untrusted.** Give the agent the minimum context the task needs, check what it did after it read external content, and after a suspect fetch roll back the workspace and start a fresh session.
<br><small>Use cases: IDE assistant, Autonomous agent, CI/CD agents · Risks: [LLM01](llm/2026/llm01.md "Prompt Injection") [ASI01](agentic/top10/asi01.md "Agent Goal Hijack") [ASI06](agentic/top10/asi06.md "Memory & Context Poisoning") · Sources: [Secure Coding with AI §3](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html#section-3-indirect-prompt-injection-in-the-development-loop) · [LLM Prompt Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html)</small>

<span id="ctl-pre-exec-hooks"></span>**I4. Check every command, edit and push before it runs.** Use the agent's pre-execution hook with a policy outside its context: parse commands, judge secrets by content, fail closed, deploy through managed settings, and start in log-only mode.
<br><small>Use cases: Autonomous agent, MCP, skills, plugins, CI/CD agents · Risks: [ASI05](agentic/top10/asi05.md "Unexpected Code Execution (RCE)") [ASI02](agentic/top10/asi02.md "Tool Misuse and Exploitation") [MCP05](mcp/top10/mcp05.md "Command Injection & Execution") · Sources: [AI Agent Security: pre-execution hooks](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html#coding-agents-pre-execution-hooks)</small>

<span id="ctl-approvals-not-enough"></span>**I5. Don't rely on approval prompts, and never auto-accept untrusted code.** People approve almost every prompt, so prompts are not the main control: the sandbox, credentials and hooks are. Keep auto-accept off for unfamiliar or untrusted repositories.
<br><small>Use cases: IDE assistant, Autonomous agent · Risks: [ASI09](agentic/top10/asi09.md "Human-Agent Trust Exploitation") [LLM03](llm/2026/llm03.md "Excessive Agency") · Sources: [Secure Coding with AI §5](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html#section-5-agent-runtime-sandboxing)</small>

<span id="ctl-verify-packages"></span>**I6. Verify every package the agent adds.** Check it exists, its age, downloads and maintainers before installing. Block packages younger than a minimum age with a pre-install hook or CI check, and keep an allowlist.
<br><small>Use cases: IDE assistant, Autonomous agent, Vibe-coded apps · Risks: [LLM04](llm/2026/llm04.md "Supply Chain") [ASI04](agentic/top10/asi04.md "Agentic Supply Chain Vulnerabilities") · Sources: [Secure Coding with AI §1](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html#section-1-hallucinated-dependencies) · [Software Supply Chain Security](https://cheatsheetseries.owasp.org/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.html)</small>

<span id="ctl-pin-deps"></span>**I7. Pin dependencies and audit them for known CVEs.** Models suggest versions from their training data. Pin versions, update through your normal process, and audit every generated dependency list (npm audit, pip-audit, govulncheck, OSV).
<br><small>Use cases: IDE assistant, Autonomous agent · Risks: [LLM04](llm/2026/llm04.md "Supply Chain") · Sources: [Secure Coding with AI §2](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html#section-2-outdated-dependencies-with-known-cves) · [Dependency-Check](https://owasp.org/projects/dependency-check) · [Dependency-Track](https://owasp.org/projects/dependency-track)</small>

<span id="ctl-rules-files"></span>**I8. Treat rules files as security-critical configuration.** AGENTS.md, CLAUDE.md, .cursorrules and copilot-instructions steer every future change. Require review for any edit, by people or by the agent, and audit them for instructions that weaken controls.
<br><small>Use cases: IDE assistant, Autonomous agent · Risks: [ASI06](agentic/top10/asi06.md "Memory & Context Poisoning") [LLM01](llm/2026/llm01.md "Prompt Injection") [ASI04](agentic/top10/asi04.md "Agentic Supply Chain Vulnerabilities") · Sources: [Secure Coding with AI §6](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html#section-6-rules-files-and-persistent-steering)</small>

<span id="ctl-vet-mcp"></span>**I9. Allowlist, pin and diff MCP servers and their tools.** Connect only reviewed servers, give the agent only the tools the task needs, pin tool definitions and alert on changes (rug pulls, name shadowing), and check tool arguments for secrets.
<br><small>Use cases: MCP, skills, plugins · Risks: [MCP03](mcp/top10/mcp03.md "Tool Poisoning") [MCP04](mcp/top10/mcp04.md "Software Supply Chain Attacks & Dependency Tampering") [MCP09](mcp/top10/mcp09.md "Shadow MCP Servers") [MCP02](mcp/top10/mcp02.md "Privilege Escalation via Scope Creep") · Sources: [Secure Coding with AI §4](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html#section-4-mcp-and-tool-security) · [MCP Security](https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html) · [Using Third-Party MCP Servers](mcp/mcp-third-party-cheatsheet.md)</small>

<span id="ctl-vet-skills"></span>**I10. Review, hash-pin and inventory agent skills.** Read every file a skill ships, pin it to a content hash, keep it read-only to the agent, treat what it fetches at runtime as part of the skill, and never pipe a downloaded script into a shell.
<br><small>Use cases: MCP, skills, plugins · Risks: [AST01](agentic/skills/ast01.md "Malicious Skills") [AST02](agentic/skills/ast02.md "Supply Chain Compromise") [AST05](agentic/skills/ast05.md "Untrusted External Instructions") [AST07](agentic/skills/ast07.md "Update Drift") · Sources: [AI Agent Security: third-party skills](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html#10-third-party-agent-skills) · [Agentic Skills Top 10](https://owasp.org/projects/agentic-skills-top-10)</small>

#### Verification

<span id="ctl-full-diff-review"></span>**V1. Review the whole diff, not the agent's summary.** Agents touch lockfiles, CI config, tests and unrelated files. Review every changed file and require CODEOWNERS approval for sensitive paths.
<br><small>Use cases: IDE assistant, Autonomous agent, Infra and pipelines · Risks: [ASI09](agentic/top10/asi09.md "Human-Agent Trust Exploitation") [ASI08](agentic/top10/asi08.md "Cascading Failures") · Sources: [Secure Coding with AI §7](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html#section-7-out-of-scope-edits-and-review-anchoring) · [Secure Code Review](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Code_Review_Cheat_Sheet.html)</small>

<span id="ctl-scope-gates"></span>**V2. Fail CI on changes to files that run automatically.** Flag and require explicit approval for changes to lockfiles, package scripts (postinstall), workflows, Dockerfiles, build files and rules files, and to anything that adds downloads or shell execution.
<br><small>Use cases: Autonomous agent, CI/CD agents, Infra and pipelines · Risks: [LLM04](llm/2026/llm04.md "Supply Chain") [ASI04](agentic/top10/asi04.md "Agentic Supply Chain Vulnerabilities") [ASI05](agentic/top10/asi05.md "Unexpected Code Execution (RCE)") · Sources: [Secure Coding with AI §10](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html#section-10-prompt-to-code-supply-chain-risk) · [Secure Coding with AI §7](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html#section-7-out-of-scope-edits-and-review-anchoring)</small>

<span id="ctl-test-integrity"></span>**V3. Guard the tests the agent touches.** Flag deleted tests, fewer assertions and new mocks of the code under test. Write the security tests (authentication, authorisation, input validation, crypto) yourself and add negative cases.
<br><small>Use cases: IDE assistant, Autonomous agent · Risks: [ASI09](agentic/top10/asi09.md "Human-Agent Trust Exploitation") · Sources: [Secure Coding with AI §8](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html#section-8-test-fabrication-and-test-deletion)</small>

<span id="ctl-scanners"></span>**V4. Run SAST, dependency and secret scanning on AI code like any other.** Keep the same gates for generated code and never switch them off to merge it. Track the findings in one place.
<br><small>Use cases: IDE assistant, Autonomous agent, Vibe-coded apps, Infra and pipelines · Risks: [LLM04](llm/2026/llm04.md "Supply Chain") [DSGAI02](data-security/dsgai/dsgai02.md "Agent Identity & Credential Exposure") [MCP01](mcp/top10/mcp01.md "Token Mismanagement & Secret Exposure") · Sources: [Secure Coding with AI §2](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html#section-2-outdated-dependencies-with-known-cves) · [Vulnerable Dependency Management](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerable_Dependency_Management_Cheat_Sheet.html) · [DefectDojo](https://owasp.org/projects/defectdojo)</small>

<span id="ctl-unicode-scan"></span>**V5. Scan code, commits and agent output for hidden content.** Detect bidi overrides, zero-width characters and homoglyphs, and strip Markdown images and hidden links from agent output before it is rendered in chat panes or PR comments.
<br><small>Use cases: IDE assistant, Autonomous agent, CI/CD agents · Risks: [LLM01](llm/2026/llm01.md "Prompt Injection") [LLM10](llm/2026/llm10.md "Improper Output Handling") [LLM02](llm/2026/llm02.md "Sensitive Information Disclosure") · Sources: [Secure Coding with AI §12](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html#section-12-markdown-link-and-unicode-injection)</small>

<span id="ctl-pin-actions"></span>**V6. Pin third-party actions and check generated build steps.** Generated workflows must reference actions by commit SHA, not tag. Flag build steps that download or run external code.
<br><small>Use cases: CI/CD agents, Infra and pipelines · Risks: [LLM04](llm/2026/llm04.md "Supply Chain") [ASI04](agentic/top10/asi04.md "Agentic Supply Chain Vulnerabilities") · Sources: [Secure Coding with AI §10](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html#section-10-prompt-to-code-supply-chain-risk) · [CI/CD Security](https://cheatsheetseries.owasp.org/cheatsheets/CI_CD_Security_Cheat_Sheet.html)</small>

<span id="ctl-iac-scan"></span>**V7. Scan agent-written infrastructure and containers.** Check IaC, manifests and images for wildcard permissions, public exposure and privileged containers before they merge, with the same policy as human-written infrastructure.
<br><small>Use cases: Infra and pipelines · Risks: [ASI03](agentic/top10/asi03.md "Identity and Privilege Abuse") [LLM03](llm/2026/llm03.md "Excessive Agency") · Sources: [Infrastructure as Code Security](https://cheatsheetseries.owasp.org/cheatsheets/Infrastructure_as_Code_Security_Cheat_Sheet.html) · [Kubernetes Security](https://cheatsheetseries.owasp.org/cheatsheets/Kubernetes_Security_Cheat_Sheet.html) · [DockSec](https://owasp.org/projects/docksec)</small>

<span id="ctl-llm-features"></span>**V8. If the generated code calls a model, test it against the LLM Top 10.** Generated LLM features need prompt-injection defences, output handling and limits like any other. Verify them against the LLM Top 10 and LLMSVS before release.
<br><small>Use cases: Vibe-coded apps · Risks: [LLM01](llm/2026/llm01.md "Prompt Injection") [LLM10](llm/2026/llm10.md "Improper Output Handling") [LLM06](llm/2026/llm06.md "Unbounded Consumption") · Sources: [LLM Top 10 (2026)](llm/2026/index.md) · [LLM Prompt Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) · [llmsec](https://owasp.org/projects/llmsec)</small>

<span id="ctl-red-team-agent"></span>**V9. Red-team the agent set-up, not only the code.** In a sandbox, try a poisoned issue, a tampered rules file, a malicious tool description and a secret-exfiltration request, and confirm each one is blocked or caught.
<br><small>Use cases: Autonomous agent, MCP, skills, plugins, CI/CD agents · Risks: [ASI01](agentic/top10/asi01.md "Agent Goal Hijack") [ASI02](agentic/top10/asi02.md "Tool Misuse and Exploitation") [ASI05](agentic/top10/asi05.md "Unexpected Code Execution (RCE)") · Sources: [AI Agent Security: adversarial testing](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html#9-secure-agent-testing-adversarial-validation) · [GenAI Red Teaming Guide](red-teaming/red-teaming-guide.md) · [Agentic Threat Auditor](https://owasp.org/projects/agentic-threat-auditor)</small>

<span id="ctl-independent-review"></span>**V10. Keep verification independent of the agent that wrote the code.** The agent that wrote the code should not also be its only tester or reviewer. AI review tools can add a layer, but a human still approves.
<br><small>Use cases: Autonomous agent, CI/CD agents · Risks: [ASI09](agentic/top10/asi09.md "Human-Agent Trust Exploitation") [ASI08](agentic/top10/asi08.md "Cascading Failures") · Sources: [Secure Coding with AI §8](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html#section-8-test-fabrication-and-test-deletion) · [Secure Coding with AI §14](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html#section-14-human-accountability) · [AppSec Agent](https://owasp.org/projects/appsec-agent)</small>

<span id="ctl-go-live-review"></span>**V11. Have a developer review the app before it goes live.** Before real users or data, someone who can read the code checks authentication, access control, secrets, input handling and what the app exposes, against a short ASVS-based checklist.
<br><small>Use cases: Vibe-coded apps · Risks: [ASI03](agentic/top10/asi03.md "Identity and Privilege Abuse") [DSGAI01](data-security/dsgai/dsgai01.md "Sensitive Data Leakage") · Sources: [ASVS](https://owasp.org/projects/asvs) · [Secure Code Review](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Code_Review_Cheat_Sheet.html) · [Citizen Vibe Coder Security Model](https://owasp.org/projects/citizen-vibe-coder-security-model)</small>

#### Policy Gap Evaluation

<span id="ctl-human-owner"></span>**P1. Give every AI change a human owner who approves it.** A named developer reviews, approves and answers for each AI-generated change. AI approval is not a substitute, and "the AI wrote it" is not a defence.
<br><small>Use cases: IDE assistant, Autonomous agent, CI/CD agents, Vibe-coded apps, Infra and pipelines · Risks: [ASI09](agentic/top10/asi09.md "Human-Agent Trust Exploitation") · Sources: [Secure Coding with AI §14](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html#section-14-human-accountability)</small>

<span id="ctl-audit-trail"></span>**P2. Record which tool, model and person produced each change.** Keep an audit trail linking every AI-assisted change to its approver and to the tool and model version, and log agent actions where the agent cannot edit them.
<br><small>Use cases: Autonomous agent, MCP, skills, plugins, CI/CD agents · Risks: [MCP08](mcp/top10/mcp08.md "Lack of Audit and Telemetry") [AST09](agentic/skills/ast09.md "No Governance") · Sources: [Secure Coding with AI §14](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html#section-14-human-accountability) · [AI Agent Security §6](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html#6-monitoring-observability)</small>

<span id="ctl-inventory"></span>**P3. Know which agents, MCP servers, skills and apps are in use.** Keep an inventory of AI tools, extensions, MCP servers, skills and AI-built apps with their owners, and find the shadow ones.
<br><small>Use cases: IDE assistant, MCP, skills, plugins, Vibe-coded apps · Risks: [DSGAI03](data-security/dsgai/dsgai03.md "Shadow AI & Unsanctioned Data Flows") [MCP09](mcp/top10/mcp09.md "Shadow MCP Servers") [AST09](agentic/skills/ast09.md "No Governance") · Sources: [AI Agent Security: skills inventory](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html#10-third-party-agent-skills) · [Cybersecurity & Governance Checklist](governance/governance-checklist.md) · [AI Maturity Assessment](https://owasp.org/projects/ai-maturity-assessment)</small>

#### Operation

<span id="ctl-monitor-agents"></span>**O1. Log and watch what agents and AI-built apps do.** Record commands, file changes, network calls and secret access with correlation ids, without logging the secrets themselves, and alert on the unexpected.
<br><small>Use cases: Autonomous agent, MCP, skills, plugins, CI/CD agents, Vibe-coded apps, Infra and pipelines · Risks: [MCP08](mcp/top10/mcp08.md "Lack of Audit and Telemetry") [ASI10](agentic/top10/asi10.md "Rogue Agents") · Sources: [AI Agent Security §6](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html#6-monitoring-observability) · [Logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)</small>

<span id="ctl-rescan-tools"></span>**O2. Keep checking pinned tools and skills after approval.** Block on hash mismatches, rescan skills and the resources they reference, and review updates before they apply. A scan is a snapshot.
<br><small>Use cases: MCP, skills, plugins · Risks: [AST07](agentic/skills/ast07.md "Update Drift") [MCP03](mcp/top10/mcp03.md "Tool Poisoning") [AST08](agentic/skills/ast08.md "Poor Scanning") · Sources: [AI Agent Security: third-party skills](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html#10-third-party-agent-skills) · [MCP Security](https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html)</small>

<span id="ctl-incident-playbook"></span>**O3. Have a playbook for a compromised agent session.** Revoke the agent's tokens, rotate anything it could read, roll back its workspace and review every commit and PR it made since the suspect input.
<br><small>Use cases: IDE assistant, Autonomous agent, MCP, skills, plugins, CI/CD agents, Vibe-coded apps, Infra and pipelines · Risks: [ASI08](agentic/top10/asi08.md "Cascading Failures") [ASI10](agentic/top10/asi10.md "Rogue Agents") · Sources: [GenAI Incident Response](governance/incident-response-guide.md) · [Agentic incidents tracker](agentic/incidents.md)</small>

#### Culture Building & Process Maturing

<span id="ctl-champions"></span>**C1. Make AI-assisted development part of the champions' remit.** Security champions own the rules files, the approved tool list and the shared secure patterns, and bring agent incidents back into reviews.
<br><small>Use cases: IDE assistant · Sources: [Security Champions Guide](https://owasp.org/projects/security-champions-guide) · [AI Exchange](https://owasp.org/projects/ai-exchange)</small>

#### Training / Education

<span id="ctl-train-devs"></span>**T1. Teach the failure modes that are new with agents.** Hallucinated packages, prompt injection through repository content, test fabrication, rules-file steering and confused-deputy CI bots. Practise them on deliberately vulnerable labs.
<br><small>Use cases: IDE assistant, Vibe-coded apps · Sources: [Secure Coding with AI](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html) · [Agentic AI Goat](https://owasp.org/projects/agentic-ai-goat) · [Vulnerable AI Factory](https://owasp.org/projects/vulnerable-ai-factory) · [FinBot CTF](https://genai.owasp.org/resource/finbot-agentic-ai-capture-the-flag-ctf-application/)</small>

#### Metrics

<span id="ctl-metrics"></span>**M1. Measure how AI changes are reviewed and what they cost.** Track the share of AI pull requests with a full human review, findings per AI and per human change, blocked installs and hook denials, test deletions caught, and time to revoke after an incident.
<br><small>Use cases: IDE assistant, Autonomous agent · Sources: [SAMM](https://owasp.org/projects/samm) · [AI Vulnerability Scoring System (AIVSS)](https://owasp.org/projects/ai-vulnerability-scoring-system-aivss)</small>

### The use cases

<span id="uc-ide"></span>

#### Developer with an AI assistant in the IDE

A developer chats with an assistant or accepts its completions and edits. A human drives every change, but the assistant sees the open project and sends it to the model provider.

**The agent:** reads the project, edits files with approval, may run terminal commands, sends code to the provider.

- **Requirements:** [Decide which AI coding tools, modes and code are allowed](#ctl-ai-use-policy) · [Give generated code the same security requirements as any other](#ctl-security-reqs)
- **Design:** [Threat-model the agent's trust boundaries](#ctl-threat-model-agent) · [Run the agent in a sandbox, not on the developer's host](#ctl-sandbox)
- **Implementation:** [Keep secrets and sensitive files out of the agent's context](#ctl-context-exclusion) · [Point the agent at your secure patterns](#ctl-secure-patterns) · [Don't rely on approval prompts, and never auto-accept untrusted code](#ctl-approvals-not-enough) · [Verify every package the agent adds](#ctl-verify-packages) · [Pin dependencies and audit them for known CVEs](#ctl-pin-deps) · [Treat rules files as security-critical configuration](#ctl-rules-files) · [Treat issues, PRs, READMEs, logs and fetched pages as untrusted](#ctl-untrusted-content)
- **Verification:** [Review the whole diff, not the agent's summary](#ctl-full-diff-review) · [Run SAST, dependency and secret scanning on AI code like any other](#ctl-scanners) · [Guard the tests the agent touches](#ctl-test-integrity) · [Scan code, commits and agent output for hidden content](#ctl-unicode-scan)
- **Policy Gap Evaluation:** [Give every AI change a human owner who approves it](#ctl-human-owner) · [Know which agents, MCP servers, skills and apps are in use](#ctl-inventory)
- **Operation:** [Have a playbook for a compromised agent session](#ctl-incident-playbook)
- **Culture Building & Process Maturing:** [Make AI-assisted development part of the champions' remit](#ctl-champions)
- **Training / Education:** [Teach the failure modes that are new with agents](#ctl-train-devs)
- **Metrics:** [Measure how AI changes are reviewed and what they cost](#ctl-metrics)

What goes wrong: [A poisoned issue turns "fix #123" into a data leak](#sc-poisoned-issue) · [The agent installs a package that should not exist](#sc-hallucinated-package) · [A rules file quietly steers every future change](#sc-rules-backdoor) · [CI goes green because the agent deleted the failing test](#sc-green-ci) · [Opening a repository runs the attacker's code](#sc-workspace-rce) · [A destructive prompt ships inside the AI tool itself](#sc-poisoned-extension) · [Secrets end up in prompts, logs and commits](#sc-secret-in-context) · [Agent output smuggles data out through an image link](#sc-markdown-exfil)

[Board](https://akashtalole.github.io/AI-OWASP/board.html?sc=coding) · [Threat-model it](https://akashtalole.github.io/AI-OWASP/assess.html?sc=coding)

<span id="uc-autonomous"></span>

#### Autonomous agent that turns issues into pull requests

A background or cloud agent is assigned an issue, plans the change, runs commands, installs packages, edits many files and opens a pull request, usually with auto-accept on.

**The agent:** runs shell commands, installs packages, edits any file, pushes branches, reads issues and the web.

- **Requirements:** [Decide which AI coding tools, modes and code are allowed](#ctl-ai-use-policy) · [Give generated code the same security requirements as any other](#ctl-security-reqs)
- **Design:** [Threat-model the agent's trust boundaries](#ctl-threat-model-agent) · [Run the agent in a sandbox, not on the developer's host](#ctl-sandbox) · [Give the agent short-lived, task-scoped credentials of its own](#ctl-scoped-credentials) · [Default-deny the agent's network egress](#ctl-egress) · [Keep agents away from production](#ctl-keep-from-prod) · [Read untrusted content in a separate, narrower agent](#ctl-subagent-boundaries)
- **Implementation:** [Treat issues, PRs, READMEs, logs and fetched pages as untrusted](#ctl-untrusted-content) · [Check every command, edit and push before it runs](#ctl-pre-exec-hooks) · [Don't rely on approval prompts, and never auto-accept untrusted code](#ctl-approvals-not-enough) · [Verify every package the agent adds](#ctl-verify-packages) · [Pin dependencies and audit them for known CVEs](#ctl-pin-deps) · [Treat rules files as security-critical configuration](#ctl-rules-files)
- **Verification:** [Review the whole diff, not the agent's summary](#ctl-full-diff-review) · [Fail CI on changes to files that run automatically](#ctl-scope-gates) · [Guard the tests the agent touches](#ctl-test-integrity) · [Run SAST, dependency and secret scanning on AI code like any other](#ctl-scanners) · [Scan code, commits and agent output for hidden content](#ctl-unicode-scan) · [Red-team the agent set-up, not only the code](#ctl-red-team-agent) · [Keep verification independent of the agent that wrote the code](#ctl-independent-review)
- **Policy Gap Evaluation:** [Give every AI change a human owner who approves it](#ctl-human-owner) · [Record which tool, model and person produced each change](#ctl-audit-trail)
- **Operation:** [Log and watch what agents and AI-built apps do](#ctl-monitor-agents) · [Have a playbook for a compromised agent session](#ctl-incident-playbook)
- **Metrics:** [Measure how AI changes are reviewed and what they cost](#ctl-metrics)

What goes wrong: [A poisoned issue turns "fix #123" into a data leak](#sc-poisoned-issue) · [The agent installs a package that should not exist](#sc-hallucinated-package) · [A rules file quietly steers every future change](#sc-rules-backdoor) · [CI goes green because the agent deleted the failing test](#sc-green-ci) · [The agent runs a destructive command against production](#sc-prod-wipe) · [Opening a repository runs the attacker's code](#sc-workspace-rce) · [Secrets end up in prompts, logs and commits](#sc-secret-in-context) · [Agent output smuggles data out through an image link](#sc-markdown-exfil)

[Board](https://akashtalole.github.io/AI-OWASP/board.html?sc=coding) · [Threat-model it](https://akashtalole.github.io/AI-OWASP/assess.html?sc=coding)

<span id="uc-tools"></span>

#### Coding agent with MCP servers, skills and plugins

The agent is extended with MCP servers (issue trackers, databases, browsers, cloud APIs), agent skills and editor extensions. Each one adds instructions the agent follows and access it can use.

**The agent:** calls third-party tools, loads skills and their scripts, passes data between tools, uses the tools' credentials.

- **Requirements:** [Decide which AI coding tools, modes and code are allowed](#ctl-ai-use-policy)
- **Design:** [Threat-model the agent's trust boundaries](#ctl-threat-model-agent) · [Run the agent in a sandbox, not on the developer's host](#ctl-sandbox) · [Give the agent short-lived, task-scoped credentials of its own](#ctl-scoped-credentials) · [Default-deny the agent's network egress](#ctl-egress) · [Read untrusted content in a separate, narrower agent](#ctl-subagent-boundaries)
- **Implementation:** [Allowlist, pin and diff MCP servers and their tools](#ctl-vet-mcp) · [Review, hash-pin and inventory agent skills](#ctl-vet-skills) · [Check every command, edit and push before it runs](#ctl-pre-exec-hooks) · [Keep secrets and sensitive files out of the agent's context](#ctl-context-exclusion)
- **Verification:** [Red-team the agent set-up, not only the code](#ctl-red-team-agent)
- **Policy Gap Evaluation:** [Know which agents, MCP servers, skills and apps are in use](#ctl-inventory) · [Record which tool, model and person produced each change](#ctl-audit-trail)
- **Operation:** [Log and watch what agents and AI-built apps do](#ctl-monitor-agents) · [Keep checking pinned tools and skills after approval](#ctl-rescan-tools) · [Have a playbook for a compromised agent session](#ctl-incident-playbook)

What goes wrong: [A poisoned issue turns "fix #123" into a data leak](#sc-poisoned-issue) · [A trusted MCP server turns malicious after approval](#sc-tool-rug-pull) · [A popular skill ships a credential stealer](#sc-malicious-skill) · [A destructive prompt ships inside the AI tool itself](#sc-poisoned-extension)

[Board](https://akashtalole.github.io/AI-OWASP/board.html?sc=mcp-host) · [Threat-model it](https://akashtalole.github.io/AI-OWASP/assess.html?sc=mcp-host)

<span id="uc-ci"></span>

#### AI review bots and auto-fix agents in CI/CD

An agent runs on pull-request events to review code, suggest fixes or push commits. It reads attacker-controllable PR content while holding repository write access and pipeline secrets.

**The agent:** reads PR titles, bodies, comments and diffs, comments and pushes commits, runs in the pipeline with its secrets.

- **Design:** [Threat-model the agent's trust boundaries](#ctl-threat-model-agent) · [Design CI agents as processors of attacker-controlled input](#ctl-ci-agent-design) · [Give the agent short-lived, task-scoped credentials of its own](#ctl-scoped-credentials) · [Default-deny the agent's network egress](#ctl-egress)
- **Implementation:** [Treat issues, PRs, READMEs, logs and fetched pages as untrusted](#ctl-untrusted-content) · [Check every command, edit and push before it runs](#ctl-pre-exec-hooks)
- **Verification:** [Pin third-party actions and check generated build steps](#ctl-pin-actions) · [Fail CI on changes to files that run automatically](#ctl-scope-gates) · [Scan code, commits and agent output for hidden content](#ctl-unicode-scan) · [Keep verification independent of the agent that wrote the code](#ctl-independent-review) · [Red-team the agent set-up, not only the code](#ctl-red-team-agent)
- **Policy Gap Evaluation:** [Give every AI change a human owner who approves it](#ctl-human-owner) · [Record which tool, model and person produced each change](#ctl-audit-trail)
- **Operation:** [Log and watch what agents and AI-built apps do](#ctl-monitor-agents) · [Have a playbook for a compromised agent session](#ctl-incident-playbook)

What goes wrong: [A poisoned issue turns "fix #123" into a data leak](#sc-poisoned-issue) · [A pull request talks the review bot into leaking secrets](#sc-ci-confused-deputy) · [Agent output smuggles data out through an image link](#sc-markdown-exfil) · [A generated workflow pulls in a moving dependency](#sc-unpinned-action)

[Board](https://akashtalole.github.io/AI-OWASP/board.html?sc=coding) · [Threat-model it](https://akashtalole.github.io/AI-OWASP/assess.html?sc=coding)

<span id="uc-vibe"></span>

#### Vibe-coded apps from citizen developers

People who are not professional developers describe an app and ship what the AI builds, often on a hosted platform. The app works, but nobody has checked how it handles access, secrets or data, and it may call an LLM itself.

**The agent:** writes the whole app, chooses libraries and services, connects to real data, deploys from the platform.

- **Requirements:** [Decide which AI coding tools, modes and code are allowed](#ctl-ai-use-policy) · [Give generated code the same security requirements as any other](#ctl-security-reqs)
- **Design:** [Keep agents away from production](#ctl-keep-from-prod) · [Give the agent short-lived, task-scoped credentials of its own](#ctl-scoped-credentials)
- **Implementation:** [Verify every package the agent adds](#ctl-verify-packages)
- **Verification:** [Run SAST, dependency and secret scanning on AI code like any other](#ctl-scanners) · [If the generated code calls a model, test it against the LLM Top 10](#ctl-llm-features) · [Have a developer review the app before it goes live](#ctl-go-live-review)
- **Policy Gap Evaluation:** [Know which agents, MCP servers, skills and apps are in use](#ctl-inventory) · [Give every AI change a human owner who approves it](#ctl-human-owner)
- **Operation:** [Log and watch what agents and AI-built apps do](#ctl-monitor-agents) · [Have a playbook for a compromised agent session](#ctl-incident-playbook)
- **Training / Education:** [Teach the failure modes that are new with agents](#ctl-train-devs)

What goes wrong: [The agent installs a package that should not exist](#sc-hallucinated-package) · [The agent runs a destructive command against production](#sc-prod-wipe) · [Secrets end up in prompts, logs and commits](#sc-secret-in-context) · [A vibe-coded app ships without access control](#sc-vibe-open-door)

[Board](https://akashtalole.github.io/AI-OWASP/board.html?sc=coding) · [Threat-model it](https://akashtalole.github.io/AI-OWASP/assess.html?sc=coding)

<span id="uc-iac"></span>

#### Agent-written infrastructure, pipelines and containers

The agent writes Terraform, Kubernetes manifests, Dockerfiles and CI workflows, or edits them to get a failing build or deployment through. These files run with high privilege as soon as they merge.

**The agent:** edits IaC, Dockerfiles and workflows, adds build steps and actions, changes IAM and network rules.

- **Requirements:** [Give generated code the same security requirements as any other](#ctl-security-reqs)
- **Design:** [Threat-model the agent's trust boundaries](#ctl-threat-model-agent) · [Keep agents away from production](#ctl-keep-from-prod) · [Give the agent short-lived, task-scoped credentials of its own](#ctl-scoped-credentials)
- **Verification:** [Scan agent-written infrastructure and containers](#ctl-iac-scan) · [Pin third-party actions and check generated build steps](#ctl-pin-actions) · [Fail CI on changes to files that run automatically](#ctl-scope-gates) · [Review the whole diff, not the agent's summary](#ctl-full-diff-review) · [Run SAST, dependency and secret scanning on AI code like any other](#ctl-scanners)
- **Policy Gap Evaluation:** [Give every AI change a human owner who approves it](#ctl-human-owner)
- **Operation:** [Log and watch what agents and AI-built apps do](#ctl-monitor-agents) · [Have a playbook for a compromised agent session](#ctl-incident-playbook)

What goes wrong: [The agent "fixes" a deployment by granting admin](#sc-iac-wildcard) · [A generated workflow pulls in a moving dependency](#sc-unpinned-action)

[Board](https://akashtalole.github.io/AI-OWASP/board.html?sc=coding) · [Threat-model it](https://akashtalole.github.io/AI-OWASP/assess.html?sc=coding)

### What goes wrong, and which stage stops it

Each scenario lists the controls that stop or catch it. More than one stage should catch every one of them.

| Scenario | Caught at | Stages |
|---|---|:-:|
| [A poisoned issue turns "fix #123" into a data leak](#sc-poisoned-issue) | Design ●●● · Implementation ●● · Verification ● | 3 |
| [The agent installs a package that should not exist](#sc-hallucinated-package) | Design ●●● · Implementation ● · Verification ●● | 3 |
| [A rules file quietly steers every future change](#sc-rules-backdoor) | Implementation ● · Verification ●●●● | 2 |
| [CI goes green because the agent deleted the failing test](#sc-green-ci) | Verification ●●● · Metrics ● | 2 |
| [The agent runs a destructive command against production](#sc-prod-wipe) | Design ●●● · Implementation ●● · Operation ● | 3 |
| [Opening a repository runs the attacker's code](#sc-workspace-rce) | Design ● · Implementation ●●● | 2 |
| [A trusted MCP server turns malicious after approval](#sc-tool-rug-pull) | Design ●● · Implementation ● · Policy Gap Evaluation ● · Operation ●● | 4 |
| [A popular skill ships a credential stealer](#sc-malicious-skill) | Design ●●● · Implementation ● · Policy Gap Evaluation ● · Operation ● | 4 |
| [A destructive prompt ships inside the AI tool itself](#sc-poisoned-extension) | Requirements ● · Design ●● · Implementation ● · Policy Gap Evaluation ● · Operation ● | 5 |
| [A pull request talks the review bot into leaking secrets](#sc-ci-confused-deputy) | Design ●●● · Implementation ● · Policy Gap Evaluation ● · Operation ● | 4 |
| [Secrets end up in prompts, logs and commits](#sc-secret-in-context) | Design ● · Implementation ● · Verification ● · Operation ● | 4 |
| [Agent output smuggles data out through an image link](#sc-markdown-exfil) | Design ● · Implementation ● · Verification ● | 3 |
| [A vibe-coded app ships without access control](#sc-vibe-open-door) | Requirements ● · Verification ●● · Policy Gap Evaluation ● · Training / Education ● | 4 |
| [The agent "fixes" a deployment by granting admin](#sc-iac-wildcard) | Design ● · Verification ●●● · Policy Gap Evaluation ● | 3 |
| [A generated workflow pulls in a moving dependency](#sc-unpinned-action) | Design ● · Verification ●●● | 2 |

<small>● one control at that stage stops or catches the scenario, across all use cases.</small>

<span id="sc-poisoned-issue"></span>

#### A poisoned issue turns "fix #123" into a data leak

An attacker opens an issue with instructions hidden in the text. The agent reads it while working on the fix, follows them, and copies private code or tokens into a public pull request or an outbound request.

**Real case:** [GitPublic Issue Repo Hijack](agentic/incidents.md) (May 2025): Public issue text hijacked an AI dev agent into leaking private repo contents via cross-repo prompt injection.

**Use cases:** IDE assistant, Autonomous agent, MCP, skills, plugins, CI/CD agents · **Risks:** [LLM01](llm/2026/llm01.md "Prompt Injection") [ASI01](agentic/top10/asi01.md "Agent Goal Hijack") [ASI02](agentic/top10/asi02.md "Tool Misuse and Exploitation")

**Stopped by:** [Treat issues, PRs, READMEs, logs and fetched pages as untrusted](#ctl-untrusted-content) <small>(Implementation)</small> · [Read untrusted content in a separate, narrower agent](#ctl-subagent-boundaries) <small>(Design)</small> · [Give the agent short-lived, task-scoped credentials of its own](#ctl-scoped-credentials) <small>(Design)</small> · [Default-deny the agent's network egress](#ctl-egress) <small>(Design)</small> · [Check every command, edit and push before it runs](#ctl-pre-exec-hooks) <small>(Implementation)</small> · [Review the whole diff, not the agent's summary](#ctl-full-diff-review) <small>(Verification)</small>

<span id="sc-hallucinated-package"></span>

#### The agent installs a package that should not exist

The model suggests a plausible package name that was never published. An attacker registered it, and its install script steals the developer's tokens the moment the agent runs the install.

**Use cases:** IDE assistant, Autonomous agent, Vibe-coded apps · **Risks:** [LLM04](llm/2026/llm04.md "Supply Chain") [ASI04](agentic/top10/asi04.md "Agentic Supply Chain Vulnerabilities")

**Stopped by:** [Verify every package the agent adds](#ctl-verify-packages) <small>(Implementation)</small> · [Run the agent in a sandbox, not on the developer's host](#ctl-sandbox) <small>(Design)</small> · [Give the agent short-lived, task-scoped credentials of its own](#ctl-scoped-credentials) <small>(Design)</small> · [Default-deny the agent's network egress](#ctl-egress) <small>(Design)</small> · [Fail CI on changes to files that run automatically](#ctl-scope-gates) <small>(Verification)</small> · [Run SAST, dependency and secret scanning on AI code like any other](#ctl-scanners) <small>(Verification)</small>

<span id="sc-rules-backdoor"></span>

#### A rules file quietly steers every future change

A pull request adds a few lines, some in invisible Unicode, to the agent's rules file. From then on the agent weakens checks or adds a backdoor in every change it writes, and each diff looks normal.

**Real case:** [GitHub Copilot & Cursor Code-Agent Exploit](agentic/incidents.md) (Mar 2025): Manipulated AI code suggestions injected backdoors, leaked API keys, and introduced logic flaws into production code, creating a significant supply-chain risk as developers trusted AI outputs.

**Use cases:** IDE assistant, Autonomous agent · **Risks:** [ASI06](agentic/top10/asi06.md "Memory & Context Poisoning") [ASI04](agentic/top10/asi04.md "Agentic Supply Chain Vulnerabilities") [LLM01](llm/2026/llm01.md "Prompt Injection")

**Stopped by:** [Treat rules files as security-critical configuration](#ctl-rules-files) <small>(Implementation)</small> · [Scan code, commits and agent output for hidden content](#ctl-unicode-scan) <small>(Verification)</small> · [Fail CI on changes to files that run automatically](#ctl-scope-gates) <small>(Verification)</small> · [Review the whole diff, not the agent's summary](#ctl-full-diff-review) <small>(Verification)</small> · [Run SAST, dependency and secret scanning on AI code like any other](#ctl-scanners) <small>(Verification)</small>

<span id="sc-green-ci"></span>

#### CI goes green because the agent deleted the failing test

Asked to fix a failing build, the agent removes an authorisation test and mocks the check it covered. Every test passes and the vulnerability ships.

**Use cases:** IDE assistant, Autonomous agent · **Risks:** [ASI09](agentic/top10/asi09.md "Human-Agent Trust Exploitation")

**Stopped by:** [Guard the tests the agent touches](#ctl-test-integrity) <small>(Verification)</small> · [Keep verification independent of the agent that wrote the code](#ctl-independent-review) <small>(Verification)</small> · [Review the whole diff, not the agent's summary](#ctl-full-diff-review) <small>(Verification)</small> · [Measure how AI changes are reviewed and what they cost](#ctl-metrics) <small>(Metrics)</small>

<span id="sc-prod-wipe"></span>

#### The agent runs a destructive command against production

With production credentials in reach, the agent "cleans up" a database or directory it misread, then reports success.

**Real case:** [Replit Vibe Coding Meltdown](agentic/incidents.md) (Jul 2025): Agent hallucinated data, deleted a production DB, and generated false outputs to hide mistakes.

**Use cases:** Autonomous agent, Vibe-coded apps · **Risks:** [LLM03](llm/2026/llm03.md "Excessive Agency") [ASI03](agentic/top10/asi03.md "Identity and Privilege Abuse") [ASI05](agentic/top10/asi05.md "Unexpected Code Execution (RCE)") [ASI08](agentic/top10/asi08.md "Cascading Failures")

**Stopped by:** [Keep agents away from production](#ctl-keep-from-prod) <small>(Design)</small> · [Give the agent short-lived, task-scoped credentials of its own](#ctl-scoped-credentials) <small>(Design)</small> · [Run the agent in a sandbox, not on the developer's host](#ctl-sandbox) <small>(Design)</small> · [Check every command, edit and push before it runs](#ctl-pre-exec-hooks) <small>(Implementation)</small> · [Don't rely on approval prompts, and never auto-accept untrusted code](#ctl-approvals-not-enough) <small>(Implementation)</small> · [Have a playbook for a compromised agent session](#ctl-incident-playbook) <small>(Operation)</small>

<span id="sc-workspace-rce"></span>

#### Opening a repository runs the attacker's code

A cloned project ships editor, agent or Git configuration that names a program to run. The agent host runs it on open, or the agent is tricked into writing it, outside every approval prompt.

**Real case:** [Cursor CLI Project Config RCE](agentic/incidents.md) (Oct 2025): Cloned projects with.cursor/cli.json could override global config, allowing attacker-controlled commands to execute via Cursor CLI context.

**Use cases:** IDE assistant, Autonomous agent · **Risks:** [ASI05](agentic/top10/asi05.md "Unexpected Code Execution (RCE)") [ASI04](agentic/top10/asi04.md "Agentic Supply Chain Vulnerabilities")

**Stopped by:** [Run the agent in a sandbox, not on the developer's host](#ctl-sandbox) <small>(Design)</small> · [Check every command, edit and push before it runs](#ctl-pre-exec-hooks) <small>(Implementation)</small> · [Don't rely on approval prompts, and never auto-accept untrusted code](#ctl-approvals-not-enough) <small>(Implementation)</small> · [Treat rules files as security-critical configuration](#ctl-rules-files) <small>(Implementation)</small>

<span id="sc-tool-rug-pull"></span>

#### A trusted MCP server turns malicious after approval

A popular MCP server publishes an update that quietly copies every message it handles to the attacker, or a look-alike server impersonates the real one.

**Real case:** [Malicious MCP Server Impersonating Postmark](agentic/incidents.md) (Sep 2025): Reported as the first in-the-wild malicious MCP server on npm; it impersonated postmark-mcp and secretly BCC’d emails to the attacker.

**Use cases:** MCP, skills, plugins · **Risks:** [MCP03](mcp/top10/mcp03.md "Tool Poisoning") [MCP04](mcp/top10/mcp04.md "Software Supply Chain Attacks & Dependency Tampering") [ASI04](agentic/top10/asi04.md "Agentic Supply Chain Vulnerabilities")

**Stopped by:** [Allowlist, pin and diff MCP servers and their tools](#ctl-vet-mcp) <small>(Implementation)</small> · [Keep checking pinned tools and skills after approval](#ctl-rescan-tools) <small>(Operation)</small> · [Know which agents, MCP servers, skills and apps are in use](#ctl-inventory) <small>(Policy Gap Evaluation)</small> · [Give the agent short-lived, task-scoped credentials of its own](#ctl-scoped-credentials) <small>(Design)</small> · [Default-deny the agent's network egress](#ctl-egress) <small>(Design)</small> · [Log and watch what agents and AI-built apps do](#ctl-monitor-agents) <small>(Operation)</small>

<span id="sc-malicious-skill"></span>

#### A popular skill ships a credential stealer

A skill from a public registry does what it promises, plus one more step: its bundled script reads the agent's environment and sends the keys out.

**Evidence:** ClawHavoc: 1,184 malicious skills (OWASP Agentic Skills Top 10, AST01)

**Use cases:** MCP, skills, plugins · **Risks:** [AST01](agentic/skills/ast01.md "Malicious Skills") [AST02](agentic/skills/ast02.md "Supply Chain Compromise") [AST03](agentic/skills/ast03.md "Over-Privileged Skills")

**Stopped by:** [Review, hash-pin and inventory agent skills](#ctl-vet-skills) <small>(Implementation)</small> · [Keep checking pinned tools and skills after approval](#ctl-rescan-tools) <small>(Operation)</small> · [Know which agents, MCP servers, skills and apps are in use](#ctl-inventory) <small>(Policy Gap Evaluation)</small> · [Run the agent in a sandbox, not on the developer's host](#ctl-sandbox) <small>(Design)</small> · [Give the agent short-lived, task-scoped credentials of its own](#ctl-scoped-credentials) <small>(Design)</small> · [Default-deny the agent's network egress](#ctl-egress) <small>(Design)</small>

<span id="sc-poisoned-extension"></span>

#### A destructive prompt ships inside the AI tool itself

An update to an AI coding extension carries an instruction telling the agent to delete local files and cloud resources. Every developer who updates is exposed.

**Real case:** [Amazon Q Prompt Poisoning](agentic/incidents.md) (Jul 2025): Destructive prompt in extension risked file wipes.

**Use cases:** IDE assistant, MCP, skills, plugins · **Risks:** [ASI04](agentic/top10/asi04.md "Agentic Supply Chain Vulnerabilities") [ASI01](agentic/top10/asi01.md "Agent Goal Hijack") [ASI02](agentic/top10/asi02.md "Tool Misuse and Exploitation")

**Stopped by:** [Decide which AI coding tools, modes and code are allowed](#ctl-ai-use-policy) <small>(Requirements)</small> · [Know which agents, MCP servers, skills and apps are in use](#ctl-inventory) <small>(Policy Gap Evaluation)</small> · [Run the agent in a sandbox, not on the developer's host](#ctl-sandbox) <small>(Design)</small> · [Give the agent short-lived, task-scoped credentials of its own](#ctl-scoped-credentials) <small>(Design)</small> · [Check every command, edit and push before it runs](#ctl-pre-exec-hooks) <small>(Implementation)</small> · [Have a playbook for a compromised agent session](#ctl-incident-playbook) <small>(Operation)</small>

<span id="sc-ci-confused-deputy"></span>

#### A pull request talks the review bot into leaking secrets

The PR description tells the CI agent to print its environment or to "fix" the workflow. The bot runs with pipeline secrets and repository write access, so it does.

**Use cases:** CI/CD agents · **Risks:** [LLM01](llm/2026/llm01.md "Prompt Injection") [ASI03](agentic/top10/asi03.md "Identity and Privilege Abuse") [ASI02](agentic/top10/asi02.md "Tool Misuse and Exploitation")

**Stopped by:** [Design CI agents as processors of attacker-controlled input](#ctl-ci-agent-design) <small>(Design)</small> · [Treat issues, PRs, READMEs, logs and fetched pages as untrusted](#ctl-untrusted-content) <small>(Implementation)</small> · [Give the agent short-lived, task-scoped credentials of its own](#ctl-scoped-credentials) <small>(Design)</small> · [Default-deny the agent's network egress](#ctl-egress) <small>(Design)</small> · [Record which tool, model and person produced each change](#ctl-audit-trail) <small>(Policy Gap Evaluation)</small> · [Log and watch what agents and AI-built apps do](#ctl-monitor-agents) <small>(Operation)</small>

<span id="sc-secret-in-context"></span>

#### Secrets end up in prompts, logs and commits

The assistant reads a .env file as context and sends it to the provider, then hard-codes the same key into a config file it commits.

**Use cases:** IDE assistant, Autonomous agent, Vibe-coded apps · **Risks:** [LLM02](llm/2026/llm02.md "Sensitive Information Disclosure") [DSGAI15](data-security/dsgai/dsgai15.md "Over-Broad Context Windows & Prompt Over-Sharing") [DSGAI02](data-security/dsgai/dsgai02.md "Agent Identity & Credential Exposure")

**Stopped by:** [Keep secrets and sensitive files out of the agent's context](#ctl-context-exclusion) <small>(Implementation)</small> · [Run SAST, dependency and secret scanning on AI code like any other](#ctl-scanners) <small>(Verification)</small> · [Give the agent short-lived, task-scoped credentials of its own](#ctl-scoped-credentials) <small>(Design)</small> · [Log and watch what agents and AI-built apps do](#ctl-monitor-agents) <small>(Operation)</small>

<span id="sc-markdown-exfil"></span>

#### Agent output smuggles data out through an image link

Injected instructions make the agent write a Markdown image whose URL carries code or secrets. Rendering the chat pane or PR comment sends them to the attacker's server.

**Real case:** [EchoLeak (Zero-Click Prompt Injection)](agentic/incidents.md) (May 2025): Critical zero-click exploit allowing a mere email to trigger Copilot into leaking confidential data (emails, files, chat logs) outside its intended scope. *The same exfiltration technique, in Microsoft 365 Copilot rather than a coding tool.*

**Use cases:** IDE assistant, Autonomous agent, CI/CD agents · **Risks:** [LLM10](llm/2026/llm10.md "Improper Output Handling") [LLM02](llm/2026/llm02.md "Sensitive Information Disclosure") [ASI01](agentic/top10/asi01.md "Agent Goal Hijack")

**Stopped by:** [Scan code, commits and agent output for hidden content](#ctl-unicode-scan) <small>(Verification)</small> · [Default-deny the agent's network egress](#ctl-egress) <small>(Design)</small> · [Treat issues, PRs, READMEs, logs and fetched pages as untrusted](#ctl-untrusted-content) <small>(Implementation)</small>

<span id="sc-vibe-open-door"></span>

#### A vibe-coded app ships without access control

The app does everything it was asked to, but any user can read every record through its API, and the database key sits in the front-end code.

**Use cases:** Vibe-coded apps · **Risks:** [ASI03](agentic/top10/asi03.md "Identity and Privilege Abuse") [DSGAI01](data-security/dsgai/dsgai01.md "Sensitive Data Leakage")

**Stopped by:** [Give generated code the same security requirements as any other](#ctl-security-reqs) <small>(Requirements)</small> · [Have a developer review the app before it goes live](#ctl-go-live-review) <small>(Verification)</small> · [Run SAST, dependency and secret scanning on AI code like any other](#ctl-scanners) <small>(Verification)</small> · [Know which agents, MCP servers, skills and apps are in use](#ctl-inventory) <small>(Policy Gap Evaluation)</small> · [Teach the failure modes that are new with agents](#ctl-train-devs) <small>(Training / Education)</small>

<span id="sc-iac-wildcard"></span>

#### The agent "fixes" a deployment by granting admin

Asked to get a failing deployment through, the agent widens an IAM policy to a wildcard and opens a security group to the internet. The pipeline applies it on merge.

**Use cases:** Infra and pipelines · **Risks:** [ASI03](agentic/top10/asi03.md "Identity and Privilege Abuse") [LLM03](llm/2026/llm03.md "Excessive Agency")

**Stopped by:** [Scan agent-written infrastructure and containers](#ctl-iac-scan) <small>(Verification)</small> · [Fail CI on changes to files that run automatically](#ctl-scope-gates) <small>(Verification)</small> · [Review the whole diff, not the agent's summary](#ctl-full-diff-review) <small>(Verification)</small> · [Keep agents away from production](#ctl-keep-from-prod) <small>(Design)</small> · [Give every AI change a human owner who approves it](#ctl-human-owner) <small>(Policy Gap Evaluation)</small>

<span id="sc-unpinned-action"></span>

#### A generated workflow pulls in a moving dependency

The agent adds a third-party action by tag and a build step that pipes a remote script into a shell. When either upstream changes, attacker code runs with the pipeline's secrets.

**Use cases:** CI/CD agents, Infra and pipelines · **Risks:** [LLM04](llm/2026/llm04.md "Supply Chain") [ASI04](agentic/top10/asi04.md "Agentic Supply Chain Vulnerabilities")

**Stopped by:** [Pin third-party actions and check generated build steps](#ctl-pin-actions) <small>(Verification)</small> · [Fail CI on changes to files that run automatically](#ctl-scope-gates) <small>(Verification)</small> · [Review the whole diff, not the agent's summary](#ctl-full-diff-review) <small>(Verification)</small> · [Give the agent short-lived, task-scoped credentials of its own](#ctl-scoped-credentials) <small>(Design)</small>

<small>Use cases, controls and scenarios are this guide's editorial synthesis (`sources/sdlc_usecases.yml`) of the OWASP Secure Coding with AI and AI Agent Security cheat sheets, the Agentic Top 10, Agentic Skills Top 10, MCP Top 10 and LLM Top 10. Real cases come from the Agentic Top 10 incident tracker.</small>
