---
title: "Use custom instructions in VS Code: Apply instructions to specific files or tasks (cont. 2)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/custom-instructions.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use custom instructions in VS Code: Apply instructions to specific files or tasks (cont. 2)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-instructions.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-instructions-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-instructions-5.md
---

# Use custom instructions in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/custom-instructions.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use custom instructions in VS Code: Apply instructions to specific files or tasks (cont. 2).

## Apply instructions to specific files or tasks (cont. 2)

Start a new Codex session with tests as its working directory. Codex loads instructions along the path from the repository root to that directory. Opening a test file in the editor doesn't change the session's working directory.

If you prefer to create the file directly, save the example as tests/AGENTS.md.

{% /tab %}
{% /tabs %}

After creating the file:

1. Save it and start a new chat with the same harness.
1. Ask the agent to add or update a test in the matching directory.
1. Verify inclusion and behavior. Check that the test follows the naming and fixture conventions and that the agent runs the test command.

For additional patterns and nested-file behavior, see [instruction activation](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-instructions-reference.md).

## Attach instructions to one request

For a one-time requirement, put the guidance in your prompt rather than creating a shared rule.

To reuse an existing instructions file for one request, select Add Context (+ icon) in the chat input and select the file before sending the request.

## Write effective instructions

Write rules that help the agent make project-specific decisions, rather than describing everything in the repository.

| Instead of | Write |
|------------|-------|
| Write good tests. | Reuse fixtures from tests/conftest.py and run python -m pytest <test-file> after changing a test. |
| Follow the architecture. | Keep database access in src/repositories so HTTP handlers remain independently testable. |
| Follow our style. | Use the existing error type in src/errors.ts rather than returning an error string. |

* Keep rules concise. Use a short statement for each requirement and explain non-obvious constraints.
* Prefer actionable details. Name the command, directory, library, or existing example the agent should use.
* Avoid unnecessary context. Don't duplicate rules enforced by formatters or linters. Move specialized guidance out of the project-wide file.
* Maintain instructions with the code. Review changes through source control and update rules when commands, architecture, or dependencies change.
* Reference supporting documentation carefully. Use Markdown links with relative paths and / separators. A link doesn't guarantee that the document's contents reach the model. Check [referenced-file behavior](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-instructions-reference.md).

### Resolve conflicting instructions

Keep shared requirements consistent across personal, repository, and organization guidance. Don't rely on a universal precedence order: [combination rules differ by harness](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-instructions-reference.md).

If a personal instruction requests one library and the repository requires another, remove or narrow the conflicting personal rule. Don't add another rule to compensate. Repeat the same representative task in a new chat after resolving the conflict.

## Manage project and personal instructions

Return to Instructions in the Agent Customizations editor to find and edit existing instructions. To add personal instructions, select + next to User. Follow the prompts for a name and storage location supported by your harness, save the file, and verify it in a new chat with that harness.

Use user scope for personal preferences across projects. Don't put your individual response preferences in a shared project file unless your team wants them too. For locations and synchronization limits, see [user instructions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-instructions-reference.md).

You can also distribute instructions as rule components in an [agent plugin](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins.md), alongside related agents, skills, or tools. Support depends on the selected harness and plugin format. Check [plugin compatibility](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins.md) before sharing the bundle across clients.

<a name="sync-local-agent-instructions-across-devices"></a>
