---
title: "Migrate customizations to the Copilot harness in VS Code: Example conversion (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/migrate-customizations.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Migrate customizations to the Copilot harness in VS Code: Example conversion (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations-12.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations-14.md
---

# Migrate customizations to the Copilot harness in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/migrate-customizations.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Migrate customizations to the Copilot harness in VS Code: Example conversion (cont. 1).

## Example conversion (cont. 1)

```javascript
const fs = require('node:fs');
const event = JSON.parse(fs.readFileSync(0, 'utf8'));
const toolName = process.env.REVIEW_TOOL_NAME;
if (!toolName || typeof event.toolName !== 'string') {
  throw new Error('Configure REVIEW_TOOL_NAME and provide a Copilot tool event.');
}
process.stdout.write(JSON.stringify(event.toolName === toolName ? {
  permissionDecision: 'ask',
  permissionDecisionReason: 'Review this tool call before it runs.'
} : {}));
```

Replace the placeholders with names observed in each session, not with a guessed rename. Use the [tool-name diagnostic](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-hooks.md) to identify a harmless tool in the Copilot session. A hook that validates arguments must also validate the structure of toolArgs before using it. This example requires Node.js on the execution host, not a CLI installation.

A post-tool reminder needs an output conversion too:

```json
{
  "hookSpecificOutput": {
    "hookEventName": "PostToolUse",
    "additionalContext": "Review the edited documentation against the writing guidelines."
  }
}
```

The Copilot command-hook output is:

```json
{
  "additionalContext": "Review the edited documentation against the writing guidelines."
}
```

## Personal hooks and inline settings

Use the same converted script for a personal hook. Store review-tool-copilot.cjs in your user hook directory, not in a repository. Stage this configuration as ~/.copilot/hooks/review-copilot.json.disabled:

```json
{
  "version": 1,
  "hooks": {
    "preToolUse": [
      {
        "type": "command",
        "command": "node \"<absolute-user-hooks-path>/review-tool-copilot.cjs\"",
        "env": { "REVIEW_TOOL_NAME": "<copilot-tool-name>" },
        "timeoutSec": 10
      }
    ]
  }
}
```

Replace <absolute-user-hooks-path> with the user hook directory on the execution host. Keep the quotes around the script path, including when it contains spaces:

| Platform | Example JSON command value |
|----------|------------------------------|
| macOS | "node \"/Users/<user>/.copilot/hooks/review-tool-copilot.cjs\"" |
| Linux | "node \"/home/<user>/.copilot/hooks/review-tool-copilot.cjs\"" |
| Windows | "node \"C:\\Users\\<user>\\.copilot\\hooks\\review-tool-copilot.cjs\"" |

If COPILOT_HOME is set, use its hooks directory instead. The review script does not create a log. If you use the [diagnostic script](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-hooks.md), its log is written beside the script in your user directory.

Alternatively, keep the configuration inline in ~/.copilot/settings.json while leaving the script in the user hook directory. Merge the following hooks member into the existing settings object after validating the script:

```json
{
  "hooks": {
    "preToolUse": [
      {
        "type": "command",
        "command": "node \"<absolute-user-hooks-path>/review-tool-copilot.cjs\"",
        "env": { "REVIEW_TOOL_NAME": "<copilot-tool-name>" },
        "timeoutSec": 10
      }
    ]
  }
}
```

## Personal hooks and inline settings (cont. 1)

Preserve unrelated settings and existing hook entries. If hooks or preToolUse already exists, merge into it rather than adding a duplicate JSON property. The standalone hook-file version property is not needed for this inline map. Choose either the standalone file or inline settings for this hook, not both.

For a shared plugin, use the [bundled-script configuration](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-agent-plugin-reference.md) instead of a personal absolute path.
