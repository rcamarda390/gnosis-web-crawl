---
title: "Legacy Local hooks reference: SessionStart"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/hooks-reference.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Legacy Local hooks reference: SessionStart."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-hooks-reference.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-hooks-reference-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-hooks-reference-5.md
---

# Legacy Local hooks reference

> Source: https://code.visualstudio.com/docs/agents/reference/hooks-reference.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Legacy Local hooks reference: SessionStart.

## SessionStart

The SessionStart hook fires when the first prompt starts the session.

### Input

In addition to the common input, the hook receives:

```json
{
  "source": "new"
}
```

| Field | Type | Description |
|-------|------|-------------|
| source | string | How the session started. Currently always "new". |

### Output

The hook can add context to the conversation:

```json
{
  "hookSpecificOutput": {
    "hookEventName": "SessionStart",
    "additionalContext": "Project: my-app 2.1.0 | Branch: main"
  }
}
```

| Field | Values or type | Description |
|-------|----------------|-------------|
| hookEventName | "SessionStart" | Identifies the event-specific output. |
| additionalContext | string | Context added to the conversation. |

## Stop

The Stop hook fires when the current agent execution is about to stop. The event does not indicate that the session ended or became inactive.

When a custom agent runs as a subagent, its Stop hook is treated as SubagentStop.

### Input

In addition to the common input, the hook receives:

```json
{
  "stop_hook_active": false
}
```

| Field | Type | Description |
|-------|------|-------------|
| stop_hook_active | boolean | true when the agent is already continuing because a previous Stop hook blocked it. |

### Output

The hook can require the agent to continue:

```json
{
  "hookSpecificOutput": {
    "hookEventName": "Stop",
    "decision": "block",
    "reason": "Run the test suite before finishing."
  }
}
```

| Field | Values or type | Description |
|-------|----------------|-------------|
| hookEventName | "Stop" | Identifies the event-specific output. |
| decision | "block" | Prevents the agent execution from stopping. |
| reason | string | Required when decision is "block". Explains why the agent should continue. |

> [!IMPORTANT]
> When a Stop hook blocks the agent, the additional turns consume [AI credits](https://docs.github.com/en/copilot/concepts/billing/usage-based-billing-for-individuals). Check stop_hook_active to prevent the agent from continuing indefinitely.

## SubagentStart

The SubagentStart hook fires when the agent starts a subagent.

### Input

In addition to the common input, the hook receives:

```json
{
  "agent_id": "subagent-456",
  "agent_type": "Plan"
}
```

| Field | Type | Description |
|-------|------|-------------|
| agent_id | string | Identifier for the subagent. |
| agent_type | string | Agent name, such as "Plan" or a custom agent name. |

### Output

The hook can add context to the subagent:

```json
{
  "hookSpecificOutput": {
    "hookEventName": "SubagentStart",
    "additionalContext": "Follow the project coding guidelines."
  }
}
```

| Field | Values or type | Description |
|-------|----------------|-------------|
| hookEventName | "SubagentStart" | Identifies the event-specific output. |
| additionalContext | string | Context added to the subagent conversation. |

## SubagentStop

The SubagentStop hook fires when a subagent is about to stop.

### Input

In addition to the common input, the hook receives:

```json
{
  "agent_id": "subagent-456",
  "agent_type": "Plan",
  "stop_hook_active": false
}
```

| Field | Type | Description |
|-------|------|-------------|
| agent_id | string | Identifier for the subagent. |
| agent_type | string | Agent name, such as "Plan" or a custom agent name. |
| stop_hook_active | boolean | true when the subagent is already continuing because a previous SubagentStop hook blocked it. |

### Output

The hook can require the subagent to continue:

```json
{
  "decision": "block",
  "reason": "Verify the results before completing."
}
```

| Field | Values or type | Description |
|-------|----------------|-------------|
| decision | "block" | Prevents the subagent from stopping. |
| reason | string | Required when decision is "block". Explains why the subagent should continue. |
