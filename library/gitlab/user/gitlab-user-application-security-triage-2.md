---
title: "Triage: Dismiss vulnerabilities of low risk"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/application_security/triage
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Triage: Dismiss vulnerabilities of low risk."
relates_to:
  - by-subject/gitlab/user/gitlab-user-application-security-triage.md
---

# Triage

> Source: https://docs.gitlab.com/user/application_security/triage · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Triage: Dismiss vulnerabilities of low risk.

## Dismiss vulnerabilities of low risk

Bulk triage low-risk vulnerabilities to focus on the most important ones.

- Vulnerabilities are sometimes detected but no longer detected in subsequent CI/CD pipelines. In
  this instance the vulnerability's activity is labeled as No longer detected. You might choose
  to dismiss these vulnerabilities if their severity is Low or Info. Use the filter
  Activity: No longer detected in the vulnerability report to select them and change their
  status to Dismissed. You can also automate this by using a
  [vulnerability management policy](https://docs.gitlab.com/user/policies/vulnerability_management_policy.md).
- Dismiss vulnerabilities by identifier. If a vulnerability is mitigated by controls outside the
  application layer, you might choose to dismiss it. Use the Identifier filter in the
  vulnerability report to select them and change their status to Dismissed.
