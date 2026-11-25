---
title: "Legacy Local hooks reference: PreCompact"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/hooks-reference.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Legacy Local hooks reference: PreCompact."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-hooks-reference.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-hooks-reference-4.md
---

# Legacy Local hooks reference

> Source: https://code.visualstudio.com/docs/agents/reference/hooks-reference.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Legacy Local hooks reference: PreCompact.

## PreCompact

The PreCompact hook fires before the harness compacts conversation context.

### Input

In addition to the common input, the hook receives:

```json
{
  "trigger": "auto"
}
```

| Field | Type | Description |
|-------|------|-------------|
| trigger | string | How compaction started. The value is "auto" when the conversation exceeds the prompt budget. |

The hook supports the common output.

## Related resources

* [Configure agent hooks](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-hooks.md)
* [Create custom agents](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-agents.md)
* [Use subagents](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-subagents.md)
