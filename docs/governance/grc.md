---
title: AI governance, risk and compliance
description: A ten-step AI GRC programme built on the OWASP checklist, the framework crosswalk and the regulatory landscape.
---

# :material-clipboard-check-outline: AI governance, risk and compliance

<p class="lead" style="--accent:#f08c00">How to run AI security as a programme: what to do in which order, which frameworks each OWASP risk maps to, which regulations apply, and the evidence to keep. Each step points to the OWASP source and to the tools in the explorer.</p>

[:material-view-dashboard-variant-outline: Open the GRC workspace](https://akashtalole.github.io/AI-OWASP/grc.html){ .md-button .md-button--primary } [Maturity assessment](maturity.md){ .md-button } [Framework crosswalk](frameworks.md){ .md-button } [Regulations](regulations.md){ .md-button } [Risk register](risk-register.md){ .md-button }

## The programme in ten steps

### 1. Know what AI you run

Inventory every model, AI service, agent, MCP server and skill, with an owner, including the ones teams adopted on their own. Record them in your SBOM and AI-BOM.

**Where to start:** [OWASP AIBOM](https://akashtalole.github.io/AI-OWASP/projects.html?q=aibom) · [DSGAI03 Shadow AI & Unsanctioned Data Flows](../data-security/dsgai/dsgai03.md) · [Shadow AI detection in the monitor](https://akashtalole.github.io/AI-OWASP/monitor.html)

**OWASP checklist:** AI Asset Inventory ([checklist](governance-checklist.md), [tracker](https://akashtalole.github.io/AI-OWASP/grc.html?tab=checklist))

### 2. Assign ownership and policy

Name who is accountable for AI risk, publish an acceptable-use policy, and write a RACI chart for building, approving, operating and retiring AI systems.

**Where to start:** [Cybersecurity & Governance Checklist](governance-checklist.md) · [AI maturity self-assessment (OWASP AIMA)](https://akashtalole.github.io/AI-OWASP/grc.html?tab=maturity) · [AIMA worksheets](maturity.md) · [OWASP AI Exchange](https://owaspai.org/)

**OWASP checklist:** Governance, Establish Business Cases ([checklist](governance-checklist.md), [tracker](https://akashtalole.github.io/AI-OWASP/grc.html?tab=checklist))

### 3. Know your obligations

List the laws, regulations and contracts that apply where you operate and in your sector, and the obligations they put on autonomy, oversight, monitoring, incident reporting and the supply chain.

**Where to start:** [Regulation heatmap](https://akashtalole.github.io/AI-OWASP/grc.html?tab=regulations) · [State of Agentic Security](../agentic/state-of-agentic-security.md)

**OWASP checklist:** Regulatory, Legal ([checklist](governance-checklist.md), [tracker](https://akashtalole.github.io/AI-OWASP/grc.html?tab=checklist))

### 4. Assess the risk of each system

Threat-model each AI system, score its risks consistently, and keep a risk register with owners and treatment decisions.

**Where to start:** [Threat-model builder](https://akashtalole.github.io/AI-OWASP/assess.html) · [AI risk register](https://akashtalole.github.io/AI-OWASP/grc.html?tab=register) · [How to run the register](risk-register.md) · [Score vulnerabilities with OWASP AIVSS](https://akashtalole.github.io/AI-OWASP/aivss.html) · [Multi-Agent Threat Modeling](../agentic/multi-agent-threat-modeling.md)

**OWASP checklist:** Threat Modeling, Adversarial Risk ([checklist](governance-checklist.md), [tracker](https://akashtalole.github.io/AI-OWASP/grc.html?tab=checklist))

### 5. Map risks to controls and frameworks

Choose controls for each risk, and map them to the frameworks you report against (NIST AI RMF, ISO/IEC 42001, the EU AI Act, SOC 2 and others) so one control answers several requirements.

**Where to start:** [Framework crosswalk](https://akashtalole.github.io/AI-OWASP/grc.html?tab=frameworks) · [Control families](https://akashtalole.github.io/AI-OWASP/controls.html) · [OWASP Cheat Sheets for AI](../cheat-sheets.md)

**OWASP checklist:** Using or Implementing Large Language Model Solutions ([checklist](governance-checklist.md), [tracker](https://akashtalole.github.io/AI-OWASP/grc.html?tab=checklist))

### 6. Build and buy securely

Put the controls into the SDLC and into procurement: secure-by-design requirements, AISVS-based verification, model and risk cards, and supplier questions for AI vendors.

**Where to start:** [Secure AI-generated code](https://akashtalole.github.io/AI-OWASP/sdlc.html?view=code) · [OWASP AISVS](https://akashtalole.github.io/AI-OWASP/projects.html?q=aisvs)

**OWASP checklist:** Model Cards and Risk Cards ([checklist](governance-checklist.md), [tracker](https://akashtalole.github.io/AI-OWASP/grc.html?tab=checklist))

### 7. Test before and after release

Red-team models and agents, evaluate them continuously, and keep the results as evidence for the controls they test.

**Where to start:** [GenAI Red Teaming Guide](../red-teaming/red-teaming-guide.md) · [Red Team Vendor Evaluation](../red-teaming/red-team-vendor-eval.md) · [OWASP AI Testing Guide](https://akashtalole.github.io/AI-OWASP/projects.html?q=testing)

**OWASP checklist:** Testing, evaluation, verification and validation (TEVV), AI Red Teaming ([checklist](governance-checklist.md), [tracker](https://akashtalole.github.io/AI-OWASP/grc.html?tab=checklist))

### 8. Monitor in production

Log prompts, outputs, tool calls and agent actions, detect attacks and policy breaches, and keep the alerts as evidence that controls operate.

**Where to start:** [AI Security Monitor](https://akashtalole.github.io/AI-OWASP/monitor.html)

### 9. Respond to AI incidents

Extend incident response to AI: roles, playbooks for prompt injection, data leakage and rogue agents, and the regulatory reporting clocks that apply.

**Where to start:** [GenAI Incident Response](incident-response-guide.md) · [Agentic incidents tracker](../agentic/incidents.md)

### 10. Train people and measure

Train builders, reviewers and users on AI risks, and report a small set of metrics to leadership: coverage, open risks, incidents and control effectiveness.

**Where to start:** [Governance report for leadership](https://akashtalole.github.io/AI-OWASP/grc.html?tab=report) · [Audit evidence pack](https://akashtalole.github.io/AI-OWASP/grc.html?tab=evidence) · [OWASP training labs](https://akashtalole.github.io/AI-OWASP/projects.html?g=lab)

**OWASP checklist:** AI Security and Privacy Training ([checklist](governance-checklist.md), [tracker](https://akashtalole.github.io/AI-OWASP/grc.html?tab=checklist))

## Tools for each part

- **Measure where you are**: the [maturity self-assessment](https://akashtalole.github.io/AI-OWASP/grc.html?tab=maturity) scores the 24 practices of the OWASP AI Maturity Assessment, compares them with your targets and lists the questions that close each gap ([worksheets](maturity.md)).
- **Keep a risk register**: the [risk register](https://akashtalole.github.io/AI-OWASP/grc.html?tab=register) rates each risk of each AI system by likelihood and impact, records its treatment and residual rating, and links it to control families, framework controls and monitor detections ([how to run it](risk-register.md)).
- **Report to leadership**: the [governance report](https://akashtalole.github.io/AI-OWASP/grc.html?tab=report) combines maturity, register and checklist into one page, as Markdown or PDF.
- **Track the OWASP governance checklist**: the [checklist tracker](https://akashtalole.github.io/AI-OWASP/grc.html?tab=checklist) records a status, an owner and evidence for each item, and exports CSV or Markdown.
- **Answer an auditor**: the [audit evidence pack](https://akashtalole.github.io/AI-OWASP/grc.html?tab=evidence) lists, for each control of a framework, the OWASP risks it maps to and the detections, controls and SDLC checks that produce evidence.
- **Threat-model a system**: the [threat-model builder](https://akashtalole.github.io/AI-OWASP/assess.html) scores the OWASP risks for a system's components; add the top ones to the register.
- **Show controls operate**: the [AI Security Monitor](https://akashtalole.github.io/AI-OWASP/monitor.html) turns telemetry into alerts mapped to OWASP risks.

<small>The programme steps are this guide's editorial synthesis (`sources/grc.yml`) of the OWASP sources linked in each step. Not legal advice.</small>
