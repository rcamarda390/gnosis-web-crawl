---
title: "Microsoft Teams notifications: Configure your GitLab project"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations/microsoft_teams
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Microsoft Teams notifications: Configure your GitLab project."
relates_to: ["gitlab-user-project-integrations-microsoft-teams"]
---

# Microsoft Teams notifications

> Source: https://docs.gitlab.com/user/project/integrations/microsoft_teams · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Microsoft Teams notifications: Configure your GitLab project.

## Configure your GitLab project

After you configure Microsoft Teams to receive notifications, you must configure
GitLab to send the notifications:

1. Sign in to GitLab as an administrator.
1. In the top bar, select **Search or go to** and find your project.
1. In the left sidebar, select **Settings** > **Integrations**.
1. Select **Microsoft Teams notifications**.
1. To turn on the integration, select **Active**.
1. In the **Trigger** section, select the checkbox next to each event you want:
   - Push
   - Issue
   - Confidential issue
   - Merge request
   - Note
   - Confidential note
   - Tag push
   - Pipeline
   - Wiki page
1. In **Webhook**, paste the URL you copied when you created a Power Automate or
   custom workflow.
1. Optional. If you select the pipeline trigger, select the
   **Notify only broken pipelines** checkbox to push notifications only when pipelines break.
1. Optional. If you select the pipeline trigger, select the
   **Notify only when status changes** checkbox to send notifications only when the pipeline status for the ref changes.
1. Select the branches you want to send notifications for.
1. Select **Save changes**.

## Related topics

- [Microsoft Power Automate documentation](https://learn.microsoft.com/en-us/power-automate/)
- [Microsoft Teams create incoming webhooks documentation](https://learn.microsoft.com/en-us/microsoftteams/platform/webhooks-and-connectors/how-to/add-incoming-webhook)
