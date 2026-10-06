---
title: "Claude Code: Configuring Claude Code to work with Bifrost"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/claude-code.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Claude Code: Configuring Claude Code to work with Bifrost."
relates_to: ["bifrost-cli-agents-claude-code", "bifrost-cli-agents-claude-code-3"]
---

# Claude Code

> Source: https://docs.getbifrost.ai/cli-agents/claude-code.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Claude Code: Configuring Claude Code to work with Bifrost.

## Configuring Claude Code to work with Bifrost

<Tip>
  Claude Code sends `x-claude-code-session-id` on every request, so a session sticks to the provider and key that served it and keeps hitting the same prompt cache, with nothing to configure. See [Session Affinity](/providers/session-affinity).
</Tip>

<Note>
  **To avoid caching issues in Claude Code**, follow these steps:

  * Open your `settings.json` and remove the `model` field if it is present. This field overwrites the `env`-based model selection and can cause unexpected behavior.
  * Save the file.
  * Start Claude Code, run the `/logout` command, then restart Claude Code.
  * When prompted to choose an authentication method:
    * If you are using `ANTHROPIC_AUTH_TOKEN` (recommended), no Anthropic account login is required, so you can skip this step.
    * If you are using `ANTHROPIC_CUSTOM_HEADERS`, select **"Anthropic Console account · API usage billing"** when prompted.
      <Frame>
        <img src="https://mintcdn.com/bifrost/LUwbqo235gExQvy8/media/cli/select-api-claude-code.png?fit=max&auto=format&n=LUwbqo235gExQvy8&q=85&s=55b72fcaa34b10678e6ddd3aa55ab025" alt="Claude cli API selection" width="3498" height="2234" data-path="media/cli/select-api-claude-code.png" />
      </Frame>
</Note>

Claude Code supports multiple authentication methods. Choose the one that matches your account type.

1. **Update settings.json**

Global `settings.json` is placed in your home folder.

* macOS / Linux / WSL (User Global): `~/.claude/settings.json`
* Windows (User Global): `%USERPROFILE%\.claude\settings.json`
* Project-Specific: `.claude/settings.json` (located within your individual project's root directory)
* Local Overrides: `.claude/settings.local.json` (also in the project root, used for personal preferences that aren't shared via Git)

You will need to update the most granular `settings.json`.

## 1. Using alias

This approach uses Bifrost's [dynamic aliasing via routing rules](/providers/aliasing-models#dynamic-aliasing) — the names `sonnet-model` and `haiku-model` are arbitrary labels that Claude Code sends, and a routing rule rewrites them to whatever provider/model you want at request time. Because the rewrite is rule-based, you can route the same alias to different targets per scope, per header, or per other request attributes.

1. Add following routing rules in Bifrost

**`sonnet-model` route**

* Keep it a global level and assign priority you want to assign
* Add model condition as `model` `=` `sonnet-model`. This option is not available out of the box - so type this string and select `Create sonnet-model`
* And add second header condition; to check if the `user-agent` starts with `claude-cli`.
* And then you can map this model to any model you want — Anthropic, OpenAI, Gemini, or any other provider configured in Bifrost. In the configuration given, we are using `vertex/claude-sonnet-4-6`.

<Frame>
  <img src="https://mintcdn.com/bifrost/LUwbqo235gExQvy8/media/cli/sonnet-model-mapping.png?fit=max&auto=format&n=LUwbqo235gExQvy8&q=85&s=53bc451cf99576178169cbef58070803" alt="sonnet-model routing example" width="2852" height="3219" data-path="media/cli/sonnet-model-mapping.png" />
</Frame>

**`haiku-model` route**

* Repeat the above steps by replacing `sonnet-model` with `haiku-model`.

2. Update `settings.json`

<Note>
  The JSON snippets below show only the `env` key. Merge them into your existing `settings.json` top-level object - do not paste them as a
  standalone file, or you will overwrite other settings like `permissions`, `model`, and `apiKeyHelper`.
</Note>

```json theme={null}
"env": {
  "ANTHROPIC_BASE_URL": "http://localhost:8080/anthropic",
  "ANTHROPIC_AUTH_TOKEN": "your-virtual-key",
  "ANTHROPIC_DEFAULT_HAIKU_MODEL": "haiku-model",
  "ANTHROPIC_DEFAULT_SONNET_MODEL": "sonnet-model"
}
```
