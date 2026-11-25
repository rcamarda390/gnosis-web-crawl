---
title: "Environment Variables: Integrations"
category: general
audience: agent
tags: ["codeburn"]
source_url: https://codeburn.app/docs/environment
last_reviewed: 2026-11-25
verified_against: "codeburn.app/docs snapshot 2026-10-12"
task: "Use Environment Variables: Integrations."
relates_to:
  - by-subject/codeburn/general/codeburn-environment.md
---

# Environment Variables

> Source: https://codeburn.app/docs/environment · Verified against: codeburn.app/docs snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Environment Variables: Integrations.

## Integrations

GitHub Copilot data sources, for overriding auto-detected VS Code / JetBrains locations.

| Variable | Default | Description |
| --- | --- | --- |
| CODEBURN_COPILOT_SESSION_STATE_DIR | ~/.copilot/session-state | Override the Copilot CLI session-state directory |
| CODEBURN_COPILOT_OTEL_DB | platform default VS Code global storage path | Override the agent-traces.db path |
| CODEBURN_COPILOT_DISABLE_OTEL | unset (OTel enabled) | Set to 1 to skip OTel entirely and use only JSONL session data |
| CODEBURN_COPILOT_WS_STORAGE_DIR | platform default VS Code workspaceStorage dir | Override the VS Code workspaceStorage directory |
| CODEBURN_COPILOT_GLOBAL_STORAGE_DIR | platform default VS Code globalStorage dir | Override the VS Code globalStorage directory |
| CODEBURN_COPILOT_JETBRAINS_DIR | $XDG_CONFIG_HOME/github-copilot (platform default elsewhere) | Override the JetBrains github-copilot config root |
