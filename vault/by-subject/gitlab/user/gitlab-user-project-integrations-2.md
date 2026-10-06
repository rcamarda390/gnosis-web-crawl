---
title: "Project integrations: Use custom settings for a project or group integration"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Project integrations: Use custom settings for a project or group integration."
relates_to: ["gitlab-user-project-integrations", "gitlab-user-project-integrations-3"]
---

# Project integrations

> Source: https://docs.gitlab.com/user/project/integrations · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Project integrations: Use custom settings for a project or group integration.

## Use custom settings for a project or group integration

Prerequisites:

- You must have the Maintainer or Owner role for the project integration.
- You must have the Owner role for the group integration.

To use custom settings for a project or group integration:

1. In the top bar, select **Search or go to** and find your project or group.
1. In the left sidebar, select **Settings** > **Integrations**.
1. Select an integration.
1. On the right, from the dropdown list, select **Use custom settings**.
1. Under **Enable integration**, ensure the **Active** checkbox is selected.
1. Complete the fields.
1. Select **Save changes**.

## Available integrations

The following integrations can be available on a GitLab instance.
If an instance administrator has configured an [integration allowlist](../../../administration/settings/project_integration_management.md#integration-allowlist),
only those integrations are available.

## CI/CD

| Integration                                | Description                                | Integration hooks |
|--------------------------------------------|--------------------------------------------|-------------------|
| [Atlassian Bamboo](bamboo.md)              | Run CI/CD pipelines with Atlassian Bamboo. | {{< yes >}}       |
| Buildkite                                  | Run CI/CD pipelines with Buildkite.        | {{< yes >}}       |
| Drone                                      | Run CI/CD pipelines with Drone.            | {{< yes >}}       |
| [Jenkins](../../../integration/jenkins.md) | Run CI/CD pipelines with Jenkins.          | {{< yes >}}       |
| JetBrains TeamCity                         | Run CI/CD pipelines with TeamCity.         | {{< yes >}}       |

## Event notifications

None of these integrations have integration hooks.

| Integration                                         | Description                                                            |
|-----------------------------------------------------|------------------------------------------------------------------------|
| Campfire                                            | Connect Campfire to chat.                                              |
| [Discord Notifications](discord_notifications.md)   | Send notifications about project events to a Discord channel.          |
| [Google Chat](hangouts_chat.md)                     | Send notifications from your GitLab project to a space in Google Chat. |
| [irker (IRC gateway)](irker.md)                     | Send event notifications to IRC channels.                              |
| [Matrix notifications](matrix.md)                   | Send notifications about project events to Matrix.                     |
| [Mattermost notifications](mattermost.md)           | Send notifications about project events to Mattermost channels.        |
| [Microsoft Teams notifications](microsoft_teams.md) | Send event notifications to Microsoft Teams.                           |
| [Pumble](pumble.md)                                 | Send event notifications to a Pumble channel.                          |
| Pushover                                            | Send event notifications to your device.                               |
| [Telegram](telegram.md)                             | Send notifications about project events to Telegram.                   |
| [Unify Circuit](unify_circuit.md)                   | Send notifications about project events to Unify Circuit.              |
| [Webex Teams](webex_teams.md)                       | Send event notifications to Webex Teams.                               |
