---
title: "How Copilot understands your workspace: What happens if my workspace is not semantically indexed?"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/workspace-context.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use How Copilot understands your workspace: What happens if my workspace is not semantically indexed?."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-workspace-context.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-workspace-context-3.md
---

# How Copilot understands your workspace

> Source: https://code.visualstudio.com/docs/agents/reference/workspace-context.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use How Copilot understands your workspace: What happens if my workspace is not semantically indexed?.

## What happens if my workspace is not semantically indexed?

If an index is still building or unavailable because of policy or workspace settings, agents can still search your code with text search, grep, file search, and language intelligence. These tools don't require a semantic index. You can also reference important files explicitly to help the agent find relevant code.

## Why do I see 'External ingest is disabled'?

This message means that external ingest is blocked by your account's policy or disabled for the workspace. Open the Copilot status dashboard from the VS Code Status Bar and check Codebase Semantic Index for the full message.

| Message | What to do |
|---------|------------|
| 'External ingest is disabled by your organization's policy' | Ask your organization or enterprise owner to set the Semantic indexing for non-GitHub repositories policy to Enabled. For GitHub Copilot Business and Enterprise, leaving the policy Unconfigured keeps the feature unavailable. |
| 'External ingest is disabled in this workspace' | Select Enable external ingest? in the status dashboard, if offered. Alternatively, open [workspace settings](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md) and enable setting(github.copilot.chat.workspace.codeSearchExternalIngest.enabled). |

For administrator steps, see GitHub Docs on [managing organization policies](https://docs.github.com/copilot/how-tos/administer-copilot/manage-for-organization/manage-policies) and [managing enterprise policies](https://docs.github.com/copilot/how-tos/administer-copilot/manage-for-enterprise/manage-enterprise-policies). Workspace settings and rebuilding the index cannot override these policies.

External ingest is available on github.com, but not on GHE.com or GitHub Enterprise Server. See [semantic indexing for non-GitHub repositories](https://docs.github.com/copilot/concepts/prompting-and-context/repository-indexing#semantic-indexing-for-non-github-repositories).

An existing repository index can remain available when external ingest is disabled, but semantic search results might be incomplete or out of date for local changes and files outside that index. If no usable index is available, use the search tools that don't require an index or reference files explicitly.
