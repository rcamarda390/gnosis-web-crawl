---
title: "How Copilot understands your workspace"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/workspace-context.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use How Copilot understands your workspace."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-workspace-context-2.md
---

# How Copilot understands your workspace

> Source: https://code.visualstudio.com/docs/agents/reference/workspace-context.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use How Copilot understands your workspace.

Copilot agents use search and file-reading tools to find relevant workspace code. For prompts like "where is authentication handled?" or "add tests for the list endpoint", they can gather context from related files instead of relying only on the current editor. What they find depends on available tools, indexing, exclusions, and the information you provide. Review their answers and edits against the source.

This article explains the tools and indexes Copilot uses to discover workspace context, and the limits to consider when a result is incomplete. An index helps find relevant snippets; it doesn't put the entire workspace into each model request.

## Search and read tools

When you send a prompt, Copilot analyzes what information it needs and automatically selects the right combination of search tools to either answer your question or start generating code edits. Copilot runs multiple tools for this, reviews the results, and automatically performs follow-up searches until it has a good understanding of the problem.

For example, when asked to "add error handling to the payment service", the agent might:

1. Use semantic search to find payment-related code across the project.
1. Use grep to find existing error handling patterns in the codebase.
1. Use usages to trace how the payment functions are called.
1. Use file search to locate related configuration and test files.
1. Read the relevant files and make coordinated changes.

This iterative approach lets the agent follow relationships across the codebase. It doesn't guarantee that every relevant file is found. Reference important files explicitly when you know they are needed.

Agents have access to the following built-in search tools. You can also explicitly reference these tools in your prompts by typing # followed by the tool name.

| Tool | Description |
|------|-------------|
| Semantic search (#codebase) | Finds code that matches the meaning of your question, not just exact keywords. Requires a workspace index. |
| Text search | Searches file content for text matches, such as specific keywords. |
| Grep | Searches for exact text or regex patterns across files. Works without an index. |
| File search | Finds files by name or glob pattern. |
| Usages | Combines Find All References, Find Implementation, and Go to Definition to trace how symbols are used across files. |
| List directory | Lists the contents of a directory to explore the project structure. |
| Read file | Reads the content of a specific file to examine its code in detail. |

## Search and read tools (cont. 1)

These tools work for any workspace size. For small projects, the entire workspace can be read directly into the agent's context. For larger projects, the agent selects the most efficient search strategy based on your project size and available resources.

## Search GitHub repositories beyond your workspace

In addition to searching the current workspace, agents can search code in other GitHub repositories. This is useful when the agent needs to learn about a codebase that is not open locally, for example to look up an API in an upstream library or compare an implementation across repositories.

| Tool | Description |
|------|-------------|
| Semantic Search GitHub Repository (#githubRepo) | Semantic search a GitHub repository for relevant source code snippets. Specify a repository using owner/repo. |
| GitHub Text Search (#githubTextSearch) | Text search a GitHub repository or organization for files containing specific keywords or code patterns. |

For more advanced GitHub workflows, such as searching and managing issues or pull requests, use the [GitHub MCP server](https://github.com/github/github-mcp-server).
