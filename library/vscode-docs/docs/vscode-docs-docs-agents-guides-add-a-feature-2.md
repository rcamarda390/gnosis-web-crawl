---
title: "Add a feature to an existing project: 3. Review a plan before editing"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/add-a-feature.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Add a feature to an existing project: 3. Review a plan before editing."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-add-a-feature.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-add-a-feature-3.md
---

# Add a feature to an existing project

> Source: https://code.visualstudio.com/docs/agents/guides/add-a-feature.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Add a feature to an existing project: 3. Review a plan before editing.

## 3. Review a plan before editing

Provide the agreed feature brief and ask for a plan:

```prompt
Plan the optional title filter described in the feature brief.
Identify the implementation and test files to change, existing helpers
to reuse, and any API documentation that needs updating.

Include tests for missing, empty, and whitespace-only filters, trimmed
input, mixed-case matches, no matches, and filtering before pagination.
Preserve the existing response shape, ordering, and pagination behavior.

Identify unresolved decisions and compatibility risks. Do not edit files.
Wait for my approval before implementing.
```

You can also use the dedicated [planning workflow](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-planning.md) to create and refine the plan. An instruction to wait for approval doesn't change the session's tool permissions.

Review whether the plan follows the code you inspected. It should name actual files, account for existing clients, and explain how tests demonstrate the acceptance criteria. Resolve ambiguities before approving it.

For example, check that pagination tests use enough matching records to span multiple pages. A test with only one matching record might not detect filtering that happens after pagination.

## 4. Implement the approved change

Ask the agent to implement only the agreed scope:

```prompt
Implement the approved plan using this project's existing patterns.
Add tests for the agreed acceptance criteria and update the API
documentation. Do not add dependencies or refactor unrelated code.

Run the targeted tests, then the related suite. Report the commands,
pass and fail counts, and any checks that were skipped or could not run.
If the plan needs to change, explain why and wait for my decision.
```

Review tool requests and the changing files as the agent works. If it discovers a shared dependency or proposes a broader API change, revisit the plan rather than letting the scope expand implicitly.

If the agent changes unrelated behavior, send a focused correction. For repeated failures or unwanted changes, use the [agent recovery guide](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-get-agent-back-on-track.md).

## 5. Verify the feature and existing behavior

A completion message isn't evidence that the feature works. Inspect the tests and their output, then exercise the behavior yourself.

For the example API:

1. Use known test data with mixed-case titles, nonmatching titles, and enough matches for more than one page.
1. Compare a request without q with the baseline. Existing clients should receive the same behavior.
1. Check empty, whitespace-only, and padded filter values against the agreed rules.
1. Request each page of the filtered results. Verify the expected issue IDs, ordering, total count, and absence of gaps or duplicates.
1. Check a filter with no matches and confirm the response shape is unchanged.
1. Repeat the existing invalid-page checks to confirm that the feature didn't weaken validation.

Run the project's required build, type check, or lint checks as appropriate. If a check can't run, record the reason and arrange verification in the required environment before treating the feature as complete.

When a test fails, compare the result with the feature brief before changing either the test or implementation. Don't accept weakened assertions or skipped tests merely to obtain a passing result.
