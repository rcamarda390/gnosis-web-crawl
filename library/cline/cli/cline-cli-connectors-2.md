---
title: "Connectors: Discord"
category: cli
audience: agent
tags: ["cline"]
source_url: https://docs.cline.bot/cli/connectors.md
last_reviewed: 2026-11-25
verified_against: "docs.cline.bot snapshot 2026-11-25"
task: "Use Connectors: Discord."
relates_to:
  - by-subject/cline/cli/cline-cli-connectors.md
  - by-subject/cline/cli/cline-cli-connectors-3.md
---

# Connectors

> Source: https://docs.cline.bot/cli/connectors.md · Verified against: docs.cline.bot snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Connectors: Discord.

## Discord

Requires a Discord application ID, bot token, public key, and public base URL.
The connector listens for Discord interactions at /api/webhooks/discord and
also starts a Discord gateway listener for mentions, replies, reactions, and DMs.

1. Create a Discord application and bot

Open [Discord Developer Portal](https://discord.com/developers/applications)
and create an application.

1. In General Information, copy the Application ID and Public Key.
2. In Bot, create a bot if one does not exist, then reset and copy the bot token.
3. Enable Message Content Intent if you want normal messages, replies, and DMs to include text content.

2. Expose a public base URL

For local development, use a tunnel such as ngrok:

```bash theme={"system"}
ngrok http 8788
```

Copy the HTTPS forwarding URL. This is your connector base URL, for example
https://1234-5678.ngrok-free.app.

3. Start the connector

```bash theme={"system"}
cline connect discord \
  --application-id <ID> \
  --bot-token <TOKEN> \
  --public-key <KEY> \
  --base-url <URL> \
  --port 8788 \
  --cwd /path/to/repo
```

--app-id is an alias for --application-id, and --token is an alias for
--bot-token.

The agent can inspect files, run commands, edit code, and prepare PRs from
Discord. Add --no-tools if the bot should only chat.

4. Configure the Discord interactions endpoint

In the Discord Developer Portal, set Interactions Endpoint URL to:

```text theme={"system"}
<base-url>/api/webhooks/discord
```

For example:

```text theme={"system"}
https://1234-5678.ngrok-free.app/api/webhooks/discord
```

You can verify the connector is reachable with:

```bash theme={"system"}
curl <base-url>/health
```

5. Invite the bot to a test server

In OAuth2 > URL Generator, select the bot and
applications.commands scopes, then give the bot permission to send
messages and read message history. Open the generated URL and install the bot
into your test server.

6. Chat with the bot

## Discord (cont. 1)

Mention the bot in a server channel, reply in a bot-created thread, or DM the
bot. Each Discord conversation keeps its own agent session and context.

## Discord Command Reference

Send these commands in Discord:

| Command | Description |
| - | - |
| /help or /start | Show connector help |
| /new or /clear | Start a fresh session for this Discord conversation |
| /whereami | Show thread, channel, DM state, cwd, workspaceRoot, tools, and yolo state |
| /tools [on\|off\|toggle] | View or change whether repo/file/shell tools are allowed |
| /yolo [on\|off\|toggle] | View or change automatic tool approval |
| /cwd [path] | View or change the working directory for this conversation |
| /schedule create/list/trigger/delete | Manage scheduled workflows targeting this conversation |
| /abort | Stop the current task |
| /exit | Stop the connector |

Normal messages are treated as agent tasks. If a task is already running, normal
messages steer the active task.

## Discord Security

By default, anyone who can reach the bot can ask it to run tasks. Restrict access
with --hook-command. The hook receives the Discord user as a participant key
such as discord:user:123456789.

```bash theme={"system"}
cline connect discord \
  --application-id <ID> \
  --bot-token <TOKEN> \
  --public-key <KEY> \
  --base-url <URL> \
  --hook-command 'jq -r ".payload.actor.participantKey" | grep -q "discord:user:123456789" && echo "{\"action\":\"allow\"}" || echo "{\"action\":\"deny\",\"message\":\"unauthorized\"}"'
```

## Google Chat

Requires a service account credentials JSON file and public base URL.

```bash theme={"system"}
cline connect gchat --credentials-json <JSON> --base-url <URL>
```

## WhatsApp

Requires a phone number ID, access token, app secret, webhook verify token, and public base URL.

```bash theme={"system"}
cline connect whatsapp --phone-number-id <ID> --access-token <TOKEN> --app-secret <SECRET> --verify-token <VERIFY_TOKEN> --base-url <URL>
```

## Linear

Requires an API key, webhook signing secret, and public base URL.

```bash theme={"system"}
cline connect linear --api-key <KEY> --webhook-secret <SECRET> --base-url <URL>
```
