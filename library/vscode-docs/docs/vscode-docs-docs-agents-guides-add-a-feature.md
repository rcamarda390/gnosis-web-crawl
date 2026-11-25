---
title: "Add a feature to an existing project"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/add-a-feature.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Add a feature to an existing project."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-add-a-feature-2.md
---

# Add a feature to an existing project

> Source: https://code.visualstudio.com/docs/agents/guides/add-a-feature.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Add a feature to an existing project.

Adding a feature means more than generating new code. The change needs to fit the project's structure, preserve existing behavior, and have evidence that it works.

In this guide, you use an agent to research a small feature in your own repository, review its plan, implement the change, and prepare the verified result for a pull request. You don't need to create custom agents or instructions first.

The example adds an optional title filter to a paginated issues API. Adapt the prompts and acceptance criteria to a feature in your project. No particular framework or sample project is required.

For a practice project, complete [Fix an API bug with an agent](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-fix-a-bug-with-agents.md) first, then continue with its pagination-bug repository and issues-api.js file. Finish and commit the pagination fix before adding the filter, rather than using the buggy starting version.

## Prerequisites

* [Set up GitHub Copilot](by-subject/vscode-docs/docs/vscode-docs-docs-setup-copilot.md).
* Open a trusted repository with a working development environment and existing tests.
* Choose a small feature with an observable result. If you're unfamiliar with the implementation, [explore the codebase](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-explore-a-codebase.md) first.
* Preserve unrelated work and create a [development branch](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-branches-worktrees.md) using your team's normal workflow.

For this guide, work in the current folder on that branch. Review the [recommended security baseline](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-security.md) before letting an agent work in an existing project.

## 1. Define the feature

Describe what should change, what must stay the same, and how you will check the result. Avoid requests such as "add search" that leave important behavior for the agent to invent.

For the example API, the feature brief is:

| Requirement | Expected behavior |
|---|---|
| Optional filter | GET /issues?q=<text> returns issues whose titles contain the text, ignoring case. |
| Empty filter | A missing, empty, or whitespace-only q preserves the unfiltered result. Leading and trailing whitespace is trimmed. |
| Pagination | Filtering happens before pagination. The existing total field counts all matching issues, not only the current page. |
| No matches | Return the existing response shape with an empty issues list and total equal to zero. |
| Compatibility | Keep the existing ordering, page numbering, page size, validation, and response fields. |
| Scope | Reuse the current API and test framework. Don't add a UI, dependencies, or a new search service. |

Check that these assumptions match your API before using the prompts. For example, if your API doesn't expose a total field, decide how clients should determine the result count rather than adding a field unintentionally.

## 2. Establish the baseline

1. Open the [Chat view](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-chat-view.md) and start a new chat.
1. Select Copilot from the Session Target UI control and select the Agent role. Keep Manual permissions selected.
1. Ask the agent to inspect the implementation and testing conventions without editing:

    ```prompt
    Find the issues-list endpoint, its pagination logic, and related
    tests. Identify an existing optional query parameter to use as a
    pattern, if one exists. Report the relevant files and commands for
    running the targeted tests and related suite.
    Do not edit files, install dependencies, or run commands yet.
    ```

1. Review the identified files and commands. Ask the agent to run the existing tests for the affected area, and inspect the actual output.

    If you're continuing from the bug tutorial, run node issues-api.js test in the pagination-bug folder. Keep the pagination regression tests as part of the baseline.

Resolve failures that prevent you from validating the feature before you continue. Record unrelated baseline failures separately so that they aren't confused with regressions from the change.
