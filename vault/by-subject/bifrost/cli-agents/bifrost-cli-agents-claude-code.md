---
title: "Claude Code"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/claude-code.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Claude Code."
relates_to: ["bifrost-cli-agents-claude-code-2"]
---

# Claude Code

> Source: https://docs.getbifrost.ai/cli-agents/claude-code.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Claude Code.

> Use Claude Code with Bifrost to route through any provider and unlock advanced features like MCP tools and observability.

[Claude Code](https://www.claude.com/product/claude-code) brings AI-powered coding capabilities directly to your terminal.

**Tested on Claude Code versions:**

| Version | Released |
| - | - |
| 2.1.212 | 2026-07-17 |
| 2.1.143 | 2026-05-15 |
| 2.1.132 | 2026-05-06 |
| 2.1.131 | 2026-05-06 |
| 2.1.129 | 2026-05-05 |
| 2.1.128 | 2026-05-04 |

<Warning>
  Since version 2.1.212, Anthropic has enforced the anthropic-version header along with some others.

  Go to **Settings > Client Settings** and add them as a comma-separated list:

  ```
  anthropic-dangerous-direct-browser-access, anthropic-version, content-type, user-agent, x-api-key, x-stainless-arch, x-stainless-helper-method, x-stainless-lang, x-stainless-os, x-stainless-package-version, x-stainless-retry-count, x-stainless-runtime, x-stainless-runtime-version, x-stainless-timeout
  ```
</Warning>

<Note>
  If your Allowed Headers are already set to `*`, you can skip this note. If not and you face issues integrating Bifrost with Claude Code,
  try switching to `*` or adding the specific headers required by your client. By default, Bifrost whitelists: `Content-Type`,
  `Authorization`, `X-Requested-With`, `X-Stainless-Timeout`, and `X-Api-Key`.
</Note>

## Installing Claude Code

```bash theme={null}
curl -fsSL https://claude.ai/install.sh | bash
```

For platform-specific instructions, visit [https://code.claude.com/docs/en/overview](https://code.claude.com/docs/en/overview).

## Authentication Methods

There are two ways to authenticate Claude Code with Bifrost:

### `ANTHROPIC_AUTH_TOKEN` (Recommended)

Set `ANTHROPIC_AUTH_TOKEN` to your Bifrost virtual key. Claude Code sends this token in the `Authorization: Bearer` header automatically. Bifrost recognizes this header and uses the virtual key for routing and authentication.

**Why this is recommended:** You do not need to log in to an Anthropic account. No Anthropic credentials are required, as Bifrost handles everything through the virtual key.

All code snippets below use this method.

### `ANTHROPIC_CUSTOM_HEADERS` (Alternative)

Set `ANTHROPIC_CUSTOM_HEADERS` to `x-bf-vk: your-virtual-key`. This passes the virtual key as a custom header instead of the `Authorization` header.

**Caveat:** Because the virtual key is sent as a custom header rather than as the bearer token, Claude Code falls back to standard Anthropic account authentication for the `Authorization` header. This means you still need to log in with an Anthropic account. No credits are needed on the Anthropic account since billing goes through your Bifrost virtual key, but the account login is still required.
