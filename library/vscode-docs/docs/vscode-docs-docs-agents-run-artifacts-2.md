---
title: "Use artifacts in agent sessions: Remove an artifact or reference"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/artifacts.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Use artifacts in agent sessions: Remove an artifact or reference."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-artifacts.md
---

# Use artifacts in agent sessions

> Source: https://code.visualstudio.com/docs/agents/run/artifacts.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Use artifacts in agent sessions: Remove an artifact or reference.

## Remove an artifact or reference

To remove an individual recorded item, hover over or focus the item next to the chat input, and then select its remove action. If a group contains multiple items, first select the group to open the list. The removal persists when you reload or reopen the session.

Removing an item deletes only its record from the current session. It doesn't delete a file or website, revert file changes, or modify an issue or pull request.

Not every displayed item is removable. The remove action is available only when the session provider supports removal and the recorded item has a stable ID. An issue or pull request association that VS Code discovers independently might remain visible or reappear after you remove a recorded item. Derived file changes and independently discovered associations can't be removed with this action.

## Ask the agent to create artifacts

You can ask the agent to store something as an artifact by describing what you want in your prompt. For example:

* "Take a screenshot of my app and set it as an artifact"
* "Write a project plan and set it as an artifact"
* "Save these links as artifacts"

The agent then uses the #artifacts tool to add the resource to the artifacts panel. You don't need to reference the tool directly. Just describe what you want to keep, and the agent determines when to surface it as an artifact.

The agent can also use the #artifactRules tool to override the extraction rules for the current session. This replaces any settings-based rules for the duration of the session.

## Related resources

* [Chat overview](by-subject/vscode-docs/docs/vscode-docs-docs-chat-chat-overview.md)
* [Agent tools](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools.md)
* [AI settings reference](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings.md)
