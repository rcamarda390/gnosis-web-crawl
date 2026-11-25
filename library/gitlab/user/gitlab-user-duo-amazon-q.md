---
title: "GitLab Duo with Amazon Q"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/duo_amazon_q
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-12"
task: "Use GitLab Duo with Amazon Q."
relates_to:
  - by-subject/gitlab/user/gitlab-user-duo-amazon-q-2.md
---

# GitLab Duo with Amazon Q

> Source: https://docs.gitlab.com/user/duo_amazon_q · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use GitLab Duo with Amazon Q.

- Tier: Ultimate
- Add-on: GitLab Duo with Amazon Q
- Offering: GitLab Self-Managed

- Introduced as [beta](https://docs.gitlab.com/policy/development_stages_support.md#beta) in GitLab 17.7 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named amazon_q_integration. Disabled by default.
- Feature flag amazon_q_integration removed in GitLab 17.8.
- Generally available with additional GitLab Duo feature support in GitLab 17.11.

> [!note]
> GitLab Duo with Amazon Q cannot be combined with other GitLab Duo add-ons.

At re:Invent 2024, Amazon announced the GitLab Duo with Amazon Q integration.
With this integration, you can automate tasks and increase productivity.

GitLab Duo with Amazon Q:

- Can perform a variety of tasks in issues and merge requests.
- [Includes many other GitLab Duo features](by-subject/gitlab/user/gitlab-user-gitlab-duo-feature-summary.md).

For a click-through demo, see [the GitLab Duo with Amazon Q Product Tour](https://gitlab.navattic.com/duo-with-q).

To get a subscription for GitLab Duo with Amazon Q, contact your Account Executive.

Alternatively, to request a trial,
[fill out this form](https://about.gitlab.com/partners/technology-partners/aws/#form).

## Set up GitLab Duo with Amazon Q

When you have a GitLab Duo with Amazon Q subscription and GitLab 17.11 or later, you can
[set up GitLab Duo with Amazon Q on your instance](https://docs.gitlab.com/user/setup.md).

## Use GitLab Duo with Amazon Q in an issue

To invoke GitLab Duo with Amazon Q for an issue, you will use [quick actions](by-subject/gitlab/user/gitlab-user-project-quick-actions.md).

### Turn an idea into a merge request

Turn an idea in an issue into a merge request that contains the proposed implementation.

Amazon Q uses the issue title and description, along with project context, to create a merge request
with code to address the issue.

#### From the issue description

1. Create a new issue, or open an existing issue and in the upper-right corner, select Edit.
1. In the description box, type /q dev.
1. Select Save changes.

#### From a comment

1. In the issue, in a comment, type /q dev.
1. Select Comment.

### Upgrade Java

Amazon Q can analyze Java 8 or 11 code and determine the necessary Java changes to update the code to Java 17.

[View a walkthrough](https://gitlab.navattic.com/duo-q-transform).

Prerequisites:

- You must [have a runner and a CI/CD pipeline configured for your project](by-subject/gitlab/general/gitlab-ci.md).
- Your pom.xml file must have a [source and target](https://maven.apache.org/plugins/maven-compiler-plugin/examples/set-compiler-source-and-target.html).

To upgrade Java:

1. Create an issue.
1. In the issue title and description, explain that you want to upgrade Java.
   You do not need to enter version details. Amazon Q can determine the version.
1. Save the issue. Then, in a comment, type /q transform.
1. Select Comment.

A CI/CD job starts. A comment is displayed with the details and a link to the job.

- If the job is successful, a merge request with the code changes needed for the upgrade is created.
- If the job fails, a comment provides details about potential fixes.
