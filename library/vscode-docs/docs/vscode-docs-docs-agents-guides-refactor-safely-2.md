---
title: "Refactor code without changing behavior: 3. Choose a bounded plan"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/refactor-safely.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Refactor code without changing behavior: 3. Choose a bounded plan."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-refactor-safely.md
---

# Refactor code without changing behavior

> Source: https://code.visualstudio.com/docs/agents/guides/refactor-safely.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Refactor code without changing behavior: 3. Choose a bounded plan.

## 3. Choose a bounded plan

Ask for the smallest structure that achieves your goal:

```prompt
Propose a plan to extract the agreed validation into a shared helper.
Name the files and callers to update, and identify the tests that
verify each step. Preserve the contracts we recorded.

Reuse existing helpers if they already solve the problem. Do not add
dependencies, redesign public interfaces, or reformat unrelated code.
Wait for my approval before editing.
```

Check that the plan accounts for every known caller and explains any behavior differences that must remain. Ask the agent to separate independent cleanup from the required refactor.

Prompts guide the agent but don't enforce access restrictions. Review the session's [permissions and tool approvals](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md) before implementation.

## 4. Refactor in reviewable steps

After approving the plan, start with one small step:

```prompt
Implement the first approved step and run its targeted tests.
Preserve the baseline assertions and public behavior. Stop after this
step so I can review the diff before you update the remaining callers.
Report any unexpected behavior or required plan change.
```

Inspect the diff and test output. Continue with the next step only after the current one is understood and validated.

Keep the tests that exercise behavior through existing public entry points. New unit tests for a helper are useful, but they don't replace evidence that the original callers still work.

If tests depend on private implementation details that the refactor removes, review any necessary test updates separately. Preserve the observable expectations instead of rewriting the tests to match the new code automatically.

## 5. Check callers and compatibility

After the planned edits are complete:

1. Inspect all references to the changed symbols. Check imports, exports, configuration references, and callers outside the edited files.
1. Run the targeted tests and the related suite, including tests for every affected caller.
1. Run the project's applicable build, type check, and lint checks.
1. Exercise representative valid and invalid inputs through the original entry points.
1. Compare the results with the recorded baseline, including errors and side effects.

Source references and passing tests don't prove that external consumers are compatible. If a published API, package export, or persisted format is affected, verify it against the relevant consumer contracts. Defer the change if you can't establish the required compatibility.

Treat unexecuted checks as unverified. Ask the agent to report environment failures or missing test resources rather than claiming completion.

## 6. Review and keep the refactor

[Review the complete diff](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md) against the goal and preserved behavior. Check for unrelated formatting, dependency changes, weakened tests, or accidental changes to defaults and error handling.

Ask for a concise summary of the structural change, callers checked, tests run, and remaining uncertainty. Verify that summary against the diff and command output before committing the intended changes.

If behavior changed unexpectedly, stop and investigate. Use your version-control baseline or the [agent recovery workflow](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-get-agent-back-on-track.md) to recover unwanted edits without discarding unrelated work.

You finish with a smaller or clearer implementation and evidence that the behavior you set out to preserve still holds.

## Next steps

* [Add new behavior as a separate feature](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-add-a-feature.md).
* [Set up a test-driven development workflow](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-test-driven-development-guide.md).
