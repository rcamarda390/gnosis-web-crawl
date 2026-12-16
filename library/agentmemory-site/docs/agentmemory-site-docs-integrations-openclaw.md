---
title: "OpenClaw"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/integrations/openclaw.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use OpenClaw."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-openclaw-2.md
---

# OpenClaw

> Source: https://www.agent-memory.dev/docs/integrations/openclaw.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OpenClaw.

> Native project recall, conversation capture, skills, and optional full MCP tools

## Install from ClawHub

agentmemory is listed on [ClawHub](https://clawhub.ai/plugins/agentmemory). Start AgentMemory in a separate terminal, then install it:

```bash theme={"dark"}
openclaw plugins install clawhub:agentmemory
```

Then set plugins.slots.memory to "agentmemory" and plugins.entries.agentmemory.hooks.allowConversationAccess to true in ~/.openclaw/openclaw.json. Without conversation access, capture is blocked. Restart OpenClaw and run openclaw config validate.

## Setup with the connector

The connector installs the same plugin from your installed AgentMemory package and applies both settings. Start AgentMemory in a separate terminal, then run:

```bash theme={"dark"}
agentmemory connect openclaw --dry-run
agentmemory connect openclaw
```

The connector installs the native plugin and shared skills in ~/.openclaw/extensions/agentmemory, selects plugins.slots.memory: "agentmemory", and grants hooks.allowConversationAccess for capture. Restart OpenClaw and run openclaw config validate, then confirm a new conversation appears in the viewer and is recalled in a fresh session.

Use the same OPENCLAW_STATE_DIR, OPENCLAW_HOME, and OPENCLAW_CONFIG_PATH as the intended profile. The default configuration is ~/.openclaw/openclaw.json; named profiles should set their state directory before connecting. Setup preserves unrelated settings, supports JSON5, and backs up changes. Another memory provider, disabled conversation access, or customized managed files requires --force. Reconnect after upgrading AgentMemory.

## Credentials

plugins.entries.agentmemory.config.base_url overrides AGENTMEMORY_URL; the default is http://localhost:3111. Use HTTPS for a remote backend. For a profile-specific credential, set secret_env to the name of an environment variable supplied to that profile:

```json theme={"dark"}
{
  "plugins": {
    "entries": {
      "agentmemory": {
        "config": {
          "base_url": "https://memory.example.com",
          "secret_env": "WORK_MEMORY_SECRET"
        }
      }
    }
  }
}
```

Keep the secret value in the host's environment or secret manager. A missing named variable never falls back to another credential. Without secret_env, the plugin uses AGENTMEMORY_SECRET, then local .env or generated-secret discovery for loopback endpoints only.

Same-endpoint credential rotations apply on the next request. Endpoint or credential-variable changes require a reload. Redirects are refused. AGENTMEMORY_REQUIRE_HTTPS=1 rejects remote plaintext bearer authentication; otherwise it warns once.

## Profiles and lifecycle

Recall and capture use the active project and an identity derived from the OpenClaw state directory and native agent ID. Sessions are namespaced too. Restarting within the same profile preserves scope; moving a profile directory changes its identity. Legacy unscoped records and other clients' agent scopes are not included automatically. This is retrieval partitioning, not backend authorization or per-sender isolation within a shared gateway profile.

before_prompt_build recalls memory and agent_end captures the latest completed user/assistant turn, bounded to 1,000 and 4,000 characters. Individual tool executions are not captured. Stable event IDs allow duplicate callbacks to retry safely. session_end drains pending captures before finalization. Missing workspace or session metadata skips capture and recall with a warning.

Configuration supports token_budget, min_confidence, timeout_ms, and fallback_on_error. A zero token budget disables recall; hooks.allowPromptInjection: false also disables recalled context. Fallback lets the conversation continue but does not durably queue failed captures. The memory slot uses a prompt builder backed by AgentMemory's REST API.
