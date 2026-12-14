---
title: "Coding agents: Attribute requests to a project"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/cli/coding-agents.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Coding agents: Attribute requests to a project."
relates_to:
  - by-subject/bifrost/quickstart/bifrost-quickstart-cli-coding-agents.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-cli-coding-agents-3.md
---

# Coding agents

> Source: https://docs.getbifrost.ai/quickstart/cli/coding-agents.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Coding agents: Attribute requests to a project.

## Attribute requests to a project

On [Bifrost Enterprise](by-subject/bifrost/enterprise/bifrost-enterprise-projects.md), select one project by ID or name without changing the caller's credential:

```bash theme={null}
bifrost claude --project-id PROJECT_ID --model anthropic/claude-sonnet-4-6
bifrost codex --project-name customer-alpha --model openai/gpt-5
bifrost run pi --project-name customer-beta --model openai/gpt-5
```

--project-id and --project-name are mutually exclusive. Put them before native harness arguments (and before --). Each launch gets its own selection; two sessions can use different projects in the same repository. Empty selectors and control characters are rejected. The interactive chooser does not select projects: use direct launch for project-scoped sessions.

| Harness | Project-scoped launch | Persistent project configuration |
| - | - | - |
| Claude Code | Temporary --settings file and ANTHROPIC_CUSTOM_HEADERS | env.ANTHROPIC_CUSTOM_HEADERS |
| Codex | Temporary Bifrost provider http_headers | Bifrost provider http_headers |
| OpenCode | Temporary Bifrost provider options.headers; requires a model | Bifrost provider options.headers |
| Pi | Temporary Bifrost provider headers; requires a model | Bifrost provider headers |
| Gemini | GEMINI_CLI_CUSTOM_HEADERS | Not supported by the project flags |
| Antigravity | Not supported by the project flags | Not supported by the project flags |

An unsupported combination returns an error; it does not launch an unscoped session. Gemini's header format cannot carry a comma in a project selector through this integration; use the project ID instead. Pi selectors must be literal values, not command or environment substitutions.

To make a project the default when running a supported harness directly:

```bash theme={null}
bifrost configure claude --project-name customer-alpha
bifrost configure codex --project-id PROJECT_ID
bifrost unconfigure claude
```

## Attribute requests to a project (cont. 1)

Persistent configuration still requires a virtual key. unconfigure restores the complete pre-Bifrost configuration, including its original headers. Reconfiguring with another selector replaces both old project selectors. Omitting the flags does not mean “clear my existing project”; restore or edit the native configuration to remove a saved selection.

For Claude launches, the CLI preserves custom headers from the shell and the user/repository settings it reads, then replaces the project selector in session settings. Do not combine the project flags with a native --settings override; use repository settings for the other headers. Managed Claude settings retain their higher precedence. For OpenCode, remove OPENCODE_CONFIG_CONTENT before using the project flags so a later inline override cannot replace the generated project configuration.

A launcher preflight carries the same project header. Verify actual inference in Bifrost Logs: the resolved project_id/project_name and caller identity should appear together. A missing or unauthorized project is rejected. The header selects a project; it does not create one or grant membership.

For spend funded by the project instead of the caller, select project_only accounting in Bifrost. A plain virtual key without a resolved user requires open project membership; use Enterprise SSO for explicit user membership and per-member shares. Deployment-wide caps still apply.

Claude Desktop on 3P has its own configuration. See [Desktop project attribution](by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-desktop.md); bifrost configure claude writes Claude Code settings, not Desktop's third-party inference settings.
