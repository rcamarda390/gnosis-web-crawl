---
title: "Manage approvals and permissions: Manage tool approvals"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/approvals.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Manage approvals and permissions: Manage tool approvals."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals-5.md
---

# Manage approvals and permissions

> Source: https://code.visualstudio.com/docs/agents/run/approvals.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage approvals and permissions: Manage tool approvals.

## Manage tool approvals

To review a terminal approval saved with Always Allow on your machine:

1. Focus a session on the local Agent Host. Run Chat: Manage Tool Approval from the Command Palette (kb(workbench.action.showCommands)).

1. Find the terminal command rule. Clear its checkbox to change it to an explicit ask, or select Delete to remove the rule from your User settings.

Deleting the rule withdraws that saved approval. The command might still run without asking because of another saved approval, a built-in default, or an earlier runtime decision. You can also edit setting(chat.tools.terminal.autoApprove) directly in User settings.

For an approval saved with In this Session, start a new session to work without it. The original session keeps the approval. If you chose Always Allow on a remote host, neither starting a new session on that host nor editing local User settings withdraws the approval.

The same command lists supported tool approvals for the active Agent Host, including approvals for an MCP server or its individual tools. In the client-managed tool picker, without approval lets a tool run without asking, while without reviewing result lets its result enter the chat context without review. Don't treat approving execution as trusting external content.

#### Reset tool confirmations

Chat: Reset Tool Confirmations clears client-managed tool confirmation preferences. It doesn't delete terminal rules from User settings, remove approvals saved on the Agent Host, or reset approvals on another host.

## URL approval

URL approval controls whether Copilot can contact a website to retrieve information, such as API documentation. Approving the request doesn't mean you trust the content the site returns.

Review the destination in the web fetch prompt. In a session on your machine, Always Allow Fetching saves approval for requests to the displayed website in setting(chat.tools.urls.autoApprove). Remote agent sessions keep their own saved approvals. See scope approvals to approve one fetch or limit approval to the current session instead.

## Sandbox agent commands

Sandboxing limits which files a terminal command can read or change and which network destinations it can reach. These limits apply on the machine where the command runs, including to programs the command starts.

Your permission level determines when Copilot asks to run a command. Approving the command doesn't change its sandbox limits. For example, even with Allow all, a command can't write to a folder the sandbox marks read-only. With Manual permissions, a sandboxed command can run without a prompt and still face the same restriction.

If a command needs more file access, prefer [allowing access to the specific path](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing.md) when offered. The command retries inside the sandbox. Allow Outside Sandbox is a different approval: it lets the command run without the sandbox's file and network restrictions.

To turn sandboxing on or off for the current session, select Sandboxing for terminal in the permissions picker. Your organization can require sandboxing. See [agent sandboxing](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing.md) for platform support and configuration.
