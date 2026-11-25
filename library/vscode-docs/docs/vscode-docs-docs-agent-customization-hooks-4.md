---
title: "Configure agent hooks in Visual Studio Code: Set up a personal hook"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Configure agent hooks in Visual Studio Code: Set up a personal hook."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-hooks.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-hooks-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-hooks-5.md
---

# Configure agent hooks in Visual Studio Code

> Source: https://code.visualstudio.com/docs/agent-customization/hooks.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configure agent hooks in Visual Studio Code: Set up a personal hook.

## Set up a personal hook

To use a new hook across repositories:

1. Open Hooks in the Agent Customizations editor with the Copilot harness selected.
1. Select New Hook (plus icon) next to User.
1. Choose the event, add a new hook, and follow the prompts to create its configuration in a supported user hook folder.
1. Add the supporting script to that folder and use its absolute, quoted path in the hook's command. The path and executable must exist in the environment where the agent runtime runs.

For example, adapt the diagnostic hook by placing log-tool-use.cjs in the user hook folder and updating its command path. Start a new session and verify its log as described above. Check the Hooks page for duplicate commands before testing.

If you prefer to create the files directly, use ~/.copilot/hooks/, or $COPILOT_HOME/hooks/ when COPILOT_HOME is set, for the configuration and script.

## Control which hooks run

In Copilot sessions, repository hooks require a [trusted working folder](by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-workspace-trust.md). Hooks declared by custom agents run only when every folder in the session is trusted. The Hooks page shows hooks that cannot run with a Won't run badge and an explanation.

To turn off repository and custom-agent hooks, set setting(chat.useHooks) to false in User settings. Copilot uses the User setting or an enforced ChatHooks policy, not the workspace setting. An open chat applies the change from its next message, after any running background subagents finish.

> [!IMPORTANT]
> This setting is not a global hook switch. User hooks, policy hooks, and hooks that the runtime loads from installed plugin folders still run. Administrators can use [managed hook-source controls](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md) to restrict which sources are eligible.

## Configure commands and event data

A command hook receives event data as JSON on standard input (stdin). It can return one final JSON output object on standard output (stdout). Keep ordinary diagnostic text on standard error (stderr). Redirect or suppress diagnostic output from child processes, such as package managers or dependency installers, if it would otherwise reach the hook's stdout. Extra text can invalidate the JSON response even when the hook exits successfully.

GitHub Copilot CLI also supports [structured progress messages](https://docs.github.com/en/copilot/reference/hooks-reference#progress-messages) on stdout before the final response. Each progress message must be a complete JSON object on its own line. Recognized progress lines are removed before the remaining output is parsed as one JSON document.

The Copilot harness supports a cross-platform command fallback and platform-specific bash or powershell commands. Command arguments belong in the command string. A shell-free exec and args form is also available; these arguments are not a replacement for the event JSON on stdin.

Use cwd, env, and timeoutSec only as documented in the [command-hook reference](https://docs.github.com/en/copilot/reference/hooks-reference#command-hooks). Review the command's dependencies and working directory when moving it to a user folder, plugin, remote host, or container.
