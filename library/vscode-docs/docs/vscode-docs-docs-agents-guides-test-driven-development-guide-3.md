---
title: "Practice test-driven development with AI: Save project instructions"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/test-driven-development-guide.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Practice test-driven development with AI: Save project instructions."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-test-driven-development-guide.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-test-driven-development-guide-2.md
---

# Practice test-driven development with AI

> Source: https://code.visualstudio.com/docs/agents/guides/test-driven-development-guide.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Practice test-driven development with AI: Save project instructions.

## Save project instructions

1. Run Chat: Open Customizations from the Command Palette (kb(workbench.action.showCommands)) and select Instructions in the Agent Customizations editor.

1. Open your existing project instructions. If none exist, select + next to Workspace and choose a project instructions file offered for the Copilot harness.

1. Add the verified test commands, framework, file locations, and relevant mocking conventions. Include safeguards such as:

    ```markdown
    * Work on one agreed behavior at a time.
    * In the red phase, add a test and confirm the expected failure before
      implementing behavior.
    * Do not weaken assertions, skip tests, or change expected values solely
      to make tests pass.
    * Run focused tests and the related suite after implementation changes.
      Report failures, skipped tests, and checks that could not run.
    * Stop for review between red, green, and refactor phases.
    ```

1. Save the instructions and [verify them in a new chat](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-instructions.md).

If you prefer to create the file directly, use .github/copilot-instructions.md or AGENTS.md at the repository root. Keep phase and review rules in project-wide instructions because they apply to implementation changes as well as tests. For test-file-specific conventions, use [file-based instructions](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-instructions.md).

## Optionally create separate phase agents

If your team repeatedly uses the same roles, open Agents in the Agent Customizations editor and select New Agent next to Workspace. Follow [Create a custom agent](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-agents.md), using each phase's task and review criteria from this guide as its instructions.

Select the next phase's agent manually after reviewing the previous result. Verify the agents with your chosen harness before sharing them with the team.

> [!IMPORTANT]
> Instructions guide behavior but don't enforce file-level restrictions. An agent with editing or terminal tools can change both tests and implementation. Review the diff and test output at every checkpoint.

## Existing Local handoff workflows

The Local harness is deprecated feature(local-harness). If you already use custom-agent handoffs, see the [Local handoff guidance](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-agents.md) and [move your workflow to the Copilot harness](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-move-to-copilot.md). Handoff buttons aren't required for the review-driven workflow in this guide.

## Next steps

* Apply a failing-test-first workflow to [fix an API bug](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-fix-a-bug-with-agents.md).
* Use existing tests to [refactor safely](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-refactor-safely.md).
