---
title: "Compliance features for users"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/compliance
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Compliance features for users."
relates_to:
  - by-subject/gitlab/user/gitlab-user-compliance-2.md
---

# Compliance features for users

> Source: https://docs.gitlab.com/user/compliance · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-11-25 · Task: Use Compliance features for users.

- Tier: Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

GitLab compliance features for users ensure your GitLab groups and projects meet common compliance standards.

## Compliant workflow automation

It is important for compliance teams to be confident that their controls and
requirements are set up correctly, but also that they stay set up correctly.
One way of doing this is manually checking settings periodically, but this is
error prone and time consuming. A better approach is to use single-source-of-truth
settings and automation to ensure that whatever a compliance team has configured,
stays configured and working correctly. These features can help you automate
compliance:

| Feature                                                                                                                                  | Instances                            | Groups                               | Projects                             | Description |
|:-----------------------------------------------------------------------------------------------------------------------------------------|:-------------------------------------|:-------------------------------------|:-------------------------------------|:------------|
| [Compliance frameworks](https://docs.gitlab.com/user/compliance_frameworks/_index.md) | No | Yes | No | Describe the type of compliance requirements projects must follow. |
| [Compliance pipelines](https://docs.gitlab.com/user/compliance_pipelines.md) | No | Yes | No | Define a pipeline configuration to run for any projects with a given compliance framework. |
| [Merge request approval policy approval settings](https://docs.gitlab.com/application_security/policies/merge_request_approval_policies.md#approval_settings) | Yes | Yes | Yes | Enforce a merge request approval policy enforcing multiple approvers and override various project settings in all enforced groups or projects across your GitLab instance or group. |

## Audit management

An important part of any compliance program is being able to go back and understand
what happened, when it happened, and who was responsible. You can use this in audit
situations as well as for understanding the root cause of issues when they occur.

It is helpful to have both low-level, raw lists of audit data as well as high-level,
summary lists of audit data. Between these two, compliance teams can quickly
identify if problems exist and then drill down into the specifics of those issues.
These features can help provide visibility into GitLab and audit what is happening:

| Feature                                           | Instances                            | Groups                               | Projects                             | Description |
|:--------------------------------------------------|:-------------------------------------|:-------------------------------------|:-------------------------------------|:------------|
| [Audit events](https://docs.gitlab.com/user/audit_events.md) | Yes | Yes | Yes | To maintain the integrity of your code, audit events give administrators the ability to view any modifications made in the GitLab server in an advanced audit events system, so you can control, analyze, and track every change. |
| [Audit reports](https://docs.gitlab.com/user/audit_events.md) | Yes | Yes | Yes | Create and access reports based on the audit events that have occurred. Use pre-built GitLab reports or the API to build your own. |
| [Audit event streaming](https://docs.gitlab.com/user/audit_event_streaming.md) | Yes | Yes | Yes | Stream GitLab audit events to an HTTP endpoint or third party service, such as AWS S3 or GCP Logging. |
| [Compliance center](https://docs.gitlab.com/user/compliance_center/_index.md) | No | Yes | Yes | Quickly get visibility into the compliance posture of your organization through compliance standards adherence reporting and violations reports. Manage your groups compliance frameworks centrally. |
