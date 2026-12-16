---
title: "Recall: Projects, branches, and worktrees"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/recall.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Recall: Projects, branches, and worktrees."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-recall.md
---

# Recall

> Source: https://www.agent-memory.dev/docs/recall.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Recall: Projects, branches, and worktrees.

## Projects, branches, and worktrees

The branch helpers map a Git worktree's working directory to the main repository root through Git's common directory. mem::detect-worktree, mem::list-worktrees, and mem::branch-sessions expose that relationship; their REST forms are branch/detect, branch/worktrees, and branch/sessions. Outside Git, the working directory acts as the project root.

Application-supplied project identifiers must still match on save and recall. See [Keep project context](by-subject/agentmemory-site/docs/agentmemory-site-docs-guides-project-context.md) for scoping and access boundaries.
