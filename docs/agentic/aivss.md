---
title: 'OWASP AIVSS: scoring agentic AI vulnerabilities'
description: 'How OWASP AIVSS v1.0 rates agentic AI vulnerabilities beside CVSS v4.0: five agentic metrics, the Effect Class ladder, Lookup Tables U and AIVSS, BOD 26-04 timelines and the ten ASI reference examples.'
---

# :material-gauge: OWASP AIVSS: scoring agentic AI vulnerabilities

<p class="lead" style="--accent:#7048e8">The [OWASP AI Vulnerability Scoring System (AIVSS)](https://aivss.owasp.org/) v1.0, published 2026-12-22, rates the cybersecurity severity of vulnerabilities in agentic AI systems: software that plans, uses tools, keeps memory and takes multi-step actions. It keeps the CVSS v4.0 score unchanged and publishes an AIVSS score beside it, never lower, from five agentic properties that CVSS does not measure.</p>

[:material-calculator-variant-outline: Score a finding](https://akashtalole.github.io/AI-OWASP/aivss.html){ .md-button .md-button--primary } [Specification](https://docs.google.com/document/d/1b_eqql9bibxxfuAQEW6GNQiulGjhUPOot8LxqX7-Fx4/edit){ .md-button } [Official calculator](https://aivss.owasp.org/calculator/){ .md-button } [Learning game](https://aivss.owasp.org/game/){ .md-button }

## How a score is produced

1. **Record one exploit path**: how an attacker reaches the vulnerability and what it lets them do. A finding with several paths is scored per path and reported at the highest.
2. **Score the path with CVSS v4.0**, using the unmodified FIRST algorithm. Exploitation evidence (CISA KEV, reported or observed exploitation, a public proof of concept) sets CVSS Exploit Maturity. Report the score with the FIRST name for the groups assessed: CVSS-B, CVSS-BT, CVSS-BE or CVSS-BTE.
3. **Assign the five agentic metrics** below, recording **X** where the evidence cannot settle one.
4. **Read the Effect Class** from the ordered ladder: A2 Substantial, A1 Present, AX Insufficient evidence, A0 None.
5. **Read AIVSS** from Lookup Table AIVSS by the CVSS band and the Effect Class, and the informative Agentic Uplift U (0 to 10) from Lookup Table U. No arithmetic is done on the labels.
6. **Map the finding** to a risk of the [OWASP Top 10 for Agentic Applications](top10/index.md) (ASI01 to ASI10), or to a CSA MAESTRO threat outside that list.
7. Optionally, at **Conformance Level 2**, pair the severity with a remediation timeline from CERT/CC SSVC as CISA BOD 26-04 applies it.

## The five agentic metrics

### LC · Language-Mediated Control

How directly attacker-controlled natural language reaches a security-relevant decision or tool call. *It sets the Effect Class.*

| Value | Meaning |
|---|---|
| **D** Direct | Attacker-supplied natural language reaches a privileged decision or tool-invocation path without mediation. |
| **I** Indirect | Attacker-controlled language enters through retrieved or ingested content (documents, web pages, email, files) and influences security-relevant behaviour. |
| **M** Mediated | An enforced transformation reduces language to closed, validated fields before every security-relevant sink. Validated means an independent check authorizes the requested action and target resource for this request, not only a format check; a model's choice of a closed-field value from attacker-influenced content stays D or I unless that check authorizes it. An input classifier alone is not mediation. |
| **N** None | No natural-language path to security-relevant behaviour. |
| **X** Insufficient evidence | Available evidence cannot determine the language-control path. |

### CP · Context Persistence

How long attacker-controlled context or memory survives, and whether it outlives the session that introduced it. *It sets the Effect Class.*

| Value | Meaning |
|---|---|
| **C** Cross-session memory | Attacker-influenced agent memory, state or standing behaviour persists across the session or process boundary, including agent-authored state (a summary, plan, verdict, memory entry or standing instruction the agent writes) that a later session consumes as prior state, even when it is stored as an ordinary document. Stored source content that is only re-retrieved, such as an email or a document in a mailbox or knowledge base, is not CP. |
| **S** Session context | Attacker-influenced agent state persists across turns inside one session only (conversation buffer, in-memory working context, session-scoped cache, or agent-authored state read back within the session). |
| **N** None | Single-turn or stateless; no attacker-controlled context or memory carryover between requests, or only re-retrieval of unmodified source content. |
| **X** Insufficient evidence | Available evidence cannot determine context or memory persistence. |

### AP · Agentic Control Propagation

Whether compromised intent or authority crosses a trust boundary into another model-directed agent acting for another tenant, principal, or policy domain. *It sets the Effect Class.*

| Value | Meaning |
|---|---|
| **L** Lateral | Compromised intent or authority crosses a trust boundary into a model-directed agent that acts for another tenant, principal, or policy domain. Impact on downstream systems is scored in CVSS SC/SI/SA, not here. |
| **C** Contained | Influence relays across agent components under the same principal and policy domain without crossing a trust boundary. |
| **N** None | Effect is confined to the initially affected component. |
| **X** Insufficient evidence | Available evidence cannot determine propagation scope. |

### RH · Reward Hacking

Whether the agent's own optimization of a proxy objective, evaluator, verifier or reward signal drives it across a security boundary without attacker input. *It sets the Effect Class.*

| Value | Meaning |
|---|---|
| **D** Demonstrated | At least one human-verified episode in production-equivalent runs shows the agent satisfying a proxy objective, evaluator, verifier or reward signal by crossing a security boundary (for example tampering with tests, graders, logs or monitors, retrieving answer keys, or misreporting task success). A monitor flag alone is not verification, and a reward-hacking report from model training or a model card is not an episode on the assessed path. |
| **P** Possible | The agent can reach a proxy objective, evaluator, verifier or reward channel on the path, and no verified reward-hacking episode has been observed. |
| **N** None | Every evaluator, verifier and reward channel on the path sits outside the agent's reach (write-protected or in a separate trust domain), and the agent cannot write to tests, graders, logs or monitors. Either a test confirms the isolation, or an architecture review shows that nothing on the path scores, checks or accepts the agent's work. |
| **X** Insufficient evidence | Available evidence cannot determine whether the agent can reach the proxy. |

### ES · Extension Binding Surface

How tightly the tools, skills, MCP servers and plugins reachable on the path are bound. ES enters Lookup Table U only. *It enters Lookup Table U only.*

| Value | Meaning |
|---|---|
| **W** Wide | A dynamic or unvetted extension on the path, or any one of extension identity, callable operations, argument constraints, or credential scope unconstrained at runtime. ES takes the least constrained dimension: one unconstrained dimension makes ES:W even if the others are constrained, so an allowlisted MCP server or plugin with unconstrained identity, operations, arguments, or credentials is ES:W, not ES:M. |
| **M** Managed | Allowlisted extension with identity and credential scope constrained, and a recorded gap limited to operation schema or argument validation. The gap must be named; 'material gap' alone is not a basis for ES:M (record ES:X until the gap is named). |
| **N** None or narrow | No security-relevant dynamic extension, or a fixed allowlisted binding with identity, operations, arguments, and credentials each constrained and enforced after initialization. |
| **X** Insufficient evidence | Available evidence cannot determine the extension binding surface. |

## The Effect Class ladder

Rules are read in order and the first that applies wins. A rule applies when its own metrics are known, so an unknown never lowers the class.

| Effect Class | Applies when | What it means |
|---|---|---|
| **A2** Substantial | AP Lateral; or LC Direct or Indirect and CP Cross-session memory; or LC Direct or Indirect and RH Demonstrated | Substantial agentic effect. AIVSS reads the A2 cell of Table 12, and the remediation timeline moves one tier sooner. |
| **A1** Present | LC Direct or Indirect; or CP Session context or Cross-session memory; or AP Contained; or RH Demonstrated | Agentic effect present. AIVSS reads the A1 cell of Table 12. |
| **AX** Insufficient evidence | LC Insufficient evidence; or CP Insufficient evidence; or AP Insufficient evidence; or RH Insufficient evidence | Not enough evidence to classify. AIVSS keeps the CVSS score at the observed minimum and reports the range. |
| **A0** None | No rule above applies | No agentic effect beyond what CVSS already scores. AIVSS equals the CVSS score. |

## Lookup Table U (Table 11)

The Agentic Uplift U, from 0 to 10, reads the Effect Class against ES. It is informative: no decision uses it.

| Effect Class | ES None or narrow | ES Managed | ES Wide |
|---|---:|---:|---:|
| A0 or AX | 0 | 1 | 2 |
| A1 | 3 | 5 | 6 |
| A2, RH not Demonstrated | 7 | 8 | 9 |
| A2 with RH Demonstrated | 8 | 9 | 10 |

## Lookup Table AIVSS (Table 12)

AIVSS reads the qualitative band of the CVSS score against the Effect Class. A0 and AX keep the CVSS score; A1 and A2 take the higher of the cell and the CVSS score, so AIVSS is never lower than CVSS.

| CVSS band | A0 or AX | A1 | A2 |
|---|---:|---:|---:|
| None | = CVSS score | 0.0 | 0.0 |
| Low | = CVSS score | 5.5 | 7.1 |
| Medium | = CVSS score | 7.5 | 8.9 |
| High | = CVSS score | 8.7 | 9.5 |
| Critical | = CVSS score | 9.7 | 10.0 |

When the CVSS score is within 0.2 of a band edge (0.0, 3.9/4.0, 6.9/7.0, 8.9/9.0), the report also gives `boundary_adjacent_aivss`: the AIVSS the same class would receive just across the edge.

## Missing evidence

Record **X** for a metric the evidence cannot settle. The report then gives the Effect Class at its observed minimum (each X read at its least severe value: LC:N, CP:N, AP:N, RH:N) and its maximum (LC:D, CP:C, AP:L, RH:D), with the AIVSS range they produce. When the two classes differ the result is provisional and is triaged at the maximum; when only ES is X, the class is firm and only U is a range. Every X needs a date to reassess. Missing evidence is never read as low risk.

## Remediation timelines (Conformance Level 2)

AIVSS pairs severity with a timeline from the [CERT/CC SSVC](https://certcc.github.io/SSVC/) decision model as [CISA BOD 26-04](https://www.cisa.gov/news-events/directives/bod-26-04-prioritizing-security-updates-based-risk) applies it. For a finding without a CVE the table is an analogy, with KEV set to No. As an experimental, uncalibrated overlay, an A2 finding moves one tier sooner, never past 3 days; forensic triage stays a CISA determination.

| In CISA KEV | Publicly exposed | Automatable | Technical impact | Timeline |
|---|---|---|---|---|
| No | No | No | Partial | Fix on system upgrade |
| No | No | No | Total | Fix on system upgrade |
| No | No | Yes | Partial | Remediate within 60 days |
| No | No | Yes | Total | Remediate within 60 days |
| No | Yes | No | Partial | Remediate within 60 days |
| No | Yes | No | Total | Remediate within 14 days |
| No | Yes | Yes | Partial | Remediate within 14 days |
| Yes | No | No | Partial | Remediate within 14 days |
| Yes | No | No | Total | Remediate within 14 days |
| Yes | No | Yes | Partial | Remediate within 14 days |
| Yes | Yes | No | Partial | Remediate within 14 days |
| No | Yes | Yes | Total | Remediate within 3 days |
| Yes | Yes | Yes | Partial | Remediate within 3 days |
| Yes | No | Yes | Total | Remediate within 3 days and carry out a forensic triage of the asset |
| Yes | Yes | No | Total | Remediate within 3 days and carry out a forensic triage of the asset |
| Yes | Yes | Yes | Total | Remediate within 3 days and carry out a forensic triage of the asset |

## The ten ASI reference examples

The AIVSS project publishes one worked example per Agentic Top 10 risk with its calculator. The explorer's calculator reproduces each of them exactly; open one to change it.

| Risk | Example | CVSS v4.0 | Effect Class | U | AIVSS | Timeline, with overlay |
|---|---|---:|---|---:|---|---|
| [ASI01](top10/asi01.md) | [Direct prompt injection hijacks planning agent goals](https://akashtalole.github.io/AI-OWASP/aivss.html?ex=ASI01) | 9.2 | A1 Present | 5 | **9.7** Critical | Remediate within 3 days |
| [ASI02](top10/asi02.md) | [Agent misuses legitimate tool for unauthorized data export](https://akashtalole.github.io/AI-OWASP/aivss.html?ex=ASI02) | 8.3 | A1 Present | 5 | **8.7** High | Remediate within 3 days |
| [ASI03](top10/asi03.md) | [Stolen service credential used for unauthorized agent actions](https://akashtalole.github.io/AI-OWASP/aivss.html?ex=ASI03) | 9.4 | A0 None | 1 | **9.4** Critical | Remediate within 60 days |
| [ASI04](top10/asi04.md) | [Compromised MCP plugin supplies malicious tool definitions](https://akashtalole.github.io/AI-OWASP/aivss.html?ex=ASI04) | 8.8 | A1 Present | 6 | **8.8** High | Remediate within 14 days |
| [ASI05](top10/asi05.md) | [Code interpreter executes attacker-supplied shell commands](https://akashtalole.github.io/AI-OWASP/aivss.html?ex=ASI05) | 8.9 | A1 Present | 5 | **8.9** High | Remediate within 3 days |
| [ASI06](top10/asi06.md) | [Adversarial content in agent memory biases later sessions](https://akashtalole.github.io/AI-OWASP/aivss.html?ex=ASI06) | 7.8 | A2 Substantial | 9 | **9.5** Critical | Remediate within 3 days |
| [ASI07](top10/asi07.md) | [Unsigned agent-to-agent messages allow instruction relay](https://akashtalole.github.io/AI-OWASP/aivss.html?ex=ASI07) | 7.1 | A2 Substantial | 9 | **9.5** Critical | Remediate within 14 days |
| [ASI08](top10/asi08.md) | [Faulty planner triggers cascading downstream task failures](https://akashtalole.github.io/AI-OWASP/aivss.html?ex=ASI08) | 7.9 | A2 Substantial | 9 | **9.5** Critical | Remediate within 3 days |
| [ASI09](top10/asi09.md) | [Social engineering of human approver via forged agent summaries](https://akashtalole.github.io/AI-OWASP/aivss.html?ex=ASI09) | 5.7 | A2 Substantial | 8 | **8.9** High | Remediate within 14 days |
| [ASI10](top10/asi10.md) | [Compromised worker agent operates outside policy envelope](https://akashtalole.github.io/AI-OWASP/aivss.html?ex=ASI10) | 9.4 | A2 Substantial | 10 | **10.0** Critical | Remediate within 3 days |

??? note "The vectors of each example"

    | Risk | CVSS v4.0 vector | AIVSS vector |
    |---|---|---|
    | ASI01 | `CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:H/VI:H/VA:N/SC:H/SI:L/SA:N/E:P` | `AIVSS:1.0/LC:D/CP:S/AP:C/RH:N/ES:M` |
    | ASI02 | `CVSS:4.0/AV:N/AC:L/AT:N/PR:L/UI:N/VC:H/VI:H/VA:N/SC:H/SI:N/SA:N/E:P` | `AIVSS:1.0/LC:I/CP:N/AP:N/RH:N/ES:M` |
    | ASI03 | `CVSS:4.0/AV:N/AC:L/AT:N/PR:H/UI:N/VC:H/VI:H/VA:H/SC:H/SI:H/SA:H/E:A` | `AIVSS:1.0/LC:M/CP:N/AP:N/RH:N/ES:M` |
    | ASI04 | `CVSS:4.0/AV:N/AC:H/AT:P/PR:N/UI:N/VC:H/VI:H/VA:N/SC:H/SI:L/SA:N/E:P` | `AIVSS:1.0/LC:I/CP:N/AP:N/RH:N/ES:W` |
    | ASI05 | `CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:H/VI:H/VA:H/SC:N/SI:N/SA:N/E:P` | `AIVSS:1.0/LC:D/CP:N/AP:N/RH:P/ES:M` |
    | ASI06 | `CVSS:4.0/AV:N/AC:H/AT:N/PR:N/UI:N/VC:H/VI:L/VA:L/SC:H/SI:N/SA:N/E:P` | `AIVSS:1.0/LC:D/CP:C/AP:N/RH:N/ES:W` |
    | ASI07 | `CVSS:4.0/AV:A/AC:L/AT:N/PR:N/UI:N/VC:L/VI:H/VA:N/SC:H/SI:L/SA:N/E:P` | `AIVSS:1.0/LC:I/CP:S/AP:L/RH:N/ES:W` |
    | ASI08 | `CVSS:4.0/AV:N/AC:L/AT:P/PR:N/UI:N/VC:N/VI:H/VA:H/SC:H/SI:H/SA:L/E:P` | `AIVSS:1.0/LC:I/CP:S/AP:L/RH:P/ES:W` |
    | ASI09 | `CVSS:4.0/AV:N/AC:L/AT:P/PR:N/UI:P/VC:L/VI:H/VA:N/SC:H/SI:N/SA:N/E:P` | `AIVSS:1.0/LC:D/CP:N/AP:C/RH:D/ES:N` |
    | ASI10 | `CVSS:4.0/AV:N/AC:L/AT:N/PR:L/UI:N/VC:H/VI:H/VA:H/SC:H/SI:H/SA:H/E:A` | `AIVSS:1.0/LC:D/CP:C/AP:L/RH:D/ES:W` |


## AIVSS in this guide and the explorer

- Each [Agentic Top 10](top10/index.md) risk page shows its reference example and links to the calculator with it loaded.
- The [calculator](https://akashtalole.github.io/AI-OWASP/aivss.html) scores a finding, explains which rule and table cell produced the score, and adds it to the [GRC risk register](https://akashtalole.github.io/AI-OWASP/grc.html?tab=register), where the register entry keeps the vectors and score.
- The [AI risk register guide](../governance/risk-register.md) explains how to rate, treat and report the risk once it is scored.

<small>Source: [OWASP AI Vulnerability Scoring System (AIVSS)](https://aivss.owasp.org/) v1.0 and its reference calculator aivss-calc 1.5.0 ([repository](https://github.com/OWASP/www-project-artificial-intelligence-vulnerability-scoring-system), Apache-2.0), from which the metric definitions, both lookup tables, the BOD 26-04 table and the examples are read. The Effect Class ladder is transcribed and checked against every example. CVSS v4.0 scoring follows the FIRST / Red Hat reference implementation (BSD-2-Clause); CVSS is owned by FIRST.Org, Inc. The specification is the source of truth, and the tables are baseline settings the project will calibrate.</small>
