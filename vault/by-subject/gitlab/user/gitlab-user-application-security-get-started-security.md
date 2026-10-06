---
title: "Get started securing your application"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/application_security/get-started-security
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Get started securing your application."
relates_to: ["gitlab-user-application-security-get-started-security-2"]
---

# Get started securing your application

> Source: https://docs.gitlab.com/user/application_security/get-started-security · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Get started securing your application.

Identify and remediate vulnerabilities in your application's source code.
Integrate security testing into the software development lifecycle
by automatically scanning your code for potential security issues.

You can scan various programming languages and frameworks,
and detect vulnerabilities like SQL injection, cross-site scripting (XSS),
and insecure dependencies. The results of the security scans are displayed in the GitLab UI,
where you can review and address them.

These features can also be integrated with other GitLab features like merge requests
and pipelines to ensure that security is a priority throughout the development process.

<i class="fa-youtube-play" aria-hidden="true"></i>
For an overview, see [Adopting GitLab application security](https://www.youtube.com/watch?v=5QlxkiKR04k)

<i class="fa-youtube-play" aria-hidden="true"></i>
[View an interactive reading and how-to demo playlist](https://www.youtube.com/playlist?list=PL05JrBw4t0KrUrjDoefSkgZLx5aJYFaF9)

Securing your app is part of the Secure stage in the GitLab DevOps lifecycle:

![GitLab DevOps lifecycle diagram, with Secure your app highlighted.](img/get_started_app_sec_v16_11.png)

## Step 1: Learn about scanning

Secret detection scans your repository to help prevent your secrets from being exposed.
It works with all programming languages.

Dependency scanning analyzes your application's dependencies for known vulnerabilities.
It works with certain languages and package managers.

For more information, see:

- [Secret detection](secret_detection/_index.md)
- [Dependency scanning](dependency_scanning/_index.md)

## Step 2: Choose a project to test

If it's your first time setting up GitLab security scanning, you should start with a single project.
The project should:

- Use your organization's typical programming languages and technologies,
  because some scanning features work differently for different languages.
- Allow you to try new settings, like required approvals, without interrupting your team's daily work.
  You can create a copy of a high-traffic project, or select a project that's not as busy.

## Step 3: Enable scanning

To identify leaked secrets and vulnerable packages in the project,
create a merge request that enables secret detection and dependency scanning.

This merge request updates your `.gitlab-ci.yml` file, so that the scans
run as part of your project's CI/CD pipeline.

As part of this MR, you can change settings to accommodate your project's layout or configuration.
For example, you might exclude a directory of third-party code.

After you merge this MR to your default branch, the system creates a baseline scan.
This scan identifies which vulnerabilities already exist on the default branch.
Then, merge requests will highlight any newly introduced problems.

Without a baseline scan, merge requests display every vulnerability in the branch,
even if the vulnerability already exists on the default branch.

For more information, see:

- [Enable secret detection](secret_detection/pipeline/_index.md#getting-started)
- [Secret detection settings](secret_detection/pipeline/configure.md)
- [Turn on dependency scanning](dependency_scanning/dependency_scanning_sbom/_index.md#turn-on-dependency-scanning)
- [Dependency scanning settings](dependency_scanning/dependency_scanning_sbom/_index.md#available-cicd-variables)
