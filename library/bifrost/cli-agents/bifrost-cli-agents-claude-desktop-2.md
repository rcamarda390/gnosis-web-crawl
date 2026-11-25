---
title: "Claude Desktop: Use the CLI as Desktop's credential helper"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/claude-desktop.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Claude Desktop: Use the CLI as Desktop's credential helper."
relates_to:
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-desktop.md
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-desktop-3.md
---

# Claude Desktop

> Source: https://docs.getbifrost.ai/cli-agents/claude-desktop.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Claude Desktop: Use the CLI as Desktop's credential helper.

## Use the CLI as Desktop's credential helper

After creating a Bifrost CLI context and signing in with bifrost auth login, Desktop can obtain the user token and project header together:

```json theme={null}
{
  "inferenceProvider": "gateway",
  "inferenceGatewayBaseUrl": "https://bifrost.example.com/anthropic",
  "inferenceCredentialHelper": "/absolute/path/to/bifrost",
  "inferenceCredentialHelperArgs": [
    "--context", "production",
    "auth", "print-token",
    "--format", "claude-desktop",
    "--project-id", "PROJECT_ID"
  ]
}
```

Select the helper-script credential option in Desktop and supply your actual executable path. Helper arguments require Desktop 2.110.0 or later. This emits the documented {"token":"...","headers":{"x-bf-project-id":"..."}} shape; ordinary Claude Code apiKeyHelper must continue to use the default token-only format. Existing assigned virtual-key selection is included as a separate header when configured.

Keep project selection in one place. Remove project selectors from inferenceCustomHeaders when the helper supplies them: a helper name header cannot cancel a different static ID header, and Bifrost gives the ID precedence.

Desktop caches helper results (default 3600 seconds). This is credential refresh, not a per-request project picker. A helper reading a mutable “current project” could change attribution when an existing session refreshes. Use fixed helper arguments for a configured project and restart/verify after configuration changes; do not use a global mutable project file for concurrent sessions. The CLI does not edit Desktop configuration or install an inference-interception plugin.

Explicit project membership requires a resolved Bifrost user; the SSO helper retains that identity. Select project_only accounting if spend should not consume the caller's own budget. Verify both identity and project on a real inference log before rollout; model-discovery preflight alone is not proof of billed inference attribution.

## Use the CLI as Desktop's credential helper (cont. 1)

Sources: [Desktop configuration reference](https://claude.com/docs/third-party/claude-desktop/configuration#inferencecustomheaders), [credential-helper contract and caching](https://claude.com/docs/third-party/claude-desktop/credential-helper), and [Bifrost Projects](by-subject/bifrost/enterprise/bifrost-enterprise-projects.md).

## Setup

### 1. Configure settings.json

Open ~/.claude/settings.json and add the Bifrost endpoint and API key under the env key:

```json theme={null}
{
  "env": {
    "ANTHROPIC_API_KEY": "your-bifrost-virtual-key",
    "ANTHROPIC_BASE_URL": "http://localhost:8080/anthropic"
  }
}
```

For production deployments:

```json theme={null}
{
  "env": {
    "ANTHROPIC_API_KEY": "your-bifrost-virtual-key",
    "ANTHROPIC_BASE_URL": "https://bifrost.example.com/anthropic"
  }
}
```

> [!TIP]
>
> You can open this file by running /config inside Claude Code, or by editing ~/.claude/settings.json directly. These settings are shared between the Desktop app and the CLI.

### 2. Start a New Session

Close any active session in the Code tab and start a new one for the settings to take effect.

## Native App Routing via the Gateway Provider (Developer Mode)

The steps above route the Code tab through Bifrost. The Claude Desktop app can also route its native inference through a custom gateway directly, without touching ~/.claude/settings.json. This is configured in the app's Developer settings by setting the inference provider to Gateway.

> [!NOTE]
>
> The Developer settings and the Gateway inference provider are surfaced by Claude Desktop and may require Developer mode (or managed/enterprise enablement) to appear. If you don't see them, this flow isn't available in your build.

## 1. Enable Developer Mode and Select Gateway

1. Open Settings and enable Developer mode.
2. Go to the Developer tab and find the Inference provider setting.
3. Set the inference provider to Gateway.

Selecting Gateway as the inference provider in Claude Desktop Developer settings
