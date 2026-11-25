---
title: "Tutorial: Fix an API bug with an agent: Apply the workflow to your own project"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/fix-a-bug-with-agents.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Tutorial: Fix an API bug with an agent: Apply the workflow to your own project."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-fix-a-bug-with-agents.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-fix-a-bug-with-agents-4.md
---

# Tutorial: Fix an API bug with an agent

> Source: https://code.visualstudio.com/docs/agents/guides/fix-a-bug-with-agents.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tutorial: Fix an API bug with an agent: Apply the workflow to your own project.

## Apply the workflow to your own project

Use the same checkpoints with your existing codebase:

1. Save your existing work and run the relevant tests as a baseline. Identify the project's test command and conventions before asking the agent to add tests.
1. Provide the smallest reproduction you have: the command or action, relevant input, actual result, and expected behavior. Attach failure output and relevant source or test files as [chat context](by-subject/vscode-docs/docs/vscode-docs-docs-chat-chat-overview.md).
1. Ask the agent to investigate without editing files. If the symptom depends on runtime state, use the [debugger](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md) to inspect the failing path and share relevant stack traces or variable values.
1. Add a regression test using the existing framework. Confirm that it fails because of the reported behavior before changing implementation code.
1. Request a focused fix, run the targeted tests and related suite, and repeat the original reproduction. Review the diff before committing.

Use this prompt to start the investigation. Replace the placeholders with your reproduction and the evidence you collected. Remove credentials and other sensitive values from any output you share.

```prompt
Investigate this bug in the attached code. Do not edit files yet.

Reproduction: <command or minimal steps, including relevant input>
Expected result: <the behavior required by the contract>
Actual result: <observed output or error>
Debugger findings: <relevant stack trace or variable values, if available>
Test setup: <framework, runtime or interpreter, and working directory>
Test command: <the project's command for the relevant tests>

Run the reproduction and relevant existing tests if the environment is
available. Explain the cause with file references and propose a regression
test that fails on the reported behavior. Identify anything you couldn't
verify, and stop for review before changing code.
```

## Apply the workflow to your own project (cont. 1)

If you can't reproduce the issue or the expected behavior is unclear, resolve that uncertainty before asking the agent to implement a fix.

## Next steps

* Continue with the fixed API and [add an optional title filter](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-add-a-feature.md). Use the same repository to practice planning and testing a feature while preserving the pagination behavior you verified.
* Explore more ways to [add and validate tests with AI](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-test-code-with-ai.md).
* Review how to [inspect, revise, and revert agent changes](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md).
