---
title: "Security Analyst Agent: Example prompts"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/application_security/security_analyst_agent
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Security Analyst Agent: Example prompts."
relates_to:
  - by-subject/gitlab/user/gitlab-user-application-security-security-analyst-agent.md
  - by-subject/gitlab/user/gitlab-user-application-security-security-analyst-agent-2.md
---

# Security Analyst Agent

> Source: https://docs.gitlab.com/user/application_security/security_analyst_agent · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Security Analyst Agent: Example prompts.

## Example prompts

- Vulnerability analysis:
  - "Show me all critical vulnerabilities in my project."
  - "List vulnerabilities with EPSS scores above 0.7 that are reachable."
  - "Which SAST findings should I prioritize based on exploitability?"
  - "Analyze the security impact of vulnerabilities in (component name)."
  - "Compare vulnerability trends between this release and the previous one."
- Risk assessment:
  - "What's the business risk of these container scanning findings?"
  - "Help me assess if this dependency vulnerability affects our use case."
  - "Evaluate the severity of vulnerabilities that cross trust boundaries."
  - "Which vulnerabilities pose the highest risk to production?"
- Triage and management:
  - "Dismiss all dependency scanning vulnerabilities marked as false positives with unreachable code."
  - "Confirm all container scanning vulnerabilities with known exploits."
  - "Update severity to HIGH for all vulnerabilities that cross trust boundaries."
  - "Show me vulnerabilities dismissed in the past week, with their reasoning."
  - "Revert vulnerability status back to detected for re-assessment."
- Issue management:
  - "Create issues for all confirmed high-severity SAST vulnerabilities and assign them to recent committers."
  - "Link vulnerability (vulnerability ID) to issue (issue ID) for tracking remediation."
  - "Generate remediation tasks for critical infrastructure vulnerabilities."
  - "Create a security epic to track all authentication-related vulnerabilities."
- Reporting and compliance:
  - "Generate an executive summary of our current security posture."
  - "Draft a compliance report showing remediation progress."
  - "Summarize security findings for the security review board."
  - "Create a timeline for addressing all high-severity findings."
- Remediation guidance:
  - "Suggest remediation approaches for these SQL injection vulnerabilities."
  - "What's the recommended fix for this container base image vulnerability?"

## Example prompts (cont. 1)

  - "Help me prioritize security patches for the next sprint."
  - "Provide guidance on secure coding practices to prevent these issues."
