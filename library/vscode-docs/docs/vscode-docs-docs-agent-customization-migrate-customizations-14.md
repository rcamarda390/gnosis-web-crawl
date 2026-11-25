---
title: "Migrate customizations to the Copilot harness in VS Code: Check the converted script directly"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/migrate-customizations.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Migrate customizations to the Copilot harness in VS Code: Check the converted script directly."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations-13.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations-15.md
---

# Migrate customizations to the Copilot harness in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/migrate-customizations.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Migrate customizations to the Copilot harness in VS Code: Check the converted script directly.

## Check the converted script directly

These checks invoke only the converted script, not an agent or the named tool. Keep its hook configuration inactive while running them. In a terminal at the repository root, pass a matching event on stdin:

macOS or Linux:

```bash
printf '%s\n' '{"toolName":"view","toolArgs":{"path":"README.md"}}' |
  REVIEW_TOOL_NAME=view node .github/hooks/review-tool-copilot.cjs
printf '\nExit code: %s\n' "$?"
```

Windows PowerShell:

```powershell
$env:REVIEW_TOOL_NAME = 'view'
'{"toolName":"view","toolArgs":{"path":"README.md"}}' |
  node .github/hooks/review-tool-copilot.cjs
Write-Host "`nExit code: $LASTEXITCODE"
```

For a personal hook, replace the script argument with its quoted absolute path. The matching fixture must return the following JSON and exit with code 0:

```json
{
  "permissionDecision": "ask",
  "permissionDecisionReason": "Review this tool call before it runs."
}
```

Repeat with the following stdin values, keeping REVIEW_TOOL_NAME=view:

| Input | Expected stdout | Expected exit code |
|-------|-----------------|--------------------|
| {"toolName":"grep","toolArgs":{}} | {} | 0 |
| {} | No decision JSON; an error on stderr | Nonzero |
| not-json | No decision JSON; a parse error on stderr | Nonzero |

These fixtures check the script's input and output handling. They do not establish live tool coverage or approval behavior. For the session check, set REVIEW_TOOL_NAME to the actual name found with the [tool-name diagnostic](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-hooks.md), then verify the hook in an interactive Copilot session.

## Verify before retiring the original

1. Run the direct script checks while the destination configuration is inactive. For your own scripts, also exercise argument validation and malformed input.
1. Disable the original hook without deleting its backup. Activate only the converted configuration you intend to use. For the standalone example, rename review-copilot.json.disabled to review-copilot.json; for settings, merge the validated hook entries into the existing hooks map.
1. Select Copilot as the Session Target and start a new disposable session. Confirm the intended source is discovered and the hook actually fires. A visible file alone is not proof of execution.
1. Test allow, deny, and approval paths as applicable. Separately test a command error and a timeout; they do not necessarily have the same result.
1. Test the relevant events in the agent's workflow, including resuming a session or completing a subagent when used. Check that each hook runs once, not once per duplicate source.
1. Repeat in the target operating system, remote host, container, or worktree. Verify cwd, script dependencies, user folders, and sandbox access without logging credentials or full prompts.
1. Only then retire the old configuration. Publish shared changes through the repository or plugin's normal review process.
