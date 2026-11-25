---
title: "Analyze"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/application_security/analyze
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Analyze."
relates_to:
  - by-subject/gitlab/user/gitlab-user-application-security-analyze-2.md
---

# Analyze

> Source: https://docs.gitlab.com/user/application_security/analyze · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Analyze.

Analysis is the third phase of the vulnerability management lifecycle: detect, triage, analyze,
remediate.

Analysis is the process of evaluating the details of a vulnerability to determine if it can and
should be remediated. Vulnerabilities can be triaged in bulk, but analysis must be done individually.
As part of a risk management framework, analysis helps ensure resources are applied where they're
most effective. Use the data contained in the security dashboard and the vulnerability report to
prioritize analysis of vulnerabilities according to their severity and associated risk.

## Scope

The scope of the analysis phase is all those vulnerabilities that have been through the triage phase
and confirmed as needing further action.

Filter the vulnerability report to identify vulnerabilities needing analysis:

- Status: Confirmed

## Risk analysis

You should conduct vulnerability analysis according to a risk assessment framework. If you're not
already using a risk assessment framework, consider the following:

- [SANS Institute Vulnerability Management Framework](https://www.sans.org/blog/the-vulnerability-assessment-framework/)
- [OWASP Threat and Safeguard Matrix (TaSM)](https://owasp.org/www-project-threat-and-safeguard-matrix/)

If available, use the
[Security Analyst Agent](by-subject/gitlab/user/gitlab-user-application-security-security-analyst-agent.md)
to accelerate your vulnerability analysis. The agent efficiently triages, assesses, and remediates
security findings by providing insights, risk assessments, and remediation guidance.

Calculating the risk score of a vulnerability depends on criteria that are specific to your
organization. A basic risk score formula is:

Risk = Likelihood x Impact

Both the likelihood and impact numbers vary according to the vulnerability and your environment.
Determining these numbers and calculating a risk score may require some information not available in
GitLab. Instead, you must calculate these according to your risk management framework. After
calculating these, record them in the issue you raised for the vulnerability.

Generally, the amount of time and effort spent on a vulnerability should be proportional to its
risk. For example, you might choose to analyze only vulnerabilities of critical and high risk and
dismiss the rest. You should make this decision according to your risk threshold for
vulnerabilities.

## Analysis strategies

Try these strategies to focus on the most important vulnerabilities first.

### Prioritize vulnerabilities of highest severity

To help identify vulnerabilities of highest severity:

- If you've not already done this in the triage phase, use the
  [Vulnerability Prioritizer CI/CD component](https://docs.gitlab.com/user/vulnerabilities/risk_assessment_data.md#vulnerability-prioritizer)
  to help prioritize vulnerabilities for analysis.
- For each group, filter the vulnerability report to prioritize vulnerabilities needing analysis:

  - Status: Confirmed
  - Activity: Still detected
  - Group by: Severity
- Prioritize vulnerability analysis of your highest-risk projects - for example, applications
  deployed to customers.

### Prioritize vulnerabilities that have a solution available

Some vulnerabilities have a solution available, for example "Upgrade from version 13.2 to 13.8".
This reduces the time taken to analyze and remediate these vulnerabilities. Some solutions are
available only if GitLab Duo is enabled.

Filter the vulnerability report to identify vulnerabilities that have a solution available.

- For vulnerabilities detected by SBOM scanning, use the criteria:
  - Status: Confirmed
  - Activity: Has a solution
- For vulnerabilities detected by SAST, use the criteria:
  - Status: Confirmed
  - Activity: Vulnerability Resolution available
