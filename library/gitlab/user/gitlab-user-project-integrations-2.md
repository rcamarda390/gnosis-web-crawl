---
title: "Project integrations: Choose default or custom settings for an integration"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Project integrations: Choose default or custom settings for an integration."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-integrations.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-3.md
---

# Project integrations

> Source: https://docs.gitlab.com/user/project/integrations · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Project integrations: Choose default or custom settings for an integration.

## Choose default or custom settings for an integration

When you open an integration in a project or group, a dropdown list shows whether the integration uses default settings or custom settings, and which level the defaults are inherited from.
On an instance with a single organization, defaults set in the Admin area show as inherited from the instance level.

### Use default settings

Prerequisites:

- You must have the Maintainer or Owner role for the project.

To use the inherited default settings for a project integration:

1. In the top bar, select Search or go to and find your project.
1. In the left sidebar, select Settings > Integrations.
1. Select an integration.
1. On the right, from the dropdown list, select Use default settings.
1. Under Enable integration, ensure the Active checkbox is selected.
1. Complete the fields.
1. Select Save changes.

### Use custom settings for a project or group integration

Prerequisites:

- You must have the Maintainer or Owner role for the project integration.
- You must have the Owner role for the group integration.

To use custom settings for a project or group integration:

1. In the top bar, select Search or go to and find your project or group.
1. In the left sidebar, select Settings > Integrations.
1. Select an integration.
1. On the right, from the dropdown list, select Use custom settings.
1. Under Enable integration, ensure the Active checkbox is selected.
1. Complete the fields.
1. Select Save changes.

## Available integrations

The following integrations can be available on a GitLab instance.
If an instance administrator has configured an [integration allowlist](https://docs.gitlab.com/administration/settings/project_integration_management.md#integration-allowlist),
only those integrations are available.

## CI/CD

| Integration                                | Description                                | Integration hooks |
|--------------------------------------------|--------------------------------------------|-------------------|
| [Atlassian Bamboo](by-subject/gitlab/user/gitlab-user-project-integrations-bamboo.md) | Run CI/CD pipelines with Atlassian Bamboo. | Yes |
| Buildkite | Run CI/CD pipelines with Buildkite. | Yes |
| Drone | Run CI/CD pipelines with Drone. | Yes |
| [Jenkins](https://docs.gitlab.com/integration/jenkins.md) | Run CI/CD pipelines with Jenkins. | Yes |
| JetBrains TeamCity | Run CI/CD pipelines with TeamCity. | Yes |
