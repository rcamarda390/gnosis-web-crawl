---
title: "Tutorial: Fix an API bug with an agent: Reproduce the bug"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/fix-a-bug-with-agents.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Tutorial: Fix an API bug with an agent: Reproduce the bug."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-fix-a-bug-with-agents.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-fix-a-bug-with-agents-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-fix-a-bug-with-agents-4.md
---

# Tutorial: Fix an API bug with an agent

> Source: https://code.visualstudio.com/docs/agents/guides/fix-a-bug-with-agents.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tutorial: Fix an API bug with an agent: Reproduce the bug.

## Reproduce the bug

The bug report says:

> Some issues disappear when paging through results. GET /issues returns issues 1-10, but GET /issues?page=2 returns issues 21-30. Page two should return issues 11-20. Omitting page should behave the same as requesting page=1.

Verify the report before asking the agent to change the code.

1. Open the terminal (kb(workbench.action.terminal.toggleTerminal)) and start the API:

    ```bash
    node issues-api.js serve
    ```

1. Open another terminal and request the default page:

    ```bash
    node -e "fetch('http://localhost:3000/issues').then(r => r.json()).then(d => console.log(JSON.stringify(d.issues.map(i => i.id))))"
    ```

    The response contains the expected IDs:

    ```text
    [1,2,3,4,5,6,7,8,9,10]
    ```

1. Request page two:

    ```bash
    node -e "fetch('http://localhost:3000/issues?page=2').then(r => r.json()).then(d => console.log(JSON.stringify(d.issues.map(i => i.id))))"
    ```

    The response confirms the reported gap:

    ```text
    [21,22,23,24,25,26,27,28,29,30]
    ```

1. In the terminal that runs the API, press kbstyle(Ctrl+C) to stop it.

You now have a reproducible symptom and an expected result. Providing both helps the agent investigate the actual defect instead of guessing what "pagination is broken" means.

## Ask the agent to investigate

Start with investigation instead of immediately asking for a fix. This gives you a chance to review the agent's understanding before it edits the project.

1. Open the Chat view (kb(workbench.action.chat.open)), start a new chat, and select Copilot as the Session Target and Agent from the agent picker.

1. Enter the following prompt:

    ```prompt
    Investigate this pagination bug. Do not edit files yet.

    GET /issues returns IDs 1-10, but GET /issues?page=2 returns
    IDs 21-30. The API uses one-based page numbers, so page 2
    should return IDs 11-20. Omitting page should match page=1.

    Run the existing tests, trace the request through the relevant
    code, explain the cause with file references, and propose a
    regression test.
    ```

1. Review the explanation before continuing. A convincing diagnosis should:

    * Account for both observed responses.
    * Connect the API's one-based page numbers to the zero-based array offset.
    * Identify why the existing tests pass despite the defect.
    * Avoid proposing unrelated changes to the response format or sample data.

If the explanation doesn't account for the observed IDs, provide the command output and ask the agent to investigate further.

## Add a failing regression test

A regression test proves that the test suite can detect the reported bug. It also gives the agent a concrete success condition for the fix.

1. Ask the agent to add the test without changing the API implementation:

    ```prompt
    Add regression coverage in the existing test block, but do not
    change getIssues or other production code yet.

    Verify that:
    - /issues?page=1 returns the same issue IDs as /issues
    - /issues?page=2 returns IDs 11-20

    Run the tests and confirm that the new coverage fails because the
    returned IDs are wrong, not because of a test setup error.
    ```

1. Inspect the changed test code and the test output. The new assertions should fail with different expected and actual issue IDs. A test that only checks the HTTP status doesn't reproduce the reported problem.

If the agent also changes the implementation, [restore the previous checkpoint](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md) and repeat the request with a narrower scope.
