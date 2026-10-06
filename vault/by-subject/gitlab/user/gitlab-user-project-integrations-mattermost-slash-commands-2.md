---
title: "Mattermost slash commands: Troubleshooting"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations/mattermost_slash_commands
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Mattermost slash commands: Troubleshooting."
relates_to: ["gitlab-user-project-integrations-mattermost-slash-commands"]
---

# Mattermost slash commands

> Source: https://docs.gitlab.com/user/project/integrations/mattermost_slash_commands · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Mattermost slash commands: Troubleshooting.

## Troubleshooting

When a Mattermost slash command does not trigger an event in GitLab:

- Ensure you're using a public channel.
  Mattermost webhooks do not have access to private channels.
- If you require a private channel, edit the webhook channel,
  and select a private one. All events are sent to the specified channel.
