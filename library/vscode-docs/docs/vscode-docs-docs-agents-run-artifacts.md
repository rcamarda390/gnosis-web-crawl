---
title: "Use artifacts in agent sessions"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/artifacts.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Use artifacts in agent sessions."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-artifacts-2.md
---

# Use artifacts in agent sessions

> Source: https://code.visualstudio.com/docs/agents/run/artifacts.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Use artifacts in agent sessions.

The artifacts panel in Visual Studio Code surfaces important resources, such as screenshots, plans, and documents, alongside the chat conversation. Artifacts can come from multiple sources simultaneously and are displayed in a collapsible tree control, grouped by origin.

> [!NOTE]
> The features on this page work in both the [Chat view](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-chat-view.md) and the [Agents window](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md).

> [!NOTE]
> To enable the artifacts panel, set setting(chat.artifacts.enabled) to true.

<div class="docs-action" data-show-in-doc="false" data-show-in-sidebar="true" title="Try artifacts in action">
Launch a chat prompt that asks the agent to save a screenshot as an artifact.

* [Open in VS Code](vscode://GitHub.Copilot-Chat/chat?agent=agent%26prompt=Take%20a%20screenshot%20of%20my%20app%20and%20set%20it%20as%20an%20artifact.)

</div>

Screenshot of the artifacts panel in the Chat view, showing example artifacts such as links, images, and documents.

## Artifacts and references

Agent sessions can surface both artifacts and references next to the chat input. Artifacts represent notable results or resources the session works on, while references provide supporting information that the session only consults.

For GitHub issues and pull requests, an item is an artifact when the session works on it, even if the item existed before the session started. An issue or pull request that the session only uses for information is a reference.

## Artifact sources

Artifacts can appear in the panel from different sources, which are merged and grouped by origin:

* Rules-based extraction: VS Code automatically extracts artifacts from conversation content based on configurable MIME type patterns, file path globs, or memory file paths. For example, the built-in rules surface screenshots and plan documents. See Configure artifact extraction rules for details.
* Agent-set artifacts: the agent explicitly sets artifacts by using the #artifacts tool. Each update replaces the previous agent artifact list.
* Subagent artifacts: when the agent delegates work to subagents, each subagent can set its own artifacts, shown in separate groups labeled with the subagent's name.

## Configure artifact extraction rules

Rules-based extraction uses three settings, each mapping a pattern to a group configuration. The group configuration has a groupName (display label) and an optional onlyShowGroup flag (when true, only the group header is shown instead of individual items).

| Setting | Description | Default |
|---------|-------------|---------|
| setting(chat.artifacts.rules.byMimeType) | Match tool results by MIME type pattern, such as "image/*". | { "image/*": { "groupName": "Screenshots", "onlyShowGroup": true } } |
| setting(chat.artifacts.rules.byFilePath) | Match workspace files by glob pattern, such as "/*plan*.md". | { "/*plan*.md": { "groupName": "Plans" } } |
| setting(chat.artifacts.rules.byMemoryFilePath) | Match memory tool writes by glob pattern, such as "/*plan*.md". | { "/*plan*.md": { "groupName": "Plans" } } |

For example, to add a rule that surfaces HTML files written by the agent as artifacts, add the following to your settings:

```json
"chat.artifacts.rules.byFilePath": {
    "**/*.html": { "groupName": "Web Pages" }
}
```

To disable rules-based extraction entirely, set all three rule settings to {}.

## Use artifacts

When artifacts are available, the artifacts panel appears alongside the conversation. Artifacts are organized in groups based on their source.

* Select an artifact to open the corresponding resource. For example, selecting an image artifact shows a preview, while selecting a document artifact opens the file in the editor.
* Artifacts from the agent replace the previous agent list each time the agent updates them.
* Each subagent's artifacts are shown in a separate group. You can clear a specific subagent's artifacts independently.
* Rules-based artifacts update automatically as the conversation progresses. If you change the rule settings, the artifacts panel reflects the updated rules.
