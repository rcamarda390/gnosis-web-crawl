---
title: "How Copilot understands your workspace: Semantic index sources"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/workspace-context.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use How Copilot understands your workspace: Semantic index sources."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-workspace-context.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-workspace-context-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-workspace-context-4.md
---

# How Copilot understands your workspace

> Source: https://code.visualstudio.com/docs/agents/reference/workspace-context.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use How Copilot understands your workspace: Semantic index sources.

## Semantic index sources

The index source determines availability and how quickly the index becomes available for the first time:

* GitHub repositories: GitHub indexes the GitHub repositories in your workspace. Sign in with your GitHub account to use them. This index only needs to be built once per repository, which means it is often instantly available. GitHub builds and updates this index when needed. This is fast for small and medium-sized projects, but might take some time if your repository contains hundreds of thousands of files. Remote indexing works for repositories hosted on GitHub.com or GitHub Enterprise Cloud. It is not supported for GitHub Enterprise Server.

* Azure DevOps repositories: Indexes are automatically built and maintained. Sign in with your Microsoft account in VS Code for Copilot to start using the index. Check the Copilot Status Bar item for the current index status.

* Other workspaces: For local folders and repositories without a supported GitHub or Azure DevOps repository index, Copilot can use external ingest. This uploads indexable workspace files to GitHub to make them searchable. It must be permitted by your account's policy and enabled for the workspace. See [semantic indexing for non-GitHub repositories](https://docs.github.com/en/copilot/concepts/prompting-and-context/repository-indexing#semantic-indexing-for-non-github-repositories) for availability and policy requirements.

External ingest also helps search files and local changes that aren't covered by an existing repository index. If you see 'External ingest is disabled', follow the troubleshooting guidance.

When indexing is available and enabled, run the Build Codebase Semantic Index command from the Command Palette to build or rebuild the index for the current workspace on demand.

## What content is included in the semantic index

VS Code indexes relevant text files that are part of your current project. This is not limited to specific file types or programming languages. VS Code automatically skips some common file types that are typically not relevant, such as .tmp or .out files.

The workspace index also excludes files that are excluded from VS Code by the setting(files.exclude) setting or by a .gitignore file.

Binary files, such as images or PDFs, are not indexed.

## Tips for better results

The way you phrase your prompt influences which tools the agent uses and the quality of the results.

* Be specific: avoid vague terms like "what does this do", where "this" could mean the last answer, current file, or whole project.
* Use code terms: use function names, class names, and concepts that appear in your code so the agent can find exact matches.
* Add context manually: select code, reference files, or [#-mention context items](by-subject/vscode-docs/docs/vscode-docs-docs-chat-copilot-chat-context.md) such as debug context, terminal output, and more.
* Scope your request: responses can draw from multiple references, such as "find exceptions without a catch block". But don't expect a full codebase analysis, such as "how many times is this function invoked?".
* Use external tools for non-code questions: for information like "who contributed to this file?", configure the relevant [tools or MCP servers](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools.md).

## Private repositories

To use semantic search for private repositories, Copilot may need additional permission. If these permissions are not already granted, VS Code asks for them at startup. Once granted, the session is securely stored for the future.

Modal window asking for additional authentication for a private repository.

Learn more about security, privacy, and transparency in the [GitHub Copilot Trust Center](https://resources.github.com/copilot-trust-center/).

## Do I need to use #codebase in my prompts?

No. Agents automatically use semantic search when it makes sense. You don't need to add #codebase to your prompt.

The #codebase tool is always semantic and provides consistent results. If you want to force a semantic search for a specific prompt, you can still add #codebase as a [context item](by-subject/vscode-docs/docs/vscode-docs-docs-chat-copilot-chat-context.md).
