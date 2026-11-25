---
title: "Explore a codebase with an agent: 3. Trace one path through the application"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/explore-a-codebase.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Explore a codebase with an agent: 3. Trace one path through the application."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-explore-a-codebase.md
---

# Explore a codebase with an agent

> Source: https://code.visualstudio.com/docs/agents/guides/explore-a-codebase.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Explore a codebase with an agent: 3. Trace one path through the application.

## 3. Trace one path through the application

Follow a concrete input from entry point to result. Replace the example values with a request that your application supports:

```prompt
Trace GET /issues?page=2 through the files you identified. Show where
the page parameter is parsed and validated, how records are selected,
and how the response is constructed.

For each step, cite the relevant symbol and explain the input and
output. Include error paths and any database or external-service
boundary. If a dependency's implementation is unavailable, identify
what you cannot verify. Do not edit files or execute project code.
```

Check the connections, not only the individual functions. Verify that callers pass the values described, that the return value reaches the response, and that error handling follows the path the agent claims.

Ask focused follow-ups when the explanation skips a step:

```prompt
You identified the pagination helper, but have not shown how the route
calls it. Find that call site and verify which default page value it
receives. If you cannot find a connection, revise the explanation.
```

## 4. Check the explanation against tests

Tests can provide examples of intended behavior and reveal cases that the implementation summary missed:

```prompt
Find tests for the request path we traced. List the inputs and expected
results they check, with source references. Identify boundary cases
that are not covered. Do not claim that the tests pass unless they
have been run in this environment.
```

Compare the assertions with the explanation and project documentation. A test name alone isn't evidence that the test checks the behavior.

If you need runtime confirmation, first review the project's setup instructions and proposed test command. Only run code from a repository you trust, using appropriate local test resources. Record the actual result and any environment limitations. Don't treat an unavailable service or an unexecuted test as a passing check.

## 5. Record what you verified

Ask for a concise summary you can use when planning your first change:

```prompt
Summarize what we verified about this behavior. Include the entry point,
the implementation path, relevant tests and commands, and unresolved
questions. Link each important claim to its source. Distinguish tests
we inspected from tests we ran. Do not create or edit files.
```

Review the summary yourself. You should be able to locate the implementation, explain one successful and one error or boundary path, and identify how you would validate a change. If an important connection remains uncertain, resolve it with a maintainer or further investigation before editing.

Keep the verified summary with your task. Promote stable project knowledge to shared documentation only after review, rather than saving an unchecked agent-generated architecture description.

## Next steps

* [Add a feature to an existing project](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-add-a-feature.md).
* [Refactor code without changing behavior](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-refactor-safely.md).
