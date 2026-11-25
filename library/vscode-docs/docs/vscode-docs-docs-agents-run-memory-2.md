---
title: "Use memory with agents in VS Code: Store, recall, and correct memories"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/memory.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use memory with agents in VS Code: Store, recall, and correct memories."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-memory.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-memory-3.md
---

# Use memory with agents in VS Code

> Source: https://code.visualstudio.com/docs/agents/run/memory.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use memory with agents in VS Code: Store, recall, and correct memories.

## Store, recall, and correct memories

Ask the agent to remember a durable convention or preference. State the scope when it matters:

```prompt
Find how this repository verifies changes, and remember the command for this repository.
```

```prompt
Across all my repositories, remember that I prefer concise commit message subjects.
```

The agent recalls relevant repository facts and user preferences when a session starts. It uses Store Memory to save new information. When it verifies an existing memory, it can upvote it instead of storing a duplicate. It can downvote an outdated memory and store a corrected replacement.

If a remembered convention is wrong, point the agent to the current code and ask it to correct the memory. Use persistent memory for durable information, not temporary task status.

## Review and delete cloud memories

Review stored information on GitHub:

* User preferences: Open your [personal memory settings](https://github.com/settings/copilot/memory) to view and delete preferences.
* Repository facts: With repository administration access, open the repository's Settings > Copilot > Memory. Deleting a repository fact removes it for everyone who uses memory in that repository.

Asking the agent to forget a cloud memory downvotes it rather than permanently deleting it. To permanently delete it, use the GitHub settings above. The local memory-file commands below don't delete cloud memories.

Facts and preferences that go unused are automatically deleted after 28 days. Successful validation and use can reset that timer. Learn more about [memory retention and validation](https://docs.github.com/en/copilot/concepts/prompting-and-context/copilot-memory#retention-and-validation).

To stop using cloud memory in newly created or resumed VS Code sessions, turn off setting(chat.copilot.memory.enabled). Your personal memory setting on GitHub controls its use across supported Copilot features. To remove stored information, delete it on GitHub.

## Store Copilot Memory in the repository (Experimental)

For Copilot harness sessions running on your machine, you can store repository memories in .github/copilot-memories.jsonl instead of the cloud memory service. This option requires a GitHub-hosted repository and doesn't support user-scoped memories.

1. Turn on setting(chat.copilot.memory.enabled).
1. Turn on setting(chat.copilot.memory.local.enabled). It is off by default. Changing it restarts the Copilot runtime after active turns finish.
1. Create or resume a Copilot harness session in the repository.

This store is separate from the Local harness memory files feature(local-harness). It doesn't reuse those files. Manage the repository-local file directly rather than through the cloud memory settings on GitHub.

> [!CAUTION]
> Your cloud-memory settings and organization policies on GitHub don't apply to repository-local storage. The file is part of the working tree and can be included in commits, including commits made by the agent or the Agents window. Review its contents before committing or sharing it. Don't store credentials, secrets, or sensitive personal information.

<a name="memory-tool"></a>

## Local memory files

feature(local-harness)

The Local harness has a separate file-based memory tool that saves and recalls notes as the agent works. You can also explicitly ask the agent to remember something. By default, user, repository, and session memory are stored locally on your machine.

The following sections describe local memory files. If repository memory is backed by GitHub instead, manage those repository facts on GitHub, not with the local file-management commands.
