---
title: "Remediate: Dismiss a vulnerability"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/application_security/remediate
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Remediate: Dismiss a vulnerability."
relates_to: ["gitlab-user-application-security-remediate"]
---

# Remediate

> Source: https://docs.gitlab.com/user/application_security/remediate · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Remediate: Dismiss a vulnerability.

## Dismiss a vulnerability

Change the status of a vulnerability to **Dismissed** when you've decided that remediation is not
justified. This status change creates a record of when and how the vulnerability was addressed,
which is important for compliance and security reviews. A dismissed vulnerability is ignored if it's
detected in subsequent scans.

Prerequisites:

- The Security Manager, Maintainer, or Owner role for the project.

To dismiss a vulnerability:

1. In the top bar, select **Search or go to** and find your project.
1. In the left sidebar, select **Secure** > **Vulnerability report**.
1. Find the vulnerability in the vulnerability report.
1. Select the vulnerability's description.
1. In the right sidebar, in the **Status** section, select **Edit**.
1. From the **Status** dropdown list, select a dismissal reason.
1. In the **Comment** input box, explain why you've dismissed the vulnerability.
1. Select **Change status**.
1. If you created an issue for the vulnerability, document why you've dismissed it, then close the
   issue.
