---
title: "Telegram"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations/telegram
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Telegram."
relates_to: []
---

# Telegram

> Source: https://docs.gitlab.com/user/project/integrations/telegram · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Telegram.

{{< details >}}

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

{{< /details >}}

You can configure GitLab to send notifications to a Telegram chat or channel.
To set up the Telegram integration, you must:

1. [Create a Telegram bot](#create-a-telegram-bot).
1. [Configure the Telegram bot](#configure-the-telegram-bot).
1. [Set up the Telegram integration in GitLab](#set-up-the-telegram-integration-in-gitlab).

## Create a Telegram bot

To create a bot in Telegram:

1. Start a new chat with `@BotFather`.
1. [Create a new bot](https://core.telegram.org/bots/features#creating-a-new-bot) as described in the Telegram documentation.

When you create a bot, `BotFather` provides you with an API token. Keep this token secure as you need it to authenticate the bot in Telegram.

## Configure the Telegram bot

To configure the bot in Telegram:

1. Add the bot as an administrator to a new or existing channel.
1. Assign the bot `Post Messages` rights to receive events.
1. Create an identifier for the channel.
   - For public channels, enter a public link and copy the channel identifier (for example, `https://t.me/MY_IDENTIFIER`).
   - For private channels, use the [`getUpdates`](https://telegram-bot-sdk.readme.io/reference/getupdates) method with your API token and copy the channel identifier (for example, `-2241293890657`).

## Set up the Telegram integration in GitLab

{{< history >}}

- **Hostname** [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/461313) in GitLab 17.1.

{{< /history >}}

Prerequisites:

- Administrator access to turn on the integration for an instance.
- The Owner role to turn on the integration for a group.
- The Maintainer or Owner role to turn on the integration for a project.

After you invite the bot to a Telegram channel, you can configure GitLab to send notifications:

1. To turn on the integration:
   - For your group or project:
     1. In the top bar, select **Search or go to** and find your project or group.
     1. Select **Settings** > **Integrations**.
   - For your instance:
     1. In the upper-right corner, select **Admin**.
     1. Select **Settings** > **Integrations**.
1. Select **Telegram**.
1. Under **Enable integration**, select the **Active** checkbox.
1. Optional. In **Hostname**, enter the hostname of your [local bot API server](https://core.telegram.org/bots/api#using-a-local-bot-api-server).
1. In **Token**, [paste the token value from the Telegram bot](#create-a-telegram-bot).
1. In the **Trigger** section, select the checkboxes for the GitLab events you want to receive in Telegram.
1. In the **Notification settings** section:
   - In **Channel identifier**, [paste the Telegram channel identifier](#configure-the-telegram-bot).
   - Optional. In **Message thread ID**, paste the unique identifier for the target message thread (topic in a forum supergroup).
   - Optional. Select the **Notify only broken pipelines** checkbox
     to receive notifications for failed pipelines only.
   - Optional. Select the **Notify only when status changes** checkbox
     to receive notifications only when the pipeline status for the ref changes.
   - Optional. From the **Branches for which notifications are to be sent** dropdown list,
     select the branches you want to receive notifications for.
1. Optional. Select **Test settings**.
1. Select **Save changes**.

## Set up the Telegram integration in GitLab (cont. 1)

The Telegram channel can now receive all selected GitLab events.
