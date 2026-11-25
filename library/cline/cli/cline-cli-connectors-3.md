---
title: "Connectors: Managing Connectors"
category: cli
audience: agent
tags: ["cline"]
source_url: https://docs.cline.bot/cli/connectors.md
last_reviewed: 2026-11-25
verified_against: "docs.cline.bot snapshot 2026-11-25"
task: "Use Connectors: Managing Connectors."
relates_to:
  - by-subject/cline/cli/cline-cli-connectors.md
  - by-subject/cline/cli/cline-cli-connectors-2.md
---

# Connectors

> Source: https://docs.cline.bot/cli/connectors.md · Verified against: docs.cline.bot snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Connectors: Managing Connectors.

## Managing Connectors

```bash theme={"system"}
# Stop all connectors
cline connect --stop

# Stop a specific connector
cline connect --stop telegram

# Restart a connector, with the options you started it with
cline connect --restart telegram -k <BOT-TOKEN>
```

## Hook Command Protocol

The --hook-command pattern works across all connectors. The script receives a JSON payload via stdin:

```json theme={"system"}
{
  "payload": {
    "actor": {
      "participantKey": "telegram:id:12345",
      "displayName": "User Name"
    },
    "message": "The incoming message text"
  }
}
```

Return {"action": "allow"} or {"action": "deny", "message": "reason"}.

## Running Multiple Connectors

Multiple connectors can run simultaneously. They all share the same hub:

```bash theme={"system"}
# Terminal 1
cline connect telegram -k $TELEGRAM_TOKEN

# Terminal 2
cline connect slack --bot-token $SLACK_TOKEN --signing-secret $SECRET --base-url $URL
```

Connectors require the hub. Start it with cline hub start if it doesn't auto-start.
