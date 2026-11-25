---
title: "Semantic code search"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo/semantic_code_search
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Semantic code search."
relates_to:
---

# Semantic code search

> Source: https://docs.gitlab.com/user/gitlab_duo/semantic_code_search · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-11-25 · Task: Use Semantic code search.

- Tier: Premium, Ultimate
- Add-on: GitLab Duo Core, Pro, or Enterprise
- Offering: GitLab.com, GitLab Self-Managed
- Status: Beta

- [Introduced](https://gitlab.com/groups/gitlab-org/-/work_items/16910) as a [beta](https://docs.gitlab.com/policy/development_stages_support.md#beta) in GitLab 18.7.
- [Added](https://gitlab.com/gitlab-org/gitlab/-/work_items/588259) to GitLab Duo Core in GitLab 18.8.
- [Added](https://gitlab.com/gitlab-org/gitlab/-/issues/590394) to GitLab Premium in GitLab 18.9.

> [!note]
> For administrator documentation, see [semantic code search administration](https://docs.gitlab.com/administration/semantic_code_search.md).

Use semantic code search to find relevant code snippets in your repository
based on meaning rather than keyword matching.

Semantic code search converts your codebase into vector embeddings stored in a vector database.
When you search, your query is converted into an embedding and compared against your code embeddings
to find semantically similar results.
This approach finds relevant code even when keywords do not match.

## Prerequisites

- On GitLab Self-Managed, have semantic code search turned on [for the instance](https://docs.gitlab.com/administration/semantic_code_search.md).
  On GitLab.com, semantic code search is turned on by default.
- Have beta and experimental features turned on:
  - On GitLab.com, [for the top-level group](by-subject/gitlab/user/gitlab-user-duo-agent-platform-turn-on-off.md).
  - On GitLab Self-Managed, [for the instance](by-subject/gitlab/user/gitlab-user-duo-agent-platform-turn-on-off.md).
- Have GitLab Duo turned on [for the project](by-subject/gitlab/user/gitlab-user-duo-agent-platform-turn-on-off.md).

## Use semantic code search

Semantic code search is available through multiple interfaces:

- REST API: Use the [GET /api/v4/projects/:id/search/semantic endpoint](https://docs.gitlab.com/api/search.md#semantic-search) to search your codebase programmatically.
- MCP server tool: Use the [semantic_code_search](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools.md) tool in agentic workflows.
- CLI: Use the [glab search semantic](https://docs.gitlab.com/cli/search/semantic/) command for command-line access.

## Ad-hoc initial indexing

When you first use semantic code search in a GitLab project:

- Your repository code is indexed and converted into vector embeddings.
- These embeddings are stored in your configured vector store.
- Updates are processed incrementally when code is pushed to the default branch.

Initial indexing can take time for large repositories.
