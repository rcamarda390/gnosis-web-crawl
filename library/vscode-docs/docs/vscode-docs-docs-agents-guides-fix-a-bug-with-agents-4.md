---
title: "Tutorial: Fix an API bug with an agent: Implement and test the fix"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/fix-a-bug-with-agents.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Tutorial: Fix an API bug with an agent: Implement and test the fix."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-fix-a-bug-with-agents.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-fix-a-bug-with-agents-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-fix-a-bug-with-agents-5.md
---

# Tutorial: Fix an API bug with an agent

> Source: https://code.visualstudio.com/docs/agents/guides/fix-a-bug-with-agents.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tutorial: Fix an API bug with an agent: Implement and test the fix.

## Implement and test the fix

After the failing test establishes the expected behavior, ask the agent to correct the implementation.

1. Enter the following prompt:

    ```prompt
    Fix the root cause of the pagination bug with the smallest
    production-code change. Keep the public API one-based, preserve
    the existing response shape and validation, and do not add
    dependencies. Run the complete test suite after the change.
    ```

1. Confirm that the regression coverage and the original tests pass.

1. Review how the implementation handles page numbers. A correct solution uses one-based values at the API boundary and converts them to a zero-based offset when slicing the array. Equivalent implementations are valid if they preserve the same API contract and pass the tests.

If a test still fails, give the agent the complete failure output and ask it to explain the remaining mismatch before making another change.

## Verify page boundaries

The regression test covers the reported case. Add adjacent and boundary cases so that the suite also detects gaps, duplicates, or a lost final page.

1. Ask the agent to extend the tests:

    ```prompt
    Add pagination boundary tests without changing the implementation:
    - Pages 1 through 5 together return IDs 1 through 35 in order,
      with no missing or duplicate IDs.
    - Page 4 returns IDs 31-35 and page 5 is empty.
    - Omitting page still matches page=1.
    - Page values 0, -1, and 1.5 still return status 400.

    Keep expected values independent of getIssues. Run the complete
    test suite and report the command and results.
    ```

1. Review the assertions and confirm that all tests pass.

1. Start the API again to verify the fixed behavior through HTTP:

    ```bash
    node issues-api.js serve
    ```

1. In another terminal, request all five pages:

    ```bash
    node -e "(async () => { for (const p of [1, 2, 3, 4, 5]) { const d = await fetch('http://localhost:3000/issues?page=' + p).then(r => r.json()); console.log('page ' + p + ': ' + JSON.stringify(d.issues.map(i => i.id))); } })()"
    ```

    Verify the following output:

    ```text
    page 1: [1,2,3,4,5,6,7,8,9,10]
    page 2: [11,12,13,14,15,16,17,18,19,20]
    page 3: [21,22,23,24,25,26,27,28,29,30]
    page 4: [31,32,33,34,35]
    page 5: []
    ```

    Together, the responses contain IDs 1-35 exactly once, the final partial page is preserved, and a page beyond the data is empty.

1. Stop the API by pressing kbstyle(Ctrl+C).

## Review the change

Before you commit an agent's work, inspect both the code and the evidence that supports it.

1. Open the Source Control view and select issues-api.js to inspect the diff.

1. Check that:

    * The regression test represents the documented API contract rather than the implementation details.
    * You observed the regression test fail before the fix and pass afterward.
    * The production change addresses the offset calculation without changing the response shape, validation, or sample data.
    * The agent didn't add dependencies or unrelated refactoring.
    * The complete test suite and manual boundary checks pass.

1. If the diff contains unrelated changes, ask the agent to remove only its unrelated edits and rerun the tests.

1. Commit the verified fix:

    ```bash
    git add issues-api.js
    git commit -m "Fix issue pagination"
    ```

You fixed a reproducible API defect by establishing the expected behavior before changing production code. This workflow gives you evidence for the diagnosis, protects the behavior with a regression test, and keeps the final change focused and reviewable.
