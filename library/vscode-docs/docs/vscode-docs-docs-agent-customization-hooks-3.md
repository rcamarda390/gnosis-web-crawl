---
title: "Configure agent hooks in Visual Studio Code: Create your first Copilot hook (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Configure agent hooks in Visual Studio Code: Create your first Copilot hook (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-hooks.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-hooks-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-hooks-4.md
---

# Configure agent hooks in Visual Studio Code

> Source: https://code.visualstudio.com/docs/agent-customization/hooks.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configure agent hooks in Visual Studio Code: Create your first Copilot hook (cont. 1).

## Create your first Copilot hook (cont. 1)

Add .github/hooks/tool-use.log to .gitignore. Start a new Copilot session and request a harmless task that uses a tool, such as reading a project file. Confirm that the log contains the tool name and that the task continues through its normal permission checks. Returning {} makes no permission decision; it does not automatically approve the tool.

The log is written beside the script, so moving the script to your user hook directory keeps its log there too. For shared plugin hooks, use the [bundled-script example](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-agent-plugin-reference.md); do not write logs into an installed plugin's code directory.

After verification, remove tool-use.log. Keep its .gitignore entry if you continue using the diagnostic, or remove the diagnostic configuration and script if you no longer need them. Before sharing the hook, review the script, document its Node.js dependency, and repeat the check in each intended environment, such as a container or remote workspace. A successful local check does not confirm that the execution host has the same paths, dependencies, or permissions.

If you prefer to create the configuration directly, save the JSON as .github/hooks/audit.json, creating the folder if needed. Add the same supporting script and perform the verification above.

## Choose a hook source

In the Agent Customizations editor, choose Workspace for shared repository hooks or User for personal hooks. The following table lists the underlying sources and other ways to distribute hooks:

| Need | Source |
|------|--------|
| Personal automation across repositories | User hook files in ~/.copilot/hooks/, or $COPILOT_HOME/hooks/ when COPILOT_HOME is set. |
| Automation shared with a repository | .github/hooks/*.json at the repository root |
| Hooks alongside other personal or repository settings | An inline hooks map in a supported Copilot settings file |
| A reusable setup with scripts and other customizations | [Agent plugins](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-agent-plugin-reference.md) |
| Automation active only for one custom agent | Agent-scoped hooks |
| Organization-managed validation | [Enterprise hook controls](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md) |

The Copilot harness reads inline hook settings in .github/copilot/settings.json, .github/copilot/settings.local.json, and ~/.copilot/settings.json. It also reads repository .claude/settings.json and .claude/settings.local.json. User config.json is not the hook settings file. For all supported sources, precedence, and policy directories, see [Copilot hook locations](https://docs.github.com/en/copilot/reference/hooks-reference#hooks-locations).

Applicable hooks from multiple sources run together. A new repository hook does not replace a user or plugin hook for the same event. Check for duplicates before enabling a migrated copy.

Also preserve disabled state. Execution controls differ between harnesses and hook sources. Follow the [preparation steps](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md) before switching.

## Choose a hook source (cont. 1)

In remote sessions and containers, the user folder and executable dependencies belong to the environment where the runtime runs. Local editor settings such as chat.hookFilesLocations do not configure Copilot discovery.
