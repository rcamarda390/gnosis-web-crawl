---
title: "Move from the Local to the Copilot harness: Use the Local harness temporarily for a blocker"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/move-to-copilot.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Move from the Local to the Copilot harness: Use the Local harness temporarily for a blocker."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-move-to-copilot.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-move-to-copilot-5.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-move-to-copilot-7.md
---

# Move from the Local to the Copilot harness

> Source: https://code.visualstudio.com/docs/agents/run/move-to-copilot.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Move from the Local to the Copilot harness: Use the Local harness temporarily for a blocker.

## Use the Local harness temporarily for a blocker

feature(local-harness)

If an integration has no supported replacement in the Copilot harness yet, use the Local harness feature(local-harness) only when your organization's controls permit it. In the editor, start a new session and select Local feature(local-harness) under Session Target. The Local harness feature(local-harness) isn't available in the Agents window.

Administrators can temporarily set vscode.temporaryDefaultToLocalHarness to true. This keeps the Local harness feature(local-harness) available and stops automatic routing to the Copilot harness, even when managed deny rules or sandbox settings would normally require it. Explicit and remembered harness choices are preserved.

The temporary default doesn't override vscode.temporaryAllowLocalHarness: false. It also doesn't restore Claude and Codex when enterprise-managed settings disable them.

> [!WARNING]
> The Local harness feature(local-harness) cannot enforce Copilot runtime-only permission and sandbox controls. Keeping the same managed configuration while falling back to the Local harness feature(local-harness) does not preserve those protections. An administrator must review and accept this gap before permitting fallback.

The Local harness feature(local-harness) and the temporary default setting will be removed in February 2027. Track the integration blocker, test a supported replacement, and remove the temporary exception before then. See [Local harness availability settings](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md) feature(local-harness) and [the administrator fallback guidance](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md).

## How do I try the Copilot harness features?

Start a Copilot harness session, then use the starting steps below. The linked guides cover platform requirements, account access, and organization controls.

| Feature | Get started |
|---------|-------------|
| [Local sandboxing](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing.md) | Set setting(chat.agent.sandbox.enabled) to on on the execution host. Start a new session and run /sandbox policy to check the restrictions. |
| [Copilot Fusion](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md) | Select Copilot Fusion in the model picker, then choose an available effort level. |
| [Assisted permissions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md) | Open the permissions picker in the chat input and select Assisted permissions. |
| [Copilot connectors](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-copilot-connectors.md) feature(copilot-connectors) | Run Chat: Open Customizations, select Browse, and choose Copilot Connectors. Select a service and choose Connect, then review and authorize its access. |
| [Canvases](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-canvases.md) feature(canvases) | Turn on setting(chat.canvases.enabled), start a new session, and send a message. Install a canvas-providing plugin from Browse > Canvases, then ask the agent to open its canvas. |

## Can I still review and undo the agent's edits?

Yes. Copilot harness sessions in the editor support Keep and Undo through the [working set](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md) feature(editor-working-set), which is on by default. Open a file from the changed-files list and use the inline controls to keep or undo individual changes. In the Agents window, use the [Changes view](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md).

Pending edits are already saved to disk. Keep clears their pending-review state. It doesn't stage or commit them. The working set tracks supported agent edit tools, not changes made through terminal commands or scripts. Review those changes separately, for example in Source Control.
