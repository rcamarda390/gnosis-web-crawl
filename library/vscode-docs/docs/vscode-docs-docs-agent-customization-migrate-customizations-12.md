---
title: "Migrate customizations to the Copilot harness in VS Code: Handle fields without a documented equivalent"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/migrate-customizations.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Migrate customizations to the Copilot harness in VS Code: Handle fields without a documented equivalent."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations-11.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations-13.md
---

# Migrate customizations to the Copilot harness in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/migrate-customizations.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Migrate customizations to the Copilot harness in VS Code: Handle fields without a documented equivalent.

## Handle fields without a documented equivalent

Do not carry these assumptions into a migrated script:

* Common Local outputs: continue, stopReason, and systemMessage are not a documented cross-event Copilot command-hook contract. Choose the destination's event-specific output. Do not treat denying one tool as stopping the whole session.
* Nested output envelopes: accepting a PascalCase input alias does not establish support for every Local hookSpecificOutput field. Emit the documented Copilot output.
* Transcripts and tool IDs: do not require transcript_path or tool_use_id on every event. Copilot documents transcript paths for particular events in the agent's workflow, not all tool events. A transcript filename or substring is not proof that the agent read or followed an instruction.
* Matcher behavior: Local ignores matcher values. Copilot applies documented matcher rules, including different semantics for compatible PreToolUse names. Recheck every filter, including invalid patterns and tools it should not match.
* SDK callback types: programmatic callbacks are not JSON-file command hooks. A field in SDK source, such as a callback-only prompt override, is not evidence that a shell hook can use it.
* Enforcement: ask depends on an interactive approval flow; do not assume it pauses an unattended session. GitHub also documents fail-open timeouts, including for policy hooks. Neither instructions nor a migrated hook alone establishes a security boundary.

## Example conversion

This example requests manual review for one tool. It does not run the tool or interpolate its arguments into a shell command. Use a disposable session and a harmless tool when verifying it.

Keep the original review-tool.cjs. Save the converted script as review-tool-copilot.cjs, and stage its configuration as .github/hooks/review-copilot.json.disabled until the direct checks pass. The suffix keeps the new file out of hook discovery.

Before, Local configuration:

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "type": "command",
        "command": "node .github/hooks/review-tool.cjs",
        "env": { "REVIEW_TOOL_NAME": "<local-tool-name>" },
        "timeout": 10
      }
    ]
  }
}
```

Before, Local script:

```javascript
const fs = require('node:fs');
const event = JSON.parse(fs.readFileSync(0, 'utf8'));
const toolName = process.env.REVIEW_TOOL_NAME;
if (!toolName || typeof event.tool_name !== 'string') {
  throw new Error('Configure REVIEW_TOOL_NAME and provide a Local tool event.');
}
process.stdout.write(JSON.stringify(event.tool_name === toolName ? {
  hookSpecificOutput: {
    hookEventName: 'PreToolUse',
    permissionDecision: 'ask',
    permissionDecisionReason: 'Review this tool call before it runs.'
  }
} : {}));
```

After, Copilot configuration:

```json
{
  "version": 1,
  "hooks": {
    "preToolUse": [
      {
        "type": "command",
        "command": "node .github/hooks/review-tool-copilot.cjs",
        "env": { "REVIEW_TOOL_NAME": "<copilot-tool-name>" },
        "timeoutSec": 10
      }
    ]
  }
}
```

After, Copilot script:
