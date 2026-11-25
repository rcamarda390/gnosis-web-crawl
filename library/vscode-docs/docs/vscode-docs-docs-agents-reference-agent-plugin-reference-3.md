---
title: "Agent plugin authoring reference: Automations in plugins"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/agent-plugin-reference.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Agent plugin authoring reference: Automations in plugins."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-agent-plugin-reference.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-agent-plugin-reference-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-agent-plugin-reference-4.md
---

# Agent plugin authoring reference

> Source: https://code.visualstudio.com/docs/agents/reference/agent-plugin-reference.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Agent plugin authoring reference: Automations in plugins.

## Automations in plugins

Agent Plugins can contribute automation templates that appear under Templates from Plugins in the [Agents window](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-automations.md). A template provides a reusable name, prompt, and schedule. It doesn't create or enable an automation when the plugin is installed.

> [!NOTE]
> Automation templates are a VS Code-specific plugin capability, not a portable Agent Plugins 1.0 component type.

## Automation template location

Store automation templates in an automations/ folder at the root of an Agent Plugins package. Each file must use the .automation.md suffix:

```text
my-plugin/
  plugin.json
  automations/
    daily-review.automation.md
    weekly-review.automation.md
```

To add templates from other folders, configure extensions.com.github.copilot.automations.paths in plugin.json. These paths are relative to the com.github.copilot/ folder and supplement the default automations/ folder:

```json
{
  "$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
  "name": "my-dev-tools",
  "version": "1.2.0",
  "extensions": {
    "com.github.copilot": {
      "automations": {
        "paths": [
          "./team-automations/"
        ]
      }
    }
  }
}
```

Set exclusive to true alongside paths to load templates only from the configured folders and skip the default automations/ folder.

## Automation template format

An automation template is a Markdown file with YAML frontmatter. The Markdown body is the prompt:

```markdown
---
version: 1
id: weekly-review
name: Weekly review
description: Review the workspace for regressions.
schedule:
  kind: cron
  expression: "30 10 * * 5"
  timeZone: local
---
Review the workspace changes from the past week.
Identify regressions and suggest follow-up actions.
```

The frontmatter supports these fields:

| Field | Required | Description |
|-------|:--------:|-------------|
| version | Yes | File format version. Use 1, or 2 when including disableConditions. |
| id | Yes | Identifier that is unique within the plugin. Use lowercase letters, numbers, periods, or hyphens, with a maximum of 64 characters. |
| name | Yes | Display name for the template. |
| description | No | Short description of the automation's purpose. |
| schedule | Yes | Manual, hourly, or five-field cron schedule. |
| disableConditions | No | One afterDate condition with a date set to an ISO 8601 timestamp with a time zone. Requires version 2. |

To include an [end date](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-automations.md), use these fields alongside the other required frontmatter fields:

```yaml
version: 2
disableConditions:
  - kind: afterDate
    date: "2027-01-31T17:00:00Z"
```

Replace the example timestamp with the intended future cutoff. The end date is fixed, not a duration that restarts when someone uses the template. It stops scheduled runs without stopping an active run or preventing manual runs. End dates require a local or remote Agent Host and aren't supported for GitHub cloud automations.

Use one of these schedule formats:
