---
title: "Custom instructions reference: Nested project instructions"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Custom instructions reference: Nested project instructions."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-instructions-reference.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-instructions-reference-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-instructions-reference-4.md
---

# Custom instructions reference

> Source: https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Custom instructions reference: Nested project instructions.

## Nested project instructions

| Harness | Nested-file behavior |
|---------|----------------------|
| Copilot | Discovers AGENTS.md at the repository root, working directory, intermediate directories, and along paths to files it works with. Applicable instructions are combined. |
| OpenAI Codex | Builds an instruction chain from the project root to the session's working directory. To use instructions in a subfolder, start the session with that subfolder as its working directory. |
| Local feature(local-harness) | Workspace-root AGENTS.md is included when setting(chat.useAgentsMdFile) is on. Nested files require both that setting and setting(chat.useNestedAgentsMdFiles). |

feature(nested-agents-md-files)

Local nested-file discovery is experimental and off by default. When enabled, it lists nested files and their folder locations so the agent can load relevant instructions on demand. These Local settings don't change Copilot or Codex discovery.

For Claude's directory-based loading, see [Claude instruction discovery](https://code.claude.com/docs/en/memory#how-claude-md-files-load).

## Reference other files

Markdown links let instructions point to supporting files and URLs. Relative file links resolve from the instructions file. Linking to a document is not a guarantee that its contents are included in every request.

In Local, setting(chat.includeReferencedInstructions) controls automatic inclusion of referenced instructions and is off by default. Other harnesses use their native inclusion mechanisms. See [Copilot file references](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions#referencing-other-files) and [Claude instructions](https://code.claude.com/docs/en/memory).

Keep essential rules in the instructions themselves. For a task that depends on a supporting document, attach that document or explicitly ask the agent to read it, and verify the resulting request or tool activity.

## Manual attachment

Sessions that support instruction attachments offer Add Context > Instructions in the chat input. If that option isn't available, attach the Markdown file as ordinary file context and ask the agent to follow it for the current task. See [attach instructions to one request](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-instructions.md).

## Combine instruction sources

There is no precedence rule that applies across all harnesses.

* Copilot combines applicable user and repository instructions without a general precedence order between instruction files.
* Local can include multiple applicable instruction files. Avoid contradictory rules rather than relying on their order.
* Codex combines project instructions from the root toward the working directory, with more specific guidance later in the chain. Its native configuration also supports override files.
* Claude uses its own loading rules for user, project, and directory guidance.

For details, use the native documentation linked in supported formats. To resolve conflicting rules, change their sources and [repeat a representative task](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-instructions.md).

## Organization instructions

Organization instructions are managed on GitHub rather than in a repository file. Their availability depends on the client and feature, so don't assume that signing in makes them available to every harness.

Local has an organization instruction provider controlled by setting(github.copilot.chat.organizationInstructions.enabled), which is on by default. Verify discovery for your account and session in the Agent Customizations editor.

For organization configuration and supported GitHub experiences, see [organization custom instructions](https://docs.github.com/en/copilot/concepts/prompting-and-context/custom-instructions#about-organization-custom-instructions). Keep applicable organization and project guidance consistent.
