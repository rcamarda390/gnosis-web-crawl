---
title: "Configure agent hooks in Visual Studio Code: Existing Local hooks"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Configure agent hooks in Visual Studio Code: Existing Local hooks."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-hooks.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-hooks-5.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-hooks-7.md
---

# Configure agent hooks in Visual Studio Code

> Source: https://code.visualstudio.com/docs/agent-customization/hooks.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configure agent hooks in Visual Studio Code: Existing Local hooks.

## Existing Local hooks

feature(local-harness)

<a id="configure-hooks-for-the-local-harness"></a>
<a id="create-your-first-local-hook"></a>
<a id="local-hook-file-locations"></a>
<a id="local-hook-configuration-formats"></a>
<a id="local-hook-lifecycle-events"></a>
<a id="agent-scoped-hooks-for-local"></a>
<a id="agent-scoped-hooks-for-the-local-harness"></a>
<a id="local-hook-examples"></a>

Use this section only to identify an existing Local setup before [migrating it](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md).

* Local discovers repository and user hook files, configured chat.hookFilesLocations, and agent or plugin hooks. Claude settings files require chat.useClaudeHooks.
* setting(chat.useHooks) controls Local execution and also controls some Copilot hook sources. chat.hookFilesLocations and chat.useClaudeHooks do not configure the shared Copilot runtime.
* The Local parser accepts PascalCase and Copilot event aliases, command aliases, and nested Claude command groups. It ignores matcher values and still sends Local payloads.
* Local agent-scoped hooks require a trusted workspace and chat.useHooks. A scoped Stop hook is treated as SubagentStop when the agent runs as a subagent.

The [Local reference](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-hooks-reference.md) retains the configuration, input, and output details needed to convert those scripts. For new hooks, use the Copilot examples above.

## Troubleshoot hooks

1. Confirm the Session Target, installed runtime version, and hook source.
1. Open Hooks in the Agent Customizations editor. Review any Won't run explanation and notices about hook files that could not load. For a deprecated Local-format hook, follow [Migrate with Agent](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md).
1. Check whether another user, repository, settings, agent, or plugin source contributes the same command.
1. Run the script directly with a non-sensitive event fixture. Check its exit status and exact JSON output, including malformed-input behavior.
1. Start a disposable session and confirm the hook fires for the expected event and tool. A file shown in the editor is not proof that its script executed.
1. Check dependencies, path quoting, cwd, and permissions in the execution environment. Test timeouts separately from command errors.

In a live Copilot chat, a blocked prompt shows the hook's reason instead of a model reply. Tool calls denied by a hook show the reason and are identified as blocked by hooks rather than ordinary failures. When the runtime identifies a failed hook's source, the diagnostic also names its configuration file. A warning about unusable output means that the runtime did not use the reported output, not that it disabled the hook.

Use setting(chat.hooks.showWarnings) to show hook execution errors and warnings. It is on by default in Insiders. Disable Hook Warnings hides these diagnostics without disabling hooks. Blocked-prompt errors remain visible even with warnings off.

Some hook notices and blocked-tool details are not retained when you reopen a chat. Use the [agent debug logs](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-chat-debug-view.md) and the provider's diagnostics to investigate. Avoid logging complete prompts, arguments, results, or environment variables that might contain sensitive data.

## Troubleshoot hooks (cont. 1)

For an old Local setup, Chat: Configure Hooks lists its files, and the GitHub Copilot Chat Hooks output channel shows its command errors.
