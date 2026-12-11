---
title: SDLC wayfinder for AI security
description: OWASP projects mapped to the software development life cycle, with the OWASP AI security resources for each stage.
---

# :material-sign-direction: SDLC wayfinder

<p class="lead" style="--accent:#1f3c88">OWASP's <a href="https://owasp.org/projects">Application Security Wayfinder</a> maps its projects to the stages of the SDLC (from the <a href="https://owasp.org/projects/integration-standards">Integration Standards Project</a>). Each stage below lists those projects and, beside them, the OWASP AI security resources that belong there.</p>

[:material-view-dashboard-variant-outline: Open the interactive wayfinder](https://akashtalole.github.io/AI-OWASP/sdlc.html){ .md-button .md-button--primary }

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
