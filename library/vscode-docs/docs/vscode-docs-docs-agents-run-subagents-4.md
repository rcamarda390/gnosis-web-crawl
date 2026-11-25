---
title: "Use subagents in Visual Studio Code: Subagents by harness"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/subagents.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use subagents in Visual Studio Code: Subagents by harness."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-subagents.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-subagents-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-subagents-5.md
---

# Use subagents in Visual Studio Code

> Source: https://code.visualstudio.com/docs/agents/run/subagents.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use subagents in Visual Studio Code: Subagents by harness.

## Subagents by harness

The selected harness determines the delegation tools, custom-agent format, and model behavior. Don't assume that a working definition or setting in one harness has the same effect in another.

{% tabs id="subagents-by-harness" %}
{% tab label="Copilot" %}

<a id="copilot"></a>

Use the delegation and custom helper workflows above. Copilot uses its native task tool rather than Local's runSubagent. If an existing coordinator names a tool explicitly, review both its instructions and tool list when migrating. See the [subagent migration FAQ](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md).

For provider-specific behavior, see [Copilot built-in and custom agents](https://docs.github.com/en/copilot/concepts/agents/copilot-cli/about-custom-agents).

{% /tab %}
{% tab label="Claude" %}

<a id="claude"></a>

Ask Claude to delegate a focused task, or let it choose a subagent. For reusable specialists, use the [Claude agent format](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-agent-file-reference.md), rather than assuming the Copilot example is portable.

See [Claude subagents](https://code.claude.com/docs/en/sub-agents) for native configuration and behavior, and [the harness setup guide](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md) for the integration in VS Code.

{% /tab %}
{% tab label="Codex" %}

<a id="codex"></a>

Ask Codex to delegate independent tasks and collect their results. It uses provider-native subagents and configuration. See [Codex subagents](https://developers.openai.com/codex/multi-agent) and the [experimental direct integration](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md) for availability and setup.

{% /tab %}
{% /tabs %}

## Subagents by harness (cont. 1)

Provider documentation also covers CLI workflows. Commands and configuration options can differ in VS Code. Claude and Codex are unavailable when [Copilot enterprise-managed settings apply](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md), unless your administrator permits them.

## Troubleshoot delegation

| What you observe | What to check |
|---|---|
| The main agent does the task itself. | Explicitly request a subagent with a bounded task and expected result. Check tool activity to distinguish actual delegation from a response that only describes it. |
| A custom helper isn't available for delegation. | Check the selected harness, workspace, file errors, and disable-model-invocation. user-invocable: false only hides it from the picker. See [custom-agent troubleshooting](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-agents.md). |
| The helper has unexpected tools. | Check the tool names supported by that harness and inspect the helper's actual calls. A 'do not edit' instruction isn't a substitute for tool restrictions. |
| A requested model doesn't run. | Check that the model is available for the selected harness and use the error details to choose an alternative. Local has additional model-selection constraints. |
| The result is too broad or misses relevant context. | Narrow the task, supply the relevant files and constraints, and specify the output. Send the follow-up through the main chat. |

<a id="local"></a>

## Local harness compatibility

The Local harness is deprecated feature(local-harness). Its editor-based runSubagent tool differs from the native delegation tools described above.
