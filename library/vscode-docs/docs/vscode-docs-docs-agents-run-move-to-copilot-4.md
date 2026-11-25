---
title: "Move from the Local to the Copilot harness: Continue between interfaces"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/move-to-copilot.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Move from the Local to the Copilot harness: Continue between interfaces."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-move-to-copilot.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-move-to-copilot-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-move-to-copilot-5.md
---

# Move from the Local to the Copilot harness

> Source: https://code.visualstudio.com/docs/agents/run/move-to-copilot.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Move from the Local to the Copilot harness: Continue between interfaces.

## Continue between interfaces

You can continue a Copilot session in either interface:

* From the editor, select Open in Agents, then select the existing session.
* From the Agents window, select Open in Editor.

The session keeps its harness, workspace, and worktree. See [continue between interfaces](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md).

The session's Agent Host must stay running. For sessions on your machine, don't quit VS Code or shut down the machine. [Editor-provided tools](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agent-host.md) still require a connected editor window.

## Roll out the Copilot harness in your organization

Standardize on the Copilot harness so developers can use its agent capabilities and administrators can enforce permissions and sandbox controls. Start with a pilot that covers the projects, integrations, and execution environments your developers use, including Remote SSH, WSL, and Dev Containers where applicable. Once those workflows are verified, require the harness for your rollout group and deploy the controls your organization needs.

Give pilot participants a support contact and the steps for reporting a transition blocker. Resolve blocking workflows before expanding the rollout.

## Require the Copilot harness

To require the Copilot harness for your rollout group, deploy these enterprise-managed settings on VS Code 1.143 or later:

```json
{
    "vscode": {
        "temporaryAllowLocalHarness": false,
        "temporaryDefaultToLocalHarness": false
    }
}
```

Add these keys to your enterprise-managed settings, not to the editor's user or workspace settings. temporaryAllowLocalHarness: false prohibits the Local, Claude, and Codex harnesses. It takes precedence over the temporary Local default. Setting temporaryDefaultToLocalHarness to false also clears that rollout opt-out.

If you want to encourage adoption without requiring the harness yet, set the ChatEditorPreferCopilotHarness device policy to true instead. It selects the Copilot harness when a new editor chat would otherwise use the Local harness feature(local-harness), without prohibiting other harnesses.

Configure the team's model and permission defaults separately from the harness requirement. For example, to make Copilot Fusion the starting model, set model to "auto" and choose a fusionTier of "standard", "high", or "max". See [managed model defaults](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md) and [permission-level defaults](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md). A default sets the starting choice for a new conversation, not a restriction on later choices.

Requiring the harness doesn't turn on sandboxing or add permission rules. Deploy those controls separately. Starting with VS Code 1.143, managed nonempty permissions.deny rules or sandbox.enabled: true also require the Copilot harness unless the temporary Local default applies. Other permissions.* settings and an empty deny list don't trigger that routing.

## Require the Copilot harness (cont. 1)

The separate [Claude and Codex availability rule](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md) depends on the presence of enterprise-managed settings, not only on the deny-list and sandbox routing triggers. Setting temporaryAllowLocalHarness to true doesn't override other restrictions.

After deployment, start a new editor chat and a new Agents window session. Confirm that they use the Copilot harness, prohibited harnesses are unavailable, and the intended model default appears. If the result differs, inspect Developer: Policy Diagnostics and check the effective temporary Local controls before changing the configuration. See [runtime policies and harness selection](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md).
