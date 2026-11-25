---
title: "Manage approvals and permissions: Automatically approve terminal commands"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/approvals.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Manage approvals and permissions: Automatically approve terminal commands."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals-4.md
---

# Manage approvals and permissions

> Source: https://code.visualstudio.com/docs/agents/run/approvals.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage approvals and permissions: Automatically approve terminal commands.

## Automatically approve terminal commands

A terminal approval rule matches a [shell command](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools.md) or command pattern and specifies whether to run it without asking or request your confirmation. In a Copilot session with Manual permissions, not every command reaches these rules.

* Runtime approval: The runtime can approve a read-only or sandboxed command without checking terminal rules. A rule can't force a prompt for that command, and approval in chat can't override a policy block.
* Terminal rules: If the command still needs a decision, the Agent Host checks terminal rules and saved approvals together. An explicit ask rule wins over a matching allow rule or saved approval. If neither an explicit rule nor a saved approval matches, built-in rules allow some commands to run automatically and require confirmation for others.

Decision diagram showing that policy can block a command and runtime approval can let it run without asking. Otherwise, the Agent Host checks terminal rules and saved approvals to decide whether to prompt.

If the command still needs confirmation, review it in chat. You might see only Allow Once and Skip, for example if an explicit rule calls for confirmation, rule-based approval is off, or the shell command can't be analyzed safely.

#### Configure terminal approval rules

For Copilot sessions on your machine, add your rules to setting(chat.tools.terminal.autoApprove) in User settings, not Workspace settings. To view these settings, select the User tab in the [Settings editor](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md). If you [connect to a remote agent session](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions.md), your local terminal approval rules don't apply to that session.

Each entry pairs a command pattern with a decision: true lets a matching command run without asking, and false asks for confirmation rather than blocking it. For example:

## Automatically approve terminal commands (cont. 1)

```json
{
  "chat.tools.terminal.autoApprove": {
    "npm run lint": true,
    "npm run build": false
  }
}
```

When a command reaches the rule check, npm run lint can run without asking. npm run build prompts, even if you previously approved it for the session. Running npm run lint && npm run build also prompts because the build requires confirmation.

Choose what to match. Use a plain command prefix such as "npm run lint" to include calls with additional arguments. To match only npm run lint without arguments, use an anchored regular expression as the key: "/^npm run lint$/".

By default, rules match each subcommand separately. To check the entire command line instead, use matchCommandLine: true. For example, this rule asks for confirmation when the command line contains the --fix flag:

```json
{
  "chat.tools.terminal.autoApprove": {
    "/--fix\\b/": { "approve": false, "matchCommandLine": true }
  }
}
```

Change how rules are applied (optional). You don't need to change these settings to add a rule:

* To stop using both command rules and saved command approvals, turn off setting(chat.tools.terminal.enableAutoApprove). This also removes the option to save a new command approval at the prompt. It doesn't change your permission level or force a prompt for commands the runtime already approves, including sandboxed commands.
* To review the built-in rules, run Preferences: Open Default Settings (JSON) from the Command Palette and search for chat.tools.terminal.autoApprove in the read-only file. To ignore those defaults on the local Agent Host but keep your rules and saved approvals, leave rule-based approval on and turn on setting(chat.tools.terminal.ignoreDefaultAutoApproveRules) (Experimental).

## Automatically approve terminal commands (cont. 2)

Command matching is best effort. To restrict file or network access, use sandboxing. For settings specific to the integrated terminal tool, see the [AI settings reference](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings.md).
