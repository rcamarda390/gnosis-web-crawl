---
title: "OpenCode: Troubleshooting"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/opencode.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use OpenCode: Troubleshooting."
relates_to:
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-opencode.md
---

# OpenCode

> Source: https://docs.getbifrost.ai/cli-agents/opencode.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use OpenCode: Troubleshooting.

## Troubleshooting

### OpenCode reports a Google API key is missing

Check the model/provider shown in OpenCode's footer. A Bifrost-launched model
should use the generated bifrost/... provider. If OpenCode is using its native
Google provider instead, relaunch with:

```bash theme={null}
bifrost run opencode --model gemini/gemini-2.5-pro
```

This is separate from Gemini CLI's authentication behavior.

### OpenCode colors look different

Set an explicit theme in ~/.config/opencode/tui.json and restart Bifrost CLI.

### 401 Unauthorized during a long session

Exit and relaunch OpenCode through Bifrost. The preflight refreshes the SSO
session before starting the new child process.

## Observability

OpenCode traffic through Bifrost is logged and attributed to the selected
provider, model, user or virtual key, and application. Use the Bifrost logs view
or bifrost logs list to inspect it.

## Next steps

* [Bifrost CLI](by-subject/bifrost/quickstart/bifrost-quickstart-cli-getting-started.md)
* [Virtual keys](by-subject/bifrost/features/bifrost-features-governance-virtual-keys.md)
* [Built-in observability](by-subject/bifrost/features/bifrost-features-observability-default.md)
