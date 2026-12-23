---
title: Running an AI risk register
description: How to rate, treat, link and report the risks of each AI system, using the OWASP risk lists, the framework crosswalk and the AI Security Monitor.
---

# :material-table-alert: Running an AI risk register

<p class="lead" style="--accent:#f08c00">A risk register turns the OWASP lists into decisions: which risks apply to which AI system, how bad each one is, who owns it, what you are doing about it, and what is left once the controls are in place.</p>

[:material-view-dashboard-variant-outline: Open the risk register](https://akashtalole.github.io/AI-OWASP/grc.html?tab=register){ .md-button .md-button--primary } [Threat-model builder](https://akashtalole.github.io/AI-OWASP/assess.html){ .md-button }

## One entry, one risk to one system

| Field | What to record | Why |
|---|---|---|
| AI system | The model, application, agent or pipeline, from your [AI inventory](grc.md#1-know-what-ai-you-run) | Risks differ by exposure, data and autonomy, so rate them per system |
| OWASP risk | An id from the LLM, Agentic, Agentic Skills, MCP or GenAI Data Security lists | Gives a shared name, the OWASP mitigations, and the [framework mappings](frameworks.md) |
| Inherent rating | Likelihood × impact before your controls | Shows why the risk matters |
| Treatment | Mitigate, avoid, transfer or accept | The decision, with who made it |
| Residual rating | Likelihood × impact with the controls in place | What leadership is actually accepting |
| Owner and review date | A named person, and when the rating is next checked | Risks without owners do not get treated |
| Evidence | Tests, monitor detections, decision records | What an auditor will ask for |

## Rating scale

A 5 × 5 scale, written for AI systems. The score is likelihood × impact, from 1 to 25.

| Rating | Likelihood | What it means | Impact | What it means |
|---:|---|---|---|---|
| **1** | **Rare** | Needs a capability or access few attackers have, and no known technique works against this system. | **Minimal** | No sensitive data, no actions with effect beyond the session; easily corrected. |
| **2** | **Unlikely** | A known technique exists, but this system's exposure or existing controls make success improbable. | **Minor** | Wrong or harmful output reaches a few users; internal data of low sensitivity exposed. |
| **3** | **Possible** | Public techniques work against systems like this one; it is reachable by the people who would use them. | **Moderate** | Confidential data exposed, or an agent takes an unwanted action that can be reversed. |
| **4** | **Likely** | Exposed to untrusted input or users, with weak or untested controls; expected to happen within a year. | **Major** | Personal or regulated data exposed, irreversible actions, or a reportable incident. |
| **5** | **Almost certain** | Already seen against this system or its peers, or trivially exploitable as deployed. | **Severe** | Safety, legal or financial harm at scale, loss of control over agents, or regulatory breach. |

| Score | Band |
|---|---|
| 1–4 | Low |
| 5–9 | Medium |
| 10–16 | High |
| 17–25 | Critical |

**Risk appetite** is the highest residual score you accept without further treatment; the register offers 4, 6, 9, 12, 16, and starts at 9. Set it once, with leadership, and apply it to every system. A risk above appetite needs treatment; accepting it anyway needs a named, senior sign-off recorded in the register.

## Treatment

- **Mitigate** (add controls)
- **Avoid** (change or drop the use)
- **Transfer** (contract, insurance)
- **Accept** (signed off)

Mitigation is the usual answer for the OWASP risks. Each risk page in this guide lists the OWASP mitigations; the [control families](https://akashtalole.github.io/AI-OWASP/controls.html) group them, and the register shows the families, framework controls and monitor detections for each risk.

## Where the risks come from

1. **Threat-model the system.** The [threat-model builder](https://akashtalole.github.io/AI-OWASP/assess.html) scores every OWASP risk for the components a system has, its exposure, data and autonomy.
2. **Start the register from a system type.** In the register, *Add its top risks* adds the eight risks the same engine rates highest for a system type, with a *draft rating* from its band (critical 4 × 5, high 4 × 4, medium 3 × 3, low 2 × 2). Re-rate each one for your system.
3. **Add what you learn.** Red-team findings, incidents, new tools or MCP servers, model upgrades and supplier changes each add or re-rate risks.

## Linking risks to controls and frameworks

Each OWASP risk in the register links to:

- the **framework controls** it maps to in the [OWASP crosswalk](frameworks.md): NIST AI RMF, ISO/IEC 42001, the EU AI Act, MITRE ATLAS and 22 more;
- the **control families** on this site that carry the OWASP mitigations; and
- the **detections** in the [AI Security Monitor](https://akashtalole.github.io/AI-OWASP/monitor.html) whose alerts show the controls working.

That chain lets one register answer the risk-assessment and risk-treatment requirements of several frameworks, such as ISO/IEC 42001's AI risk assessment and treatment, and the Map, Measure and Manage functions of NIST AI RMF. The [audit evidence pack](https://akashtalole.github.io/AI-OWASP/grc.html?tab=evidence) runs the same chain from the framework side.

## Review and report

- Review **critical and high** residual risks at least monthly, and the rest at least quarterly.
- Re-rate a risk after an incident, a red-team finding, a model or prompt change, a new tool or data source, or a change of supplier.
- Close a risk only when the system is retired or the risk no longer applies; keep the entry for the audit trail.
- Report to leadership with the [governance report](https://akashtalole.github.io/AI-OWASP/grc.html?tab=report): open risks above appetite, risks without owners, accepted risks awaiting sign-off, the maturity gaps and checklist progress.

<small>The scale, bands, treatments and review cadence are this guide's editorial defaults (`sources/grc.yml`), in the common 5 × 5 form; adapt them to your organisation's risk framework. Not legal advice.</small>
