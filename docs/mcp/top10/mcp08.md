---
title: MCP08:2025 Lack of Audit and Telemetry
description: Limited telemetry from MCP servers and agents impedes investigation and incident response. Maintain detailed logs of tool invocations, context changes, and user-agent interactions with immutable audit trails.
---

# MCP08:2025 Lack of Audit and Telemetry

<div class="risk-hero" style="--accent:#0ca678">
<div class="risk-hero__rank">#8</div>
<div class="risk-hero__body">
<div class="risk-hero__list">MCP Top 10 (2025)</div>
<p>Limited telemetry from MCP servers and agents impedes investigation and incident response. Maintain detailed logs of tool invocations, context changes, and user-agent interactions with immutable audit trails.</p>
<div class="risk-hero__stats"><span class="stat"><b>8</b> checks</span><span class="stat"><b>8</b> mitigations</span><span class="stat"><b>4</b> scenarios</span></div>
</div>
</div>

## :material-text-box-outline: Description

MCP (Model Context Protocol) systems often orchestrate complex, autonomous workflows — performing data retrieval, tool execution, and decision-making with minimal human intervention. When audit logging and telemetry are absent or poorly implemented, organizations lose visibility into what actions agents perform, what data they access, and how decisions are made. A lack of comprehensive logging not only undermines incident response and forensic analysis, but also obscures compliance violations, insider abuse, and model misbehavior. In AI-integrated environments, this gap becomes even more critical — an unmonitored agent can silently perform sensitive operations or exfiltrate data for weeks without detection.

## :material-view-dashboard-outline: Breakdown

=== ":material-flash-alert-outline: Impact (6)"

    1. No traceability for agent actions or context decisions — making root-cause investigation impossible.
    2. Compliance failure with regulatory frameworks (GDPR, PCI DSS, ISO 27001) that require activity and access logs.
    3. Delayed breach detection, increasing dwell time and damage from malicious or accidental misuse.
    4. Integrity loss, as organizations cannot verify whether an outcome or decision originated from valid sources.
    5. Operational blind spots, making it impossible to detect model drift, behavioral anomalies, or prompt injections in real time.
    6. Regulatory penalties and reputation damage from inability to demonstrate due diligence or data governance.

=== ":material-clipboard-check-outline: Am I vulnerable? (8)"

    Your MCP environment is likely vulnerable if:

    - [ ] Agent activity is not logged in a structured, centralized format (JSON, OpenTelemetry, etc.).
    - [ ] Logs are stored locally, deleted frequently, or lack integrity protections.
    - [ ] Tool invocations, prompt contents, and system events are not captured or correlated.
    - [ ] The environment has no integration with SIEM/XDR or centralized monitoring platforms.
    - [ ] Logs do not include user identity, timestamps, or schema versioning.
    - [ ] There is no alerting for anomalous tool use, unauthorized API calls, or unexpected model behaviors.
    - [ ] Privacy concerns led to overly broad log suppression instead of redaction or anonymization.
    - [ ] Audit retention policies are undefined or do not align with compliance requirements.

=== ":material-shield-check-outline: Mitigations (8)"

    1. **Implement Structured, Tamper-Evident Logging**
        - Log all agent actions, tool invocations, schema versions, and context snapshots in a structured format (JSON, CEF, OTEL). Apply cryptographic hashing (HMAC, SHA-256) to log files for integrity. Store logs in append-only or write-once media (e.g., AWS S3 Object Lock, WORM storage).
        - Include essential fields: timestamp, agent\_id, session\_id, tool\_invoked, parameters\_used, response\_summary, user\_identity (if applicable)
    2. **Integrate with SIEM, XDR, or Centralized Monitoring**
        - Forward MCP logs to enterprise SIEM systems (Splunk, ELK, Sentinel, Chronicle, etc.) for correlation.
        - Establish automated alert rules for high-risk activities (e.g., tool execution involving sensitive data).
        - Use Extended Detection and Response (XDR) systems to correlate agent behaviors with network or endpoint signals.
    3. **Protect Sensitive Data in Logs**
        - Implement PII-safe logging: tokenize or mask user identifiers and redact sensitive fields before storage.
        - Use field-level encryption for secrets, tokens, or confidential context entries.
        - Apply data classification labels to log streams to govern retention and access.
    4. **Establish Behavioral Baselines**
        - Collect telemetry to build a behavioral profile of normal agent operations.
        - Use anomaly detection or ML-based behavioral analytics to flag deviations (e.g., unexpected API calls, unusual output patterns).
        - Regularly review and update baseline thresholds.
    5. **Enforce Access Control & Segregation of Duties**
        - Restrict who can access logs — separate operational monitoring from security investigations.
        - Require dual authorization for log deletion or retention changes.
        - Apply least privilege and auditing on logging subsystems themselves.
    6. **Implement Real-Time Observability**
        - Use OpenTelemetry or equivalent frameworks to trace requests across the MCP pipeline — from prompt creation to tool invocation.
        - Tag every trace with session and schema identifiers to enable end-to-end correlation.
        - Display agent performance and behavior dashboards for operational visibility.
    7. **Retention & Compliance Policies**
        - Align log retention with applicable frameworks (e.g., PCI DSS: 1 year minimum).
        - Automatically archive or purge logs per retention schedule.
        - Periodically verify that retention, encryption, and deletion processes function as intended.
    8. **Continuous Audit & Verification**
        - Conduct periodic audit drills to ensure investigators can reconstruct events from logs.
        - Test integrity checks — attempt to tamper with logs and validate detection alerts.
        - Implement audit trail self-verification, where logs cross-reference session data for consistency.

=== ":material-radar: Detection (5)"

    1. Gaps or inconsistencies in audit trails
    2. Unexplained spikes in API billing, latency, or resource consumption
    3. Lack of log entries during active usage periods
    4. Incident response teams reporting “no data available” during investigations
    5. Sudden drop in telemetry ingestion volume

=== ":material-fire-extinguisher: Response (5)"

    1. Re-enable detailed logging at all MCP layers (agent, tool, and network).
    2. Deploy forwarders to send logs to central SIEM/XDR with retention guarantees.
    3. Implement masking and pseudonymization to balance privacy and audit needs.
    4. Reconstruct minimal timeline from external system logs (firewalls, proxies).
    5. Perform root-cause review and enforce mandatory logging for all MCP agents.

=== ":material-sword-cross: Scenarios (4)"

    ??? example "Scenario 1 – Silent Exfiltration"
        An MCP agent in a healthcare analytics system is compromised. It begins exporting small amounts of patient data via legitimate tool calls. Because detailed telemetry is disabled, no alerts are generated. The breach remains undetected for months.

    ??? example "Scenario 2 – Insider Manipulation"
        A developer disables telemetry for a testing session and uses the agent to extract pricing model data. Without audit trails, no accountability can be established, and the insider’s activity goes unnoticed.

    ??? example "Scenario 3 – Prompt Injection Leading to Data Theft"
        A malicious PDF introduces an instruction causing the agent to retrieve credentials and send them to an external domain. No logs exist for context transformations or network calls, preventing forensics or mitigation.

    ??? example "Scenario 4 – Drift Without Detection"
        A compliance bot slowly drifts in behavior after multiple retraining cycles, approving actions that violate policy. Without telemetry and drift baselines, no one notices the change until an audit months later.

=== ":material-book-open-variant: References (6)"

    - [MCP Specification — Server Capabilities: Logging](https://modelcontextprotocol.io/specification/draft/basic/utilities/logging) — Official MCP logging capability specification
    - [MCP Specification — Security Best Practices](https://modelcontextprotocol.io/specification/draft/basic/security_best_practices) — Protocol-level guidance on audit trails and monitoring
    - [Context Engineering is the Key to Unlocking AI Agents in DevOps](https://devops.com/context-engineering-is-the-key-to-unlocking-ai-agents-in-devops-2/) — Observability patterns for agent systems including MCP telemetry
    - [Securing the Model Context Protocol: Risks, Controls, and Governance](https://arxiv.org/pdf/2511.20920) — Academic framework covering audit and telemetry requirements for MCP
    - [MCP Security: The Current Situation](https://www.redhat.com/en/blog/mcp-security-current-situation) — Red Hat analysis including observability gaps in MCP deployments
    - [Model Context Protocol Security: Critical Vulnerabilities Every CISO Must Address](https://www.esentire.com/blog/model-context-protocol-security-critical-vulnerabilities-every-ciso-should-address-in-2025) — eSentire overview of logging and detection gaps

## :material-cloud-outline: On Azure and AWS

- **Azure** <span class="tag tag--off">official</span> — <span class="covl covl--full">Full coverage</span> [Azure Monitor Log Analytics](https://learn.microsoft.com/en-us/azure/azure-monitor/logs/log-analytics-overview){ .svc .svc--azure } [Azure Monitor Application Insights](https://learn.microsoft.com/en-us/azure/azure-monitor/app/app-insights-overview){ .svc .svc--azure } [Azure Monitor](https://learn.microsoft.com/en-us/azure/azure-monitor/fundamentals/overview){ .svc .svc--azure } [Microsoft Sentinel](https://learn.microsoft.com/en-us/azure/sentinel/overview){ .svc .svc--azure } [Microsoft Defender for Cloud](https://learn.microsoft.com/en-us/azure/defender-for-cloud/ai-threat-protection){ .svc .svc--azure } [Microsoft Defender XDR](https://learn.microsoft.com/en-us/defender-xdr/microsoft-365-defender){ .svc .svc--azure } [Azure Storage](https://learn.microsoft.com/en-us/azure/storage/common/storage-introduction){ .svc .svc--azure } [Microsoft Agent 365](https://learn.microsoft.com/en-us/microsoft-agent-365/overview){ .svc .svc--azure } — [Microsoft guide](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp08-telemetry/)
- **AWS** <span class="tag tag--ed">editorial</span> — [AWS CloudTrail](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-user-guide.html){ .svc .svc--aws } [Amazon CloudWatch](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html){ .svc .svc--aws } [AgentCore Observability](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/observability.html){ .svc .svc--aws } [AWS Security Hub](https://docs.aws.amazon.com/securityhub/latest/userguide/what-is-securityhub.html){ .svc .svc--aws }<br><small>Log tool invocations and identities end to end, alarm on anomalies and centralise findings.</small>

Official = the vendor's own mapping; editorial = this guide's closest services. See [cloud mappings](../../cloud/index.md).

## :material-file-document-check-outline: OWASP Cheat Sheets

- [MCP (Model Context Protocol) Security](https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [Verifying Third-Party Agent Execution Evidence](https://cheatsheetseries.owasp.org/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>

## :material-link-variant: Related risks across OWASP lists

**Closest entries in the other lists**

[T8 · Repudiation & Untraceability](../../agentic/threat-taxonomy.md#t8){ .chip .chip--agentic } [DSGAI14 · Excessive Telemetry & Monitoring Leakage](../../data-security/dsgai/dsgai14.md){ .chip .chip--data }

<small>:material-pencil-outline: Editorial mapping by this guide, not part of the OWASP source. See the [crosswalk](../../crosswalk.md).</small>

<div class="page-nav" markdown>
[:material-arrow-left: MCP07:2025 Insufficient Authentication & Authorization](mcp07.md){ .md-button } [:material-view-grid-outline: All MCP Top 10 (2025)](index.md){ .md-button } [MCP09:2025 Shadow MCP Servers :material-arrow-right:](mcp09.md){ .md-button }
</div>

!!! quote "Source"
    Converted from **[OWASP MCP Top 10 (2025)](https://owasp.org/projects/mcp-top-10?tab=top10)** ([Markdown source](https://github.com/OWASP/www-project-mcp-top-10/blob/main/2025/MCP08-2025%E2%80%93Lack-of-Audit-and-Telemetry.md), snapshot 2026-07-29) — OWASP Foundation, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The project is a beta (v0.1) and still changing; consult the original for the current text.
