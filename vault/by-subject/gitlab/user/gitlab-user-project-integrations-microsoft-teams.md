---
title: "Microsoft Teams notifications"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations/microsoft_teams
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Microsoft Teams notifications."
relates_to: ["gitlab-user-project-integrations-microsoft-teams-2"]
---

# Microsoft Teams notifications

> Source: https://docs.gitlab.com/user/project/integrations/microsoft_teams · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Microsoft Teams notifications.

{{< details >}}

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

{{< /details >}}

You can integrate Microsoft Teams notifications with GitLab and display notifications about GitLab projects
in Microsoft Teams. To integrate the services, you must:

1. [Configure Microsoft Teams](#configure-microsoft-teams) to add a webhook
   that listens for changes.
1. [Configure your GitLab project](#configure-your-gitlab-project) to push notifications
   to the Microsoft Teams webhook.

## Configure Microsoft Teams

> [!warning]
> Microsoft [announced](https://devblogs.microsoft.com/microsoft365dev/retirement-of-office-365-connectors-within-microsoft-teams/) the retirement of Office 365 Connectors in Microsoft Teams.
> New integrations must use Power Automate workflows. Existing connector-based integrations must be transitioned by December 2025.

To configure Microsoft Teams to receive notifications from GitLab, you must have
a workflow that accepts the GitLab webhook payload and posts messages
to your channel. You can create a:

- Power Automate workflow using a template.
- Custom workflow.

## Create a Power Automate workflow

1. In Microsoft Teams, next to the chat you want to receive notifications in,
   select **More chat options** ({{< icon name="ellipsis_h" >}}).
1. Select **Workflows**.
1. Search for and select the **Send webhook alerts to a channel** workflow template.
1. Under **Parameters**, enter the team and channel, and select **Save**.
1. After the workflow is created, on the Workflows dialog, select
   **Copy webhook link**.
1. Copy the webhook URL provided. You use this webhook URL to configure GitLab.
1. Close the Workflows dialog.

#### Modify the workflow to accept GitLab payloads

The default workflow template expects the Adaptive Card format, but GitLab sends
the Office 365 Connector Card format. To modify the workflow:

1. Go to Power Automate and sign in with your Microsoft account.
1. Select **My flows** and find the workflow you created.
1. Select **Edit** to modify the workflow.
1. Select the existing **Post card in a chat or channel** action and delete it.
1. Select **Add an action** and search for **Post message in a chat or channel**.
1. Configure the action:
   - **Post as**: Flow bot
   - **Post in**: Channel
   - **Team**: Select your team
   - **Channel**: Select your channel
   - **Message**: On the right of the text box, select **Insert expression**
     and enter `triggerOutputs()?['body']?['attachments'][0]?['content']`.
     Select **Add**.
1. Select **Save**.

## Create a custom workflow

For more control over the message format, create a custom workflow:

1. Go to Power Automate, and select **Create** > **Instant cloud flow**.
1. Name your workflow and select **When an HTTP request is received** as the trigger,
   then select **Create**.
1. Select **Add an action** and search for **Post message in a chat or channel** (Microsoft Teams).
1. In the trigger configuration, leave the JSON schema empty to accept any payload.
1. Configure the action:
   - **Post as**: Flow bot
   - **Post in**: Channel
   - **Team**: Select your team
   - **Channel**: Select your channel
   - **Message**: On the right of the text box, select **Insert expression**
     and enter `triggerOutputs()?['body']?['attachments'][0]?['content']`.
     Select **Add**.
1. Select **Save**.
1. In the workflow, select the **manual** trigger. Copy the **HTTP URL** from the trigger.
   You use this URL to configure GitLab.
