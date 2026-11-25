---
title: "How Copilot understands your workspace: What the agent has access to"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/workspace-context.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use How Copilot understands your workspace: What the agent has access to."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-workspace-context.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-workspace-context-3.md
---

# How Copilot understands your workspace

> Source: https://code.visualstudio.com/docs/agents/reference/workspace-context.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use How Copilot understands your workspace: What the agent has access to.

## What the agent has access to

Depending on the harness, tools, and context settings, agents can gather information from:

* Indexable workspace files, subject to indexing and exclusion rules
* Directory structure with nested folders and file names
* Code symbols and definitions (classes, functions, variables)
* [Editor context](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-context.md), such as selected text, when included in the request
* Conversation history and previous tool results

> [!IMPORTANT]
> .gitignore is bypassed if you have a file open or have text selected within an ignored file.

## Improve agent search with exclusion settings

When an agent searches your workspace with text search or grep, every match returned becomes part of the conversation context, even if the agent never opens the file. Generated files, build artifacts, logs, and large datasets can produce many irrelevant matches that fill the context window with noise.

Configure exclusion settings to keep agent searches focused on source code you care about:

* .gitignore: excludes files from text search, grep, and the semantic index.
* setting(files.exclude): hides files from the Explorer and excludes them from text search, grep, and the semantic index.
* setting(search.exclude): excludes files from text search and grep while keeping them visible in the Explorer.

Strict exclusions improve search relevance, speed up searches over large workspaces, and reduce the tokens consumed by search results. This also helps [manage AI credit usage](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-optimize-usage.md).

Add exclusion patterns to your [workspace settings](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md). Patterns use [glob syntax](https://code.visualstudio.com/docs/editor/glob-patterns.md).

> [!TIP]
> When a text search returns no results, the agent receives a hint that the pattern may be excluded, for example when investigating a dependency in node_modules.

## Semantic search

The semantic search tool (#codebase) finds code by meaning rather than exact keywords.

Semantic search requires an index so that it can run quickly, even on very large codebases. Copilot maintains supported indexes automatically when indexing is available for your workspace. Availability depends on the repository host, your account's policies, and workspace settings.

You can view the indexing status in the Copilot status dashboard in the VS Code Status Bar.

Screenshot showing the workspace index status in the Copilot status menu.
