---
title: "Connectors"
category: cli
audience: agent
tags: ["cline"]
source_url: https://docs.cline.bot/cli/connectors.md
last_reviewed: 2026-11-25
verified_against: "docs.cline.bot snapshot 2026-11-25"
task: "Use Connectors."
relates_to:
  - by-subject/cline/cli/cline-cli-connectors-2.md
---

# Connectors

> Source: https://docs.cline.bot/cli/connectors.md · Verified against: docs.cline.bot snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Connectors.

> Connect the CLI to Telegram, Slack, Discord, Google Chat, WhatsApp, etc.

> [!WARNING]
>
> This feature currently only applies to Cline CLI.

Connectors let you chat with your agent from messaging platforms. Each incoming message creates or continues an agent session, and the agent's response is sent back to the conversation.

## Setup Wizard

Run cline connect to open an interactive wizard that guides you through platform selection, credential entry, security configuration, and advanced options (provider, model, system prompt, agent mode).

```bash theme={"system"}
cline connect
```

## Supported Platforms

| Platform | Direct Command | Required Credentials |
| - | - | - |
| Telegram | cline connect telegram | Bot token |
| Slack | cline connect slack | Bot token plus webhook signing secret/base URL or socket app token |
| Discord | cline connect discord | Application ID, bot token, public key, base URL |
| Google Chat | cline connect gchat | Service account credentials JSON, base URL |
| WhatsApp | cline connect whatsapp | Phone number ID, access token, app secret, verify token, base URL |
| Linear | cline connect linear | API key, webhook signing secret, base URL |

## Telegram

1. Create a Telegram bot

Open Telegram and start a chat with [@BotFather](https://t.me/BotFather). Send /newbot and follow the prompts:

1. Enter a display name (e.g., "Cline")
2. Enter a username ending in bot (e.g., cline_myname_bot). Must be unique across Telegram.
3. BotFather responds with your bot token (looks like 7123456789:AAH...)

2. Start the connector

```bash theme={"system"}
cline connect telegram -k <BOT-TOKEN>
```

The connector discovers the bot username from the token. Use --bot-username only if you need to override it.

3. Chat with your bot

Open Telegram, search for your bot's username, and send a message. The agent processes it and replies in the chat.

### Security

By default, anyone who finds your bot can message it and it will execute tasks on your machine. The cline connect wizard asks whether to restrict Telegram access and can configure this for you.

1. Get your Telegram user ID

Message [@userinfobot](https://t.me/userinfobot) on Telegram. It replies with your numeric user ID immediately.

2. Use the wizard

```bash theme={"system"}
cline connect
```

Choose Telegram, enter the bot token, answer yes to access restriction, then enter your user ID.

3. Or pass the flag manually

Replace 12345 with your Telegram user ID:

```bash theme={"system"}
cline connect telegram -k <BOT-TOKEN> \
  --allowed-user-id 12345
```

Use --hook-command only when you need custom access logic. The hook receives each incoming message with sender info via stdin. Your script returns {"action": "allow"} or {"action": "deny", "message": "reason"}. Without --allowed-user-id or --hook-command, everything is auto-approved, so restrict Telegram bots that can reach a running Cline instance.

## Slack

Slack supports webhook mode and socket mode. Each Slack thread maps to an agent session, so the agent maintains conversation context within a thread.

Webhook mode requires a bot token, signing secret, and public base URL:

```bash theme={"system"}
cline connect slack \
  --bot-token <BOT-TOKEN> \
  --signing-secret <SECRET> \
  --base-url <URL>
```

Configure the Slack app's event subscription and interactivity request URLs to <URL>/api/webhooks/slack.

Socket mode requires a bot token and an app-level token with the connections:write scope:

```bash theme={"system"}
cline connect slack \
  --bot-token <BOT-TOKEN> \
  --app-token <APP-LEVEL-TOKEN>
```

Enable Socket Mode in the Slack app. Socket mode does not need a public request URL and is single-workspace only.
