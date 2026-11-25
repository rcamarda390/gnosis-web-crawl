---
title: "Manage approvals and permissions: Permission levels"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/approvals.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Manage approvals and permissions: Permission levels."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals-3.md
---

# Manage approvals and permissions

> Source: https://code.visualstudio.com/docs/agents/run/approvals.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage approvals and permissions: Permission levels.

## Permission levels

In the chat input, open the permissions picker and choose how much review you want for the current Copilot session.

Screenshot of the permissions picker in chat.

| Permission level | When to choose it |
|---|---|
| Manual permissions (default) | You want to review actions that the runtime hasn't approved and that no rule or saved approval covers. Manual doesn't mean that every command prompts. |
| Assisted permissions | You want a model to assess proposed actions and ask you about those that need review. The reviewer can make mistakes. You can give the reviewer instructions. |
| Allow all | You trust the workspace and want to skip ordinary tool confirmations, including for destructive actions. This doesn't override organization policy or grant access outside an enabled sandbox. |

To start new Copilot sessions with a particular permission level, set approvals in setting(chat.defaultConfiguration). For example, to start with Assisted permissions, add this to your settings:

```json
{
  "chat.defaultConfiguration": {
    "approvals": "assisted"
  }
}
```

You can change the level during a session. The session remembers your choice when you resume it. Your organization can [set a managed default or restrict which levels you can select](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md).

Autopilot is a mode, not a fourth permission level. It tells the agent to keep working, not which actions you've approved.

## Scope approvals in Copilot sessions

A scoped approval lets you approve matching requests, such as fetches from the same host, without approving every use of the tool.

With Manual permissions, check what each option in the approval dropdown covers:

| Action | What you're approving |
|---|---|
| Terminal command | The exact command or a suggested prefix. For example, approving the prefix npm run build covers other arguments to that script, but not npm run deploy. |
| Web fetch | The displayed host. Approving https://example.com doesn't cover http://example.com or https://sub.example.com. |
| File read or edit | The selected file or, when offered, a folder. A folder approval covers the nearest parent Git repository, or the file's parent folder if there is no repository. Approval to read doesn't imply approval to edit. |

Then choose whether to approve this request once or save the approval for matching requests:

* Allow Once saves nothing. Choose it if you haven't decided whether similar calls should run automatically.
* In this Session applies when you continue or resume this session. A new session doesn't inherit the saved approval.
* Always Allow saves the approval for future sessions on the same Agent Host, including after a restart. Terminal approvals saved on a remote host stay there. You can't remove them from the local approval picker. Prefer one-time or session approval if you don't need it to persist.

These are tool approvals. A prompt to [grant sandbox path access](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing.md) asks a different question and has different scopes.
