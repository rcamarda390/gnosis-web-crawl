---
title: "Custom instructions reference: Instructions file fields"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Custom instructions reference: Instructions file fields."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-instructions-reference.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-instructions-reference-3.md
---

# Custom instructions reference

> Source: https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Custom instructions reference: Instructions file fields.

## Instructions file fields

An *.instructions.md file contains an optional YAML header between --- delimiters, followed by Markdown instructions:

```markdown
---
name: 'Python tests'
description: 'Use when creating or updating Python tests.'
applyTo: 'tests/**/*.py'
---
Reuse fixtures from `tests/conftest.py`.
Run `python -m pytest <test-file>` after changing a test.
```

These fields describe the instruction format recognized by the editor. Activation depends on the harness.

| Field | Type | Required | Meaning |
|-------|------|----------|---------|
| name | String | No | Display name in the UI. Defaults to the file name. |
| description | String | No | Describes the relevant task. In Local sessions, the agent can use it to decide whether to load the file on demand. |
| applyTo | String | No | One or more comma-separated glob patterns for matching files. Use ** for all files. There is no default pattern. |

For Local sessions, omitting both description and applyTo leaves the file available for manual attachment rather than automatic activation. A description is not an additional condition that must match before applyTo takes effect.

Files shared with other Copilot features can also use feature-specific fields such as excludeAgent. Check [GitHub's instruction support reference](https://docs.github.com/en/copilot/reference/custom-instructions-support) and [repository instruction configuration](https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/customize-copilot/configure-custom-instructions/add-repository-instructions-in-your-ide) rather than assuming these fields switch the VS Code harness.

## Claude rules fields

Markdown rules in .claude/rules use paths instead of applyTo:

```markdown
---
paths:
  - 'tests/**/*.py'
---
Reuse fixtures from `tests/conftest.py`.
```

paths is an array of glob patterns. Omitting it makes the rule apply generally rather than restricting it to particular paths. Local also reads this format. See [Claude rules](https://code.claude.com/docs/en/memory) for native harness behavior.

## Discovery and activation

Discovery means a harness or the editor finds an instructions file. Inclusion means its contents become part of a request. Neither guarantees that the model follows every rule.

## File patterns

For repository instruction files, patterns are relative to the workspace or project root, not the directory containing the instructions file. Use / path separators across operating systems.

| Pattern | Matches | Does not match |
|---------|---------|----------------|
| *.py | app.py at the root | src/app.py |
| src/*.py | src/app.py | src/api/routes.py |
| src//*.py | src/app.py, src/api/routes.py | tests/test_app.py |
| tests//*.py | tests/test_app.py, tests/unit/test_app.py | src/app.py |
| /*.ts, /*.tsx | TypeScript and TSX files at any depth | JavaScript files |
| ** | All files | No files excluded by the pattern |

In Copilot sessions, applyTo targets files the agent works with. In Local, matching file context can attach instructions automatically when setting(chat.includeApplyingInstructions) is on. Local can also offer instructions for on-demand loading based on their description. Don't use a description as a substitute for a pattern when you need file-scoped guidance.
