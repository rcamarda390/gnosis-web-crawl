---
title: "Use memory with agents in VS Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/memory.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use memory with agents in VS Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-memory-2.md
---

# Use memory with agents in VS Code

> Source: https://code.visualstudio.com/docs/agents/run/memory.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use memory with agents in VS Code.

Memory helps agents reuse coding preferences and repository knowledge without asking you to repeat them in every conversation. The memory system depends on your [agent harness](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md):

* Copilot harness: Use Copilot Memory to store repository facts and user preferences in the cloud. An Experimental local-storage option stores repository facts in the working tree instead.

* Local harness feature(local-harness): Use memory files for persistent notes and temporary session context.

For background on how memory fits into the agent architecture, see [Agents concepts](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agents.md).

This article shows how to set up cloud-backed memory, choose repository-local storage, review or delete stored information, and manage Local harness feature(local-harness) memory files.

<div class="docs-action" data-show-in-doc="false" data-show-in-sidebar="true" title="Try memory in action">
Launch a chat prompt that asks the agent to remember a coding preference.

* [Open in VS Code](vscode://GitHub.Copilot-Chat/chat?agent=agent%26prompt=Remember%20that%20I%20prefer%20arrow%20functions%20over%20function%20declarations%20in%20JavaScript.)

</div>

## Copilot Memory

Sessions that use the Copilot harness locally can use Copilot Memory, the same cloud memory service used by Copilot CLI, Copilot cloud agent, and code review. Memories captured by one supported feature can inform another, although supported scopes vary. For example, code review uses repository facts, not user preferences.

## Set up cloud-backed memory

Copilot Memory is on by default in VS Code. To use it:

1. [Sign in to GitHub Copilot](by-subject/vscode-docs/docs/vscode-docs-docs-setup-copilot.md) with your GitHub account.

1. In your [personal Copilot settings on GitHub](https://github.com/settings/copilot/features), check that Copilot Memory is Enabled. If your plan is managed by an organization or enterprise, its policies must permit memory.

1. Check that setting(chat.copilot.memory.enabled) is on in VS Code Settings. If you previously turned it off, it stays off until you turn it on.

1. Create or resume a local Copilot session in the Chat view or Agents window. The setting applies to sessions created or resumed after it changes.

The VS Code editor preview-features policy doesn't control cloud memory.

Repository memories require a GitHub-hosted repository. User preferences are tied to your signed-in GitHub account and can apply across repositories.

If the setting is on but memory isn't available, check your GitHub account settings and organization policies. Contact your administrator if a required feature is unavailable or locked. For account eligibility and default billing-entity requirements when you have multiple licenses, see [Managing Copilot Memory for your personal account](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/copilot-memory/manage-for-yourself).

## Choose what to remember

Cloud-backed memory has two scopes:

| Scope | What it stores | Where it applies |
|---|---|---|
| Repository | Durable codebase facts and conventions, supported by citations to the code. | Shared with people who have access to the repository and Copilot Memory. Used only for that repository. |
| User | Coding and workflow preferences that apply across repositories. | Used in your own supported Copilot interactions, not other contributors' interactions. |

Storing repository facts requires write access to the repository and memory enabled for your account. On organization- or enterprise-managed plans, administrators can also review and delete user preferences. See [Managing Copilot Memory for an organization or enterprise](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/copilot-memory/manage-as-administrator).

> [!CAUTION]
> Don't store credentials, secrets, or sensitive personal information in memory. Repository facts are shared, not private notes. Keep reviewed team requirements in source-controlled project documentation or [custom instructions](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-instructions.md).
