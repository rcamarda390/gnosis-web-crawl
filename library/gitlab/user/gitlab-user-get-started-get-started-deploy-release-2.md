---
title: "Get started deploying and releasing your application: Step 4: Ship release artifacts to the public or internal users"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/get_started/get_started_deploy_release
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Get started deploying and releasing your application: Step 4: Ship release artifacts to the public or internal users."
relates_to:
  - by-subject/gitlab/user/gitlab-user-get-started-get-started-deploy-release.md
---

# Get started deploying and releasing your application

> Source: https://docs.gitlab.com/user/get_started/get_started_deploy_release · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-11-25 · Task: Use Get started deploying and releasing your application: Step 4: Ship release artifacts to the public or internal users.

## Step 4: Ship release artifacts to the public or internal users

Use releases to package and distribute your application to end users,
including release notes, binary assets, and other relevant information.
You can create a release from any branch.

Integrate releases with environments to automatically
create a release whenever you deploy to a specific environment (for example, production).
You can get notified each time a release occurs, and specify
permissions if you want to control who is allowed to create, update, and delete releases.

For more information, see:

- [Releases](by-subject/gitlab/user/gitlab-user-project-releases.md)

## Step 5: Roll out changes safely

To gradually deploy your application to a subset of users or servers, use incremental rollouts.
You can monitor and assess the impact on a smaller scale before rolling out to the entire user base.

Feature flags in GitLab provide a way to enable or disable specific features in your application
without requiring a full deployment. You can use feature flags to safely test new features,
perform A/B testing, or gradually introduce changes to your users.

By using feature flags, you can decouple the deployment of code from the release of features,
giving you more control over the user experience and reducing the risk of introducing bugs
or unexpected behavior.

For more information, see:

- [Incremental rollouts](by-subject/gitlab/ci/gitlab-ci-environments-incremental-rollouts.md)
- [Feature flags](https://docs.gitlab.com/operations/feature_flags.md)

## Step 6: Deploy a static website

With GitLab Pages, you can showcase your project's documentation, demos, or marketing pages.
Create static websites directly from a repository in GitLab. GitLab Pages supports
static site generators like Jekyll, Hugo, and Middleman, as well as plain HTML,
CSS, and JavaScript. To get started, create a new project or use an existing one,
configure the GitLab Pages settings, and push your content to the repository.
GitLab automatically builds and deploys your website whenever you push changes to the designated branch.

For more information, see:

- [GitLab Pages](by-subject/gitlab/user/gitlab-user-project-pages.md)

## Step 7: Go opinionated with Auto Deploy

Auto Deploy is an opinionated CI template that, among other things, takes care of building
and deploying your application. You can fine-tune the Auto DevOps pipeline with environment variables.

For more information, see:

- [Auto Deploy](https://docs.gitlab.com/topics/autodevops/stages.md#auto-deploy)
