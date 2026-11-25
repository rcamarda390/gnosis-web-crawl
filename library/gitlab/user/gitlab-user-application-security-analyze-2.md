---
title: "Analyze: Vulnerability details and action"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/application_security/analyze
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Analyze: Vulnerability details and action."
relates_to:
  - by-subject/gitlab/user/gitlab-user-application-security-analyze.md
---

# Analyze

> Source: https://docs.gitlab.com/user/application_security/analyze · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Analyze: Vulnerability details and action.

## Vulnerability details and action

Every vulnerability has a [vulnerability page](https://docs.gitlab.com/user/vulnerabilities/_index.md) which contains details
including when it was detected, how it was detected, its severity rating, and a complete log. Use
this information to help analyze a vulnerability.

The following tips may also help you analyze a vulnerability:

- Use [GitLab Duo Vulnerability Explanation](https://docs.gitlab.com/user/application_security/duo.md)
  to help explain the vulnerability and suggest a remediation. Available only for vulnerabilities
  detected by SAST.
- Use [security training](https://docs.gitlab.com/user/vulnerabilities/_index.md#view-security-training-for-a-vulnerability)
  provided by third-party training vendors to help understand the nature of a specific
  vulnerability.

After analyzing each confirmed vulnerability, you should either:

- Leave its status as Confirmed if you decide it should be remediated.
- Change its status to Dismissed if you decide it should not be remediated.

If you confirm a vulnerability:

1. [Create an issue](https://docs.gitlab.com/user/vulnerabilities/_index.md#create-a-gitlab-issue-for-a-vulnerability) to
   track, document, and manage the remediation work.
1. Continue to the remediation phase of the vulnerability management lifecycle.

If you dismiss a vulnerability, you must provide a brief comment that states why you've dismissed it.
Dismissed vulnerabilities are ignored if detected again. Vulnerability records are retained for
audit purposes (until they are archived). You can manage their lifecycle by updating their status as
needed.
