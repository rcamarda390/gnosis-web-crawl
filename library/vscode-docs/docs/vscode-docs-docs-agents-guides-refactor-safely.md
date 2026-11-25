---
title: "Refactor code without changing behavior"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/refactor-safely.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Refactor code without changing behavior."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-refactor-safely-2.md
---

# Refactor code without changing behavior

> Source: https://code.visualstudio.com/docs/agents/guides/refactor-safely.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Refactor code without changing behavior.

A refactor changes how code is organized without changing what it does. An agent can help find repeated logic, propose a smaller structure, and update callers, but a cleaner-looking diff doesn't prove that the behavior is preserved.

In this guide, you define a bounded refactor in your own repository, establish regression coverage, make the change in reviewable steps, and verify that existing callers still work. The example extracts repeated query validation into a shared helper.

For a symbol rename or a supported method extraction, prefer the editor's [language-aware refactoring actions](by-subject/vscode-docs/docs/vscode-docs-docs-editing-refactoring.md). Use an agent when the task also needs investigation, design decisions, or coordinated edits that those actions don't cover.

## Prerequisites

* [Set up GitHub Copilot](by-subject/vscode-docs/docs/vscode-docs-docs-setup-copilot.md).
* Open a trusted repository with a working development environment.
* Identify a small area to improve and a concrete goal, such as removing duplicate validation while preserving API responses.
* Preserve unrelated work and create a [development branch](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-branches-worktrees.md) for the refactor.

Work in the current folder on that branch. If the existing behavior is unclear, [trace it through the codebase](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-explore-a-codebase.md) before changing its structure.

## 1. Define what must stay the same

Record the behavior that callers depend on:

* Accepted inputs, defaults, and validation boundaries.
* Return values, response shapes, and ordering.
* Error types, status codes, and messages where they are part of the contract.
* Side effects, such as state changes or external calls.
* Public names and interfaces that other code consumes.

For the example, the goal is to extract repeated pagination validation into a helper without changing page defaults, accepted values, error responses, or the order of validation. Exclude new API behavior and unrelated cleanup.

1. Open the [Chat view](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-chat-view.md) and start a new chat.
1. Select Copilot from the Session Target UI control and select the Agent role. Keep Manual permissions selected.
1. Ask the agent to investigate the proposed refactor. Replace the placeholder with the relevant files or symbols:

    ```prompt
    Investigate the repeated pagination validation in <files-or-symbols>.
    Compare the implementations and identify all known callers.
    Report differences in defaults, accepted inputs, error behavior,
    and side effects before proposing a shared helper.

    Cite the relevant code and tests. Identify callers or behavior you
    cannot verify. Do not edit files or run project code.
    ```

Review differences before deciding to consolidate the code. Similar-looking functions might intentionally have different contracts. Don't make them behave identically merely to remove duplication.

## 2. Establish regression coverage

Ask the agent to identify the existing test commands and run the relevant tests after you review the commands. Record their results before any implementation changes.

If the behavior isn't sufficiently covered, [add tests for the existing code](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-test-code-with-ai.md) first:

```prompt
Add regression tests for the behavior we agreed to preserve.
Cover defaults, valid values, boundary and invalid inputs, and the
observable results for each affected caller.

Use the existing test framework. Keep implementation code unchanged
and expected results explicit. Run the new tests and the related
existing tests, then report their actual results.
```

Review the assertions against requirements and documented behavior, not only against the current implementation. If you discover a likely bug, decide whether to fix it as a separate change. Don't silently turn a refactor into a behavior change or encode a known defect as the intended contract.

Review the test-only diff separately from the implementation refactor. Preserve this verified baseline in Git so you can compare or recover the changes later.
