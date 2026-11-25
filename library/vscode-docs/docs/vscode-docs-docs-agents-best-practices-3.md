---
title: "Best practices for using AI in VS Code: Plan first, then implement"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/best-practices.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Best practices for using AI in VS Code: Plan first, then implement."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-best-practices.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-best-practices-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-best-practices-4.md
---

# Best practices for using AI in VS Code

> Source: https://code.visualstudio.com/docs/agents/best-practices.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Best practices for using AI in VS Code: Plan first, then implement.

## Plan first, then implement

For complex changes that span multiple files, separate planning from implementation. This approach prevents the AI from solving the wrong problem and avoids spending [AI credits](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-language-models.md) on code that needs to be thrown away.

1. Explore. Use Ask to read the relevant code and understand how it works before making changes.
1. Plan. Use the [Plan agent](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-planning.md) to create a structured implementation plan. Review and refine the plan before executing.
1. Implement. Select Agent and implement the approved plan. Include tests or expected outputs so the agent can verify its work.
1. Review. [Inspect the diff and validation results](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md) before committing. If the result doesn't match the plan, request a focused revision.

## Review and verify AI output

AI-generated code can contain bugs, security issues, or subtle logic errors. Always treat AI output as a starting point that needs review.

* Review before integrating. Read through generated code before you commit or merge the changes. Pay attention to edge cases, error handling, and assumptions the AI might have made.

* Run tests after AI changes. Include test cases in your prompt so the AI can verify its own work. If the AI doesn't run tests automatically, run them yourself before moving on.

* Use checkpoints to rewind file edits and chat. If the agent goes off track, use [checkpoints](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md) to restore affected workspace files and chat history. Checkpoints don't reverse completed commands or changes to external services.

* Check for security issues. Review AI-generated code for common vulnerabilities such as injection flaws, hardcoded secrets, or missing input validation. Avoid pasting credentials or sensitive data into prompts.

For more information, see [GitHub Copilot security](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-security.md) and the [GitHub Copilot Trust Center](https://copilot.github.trust.page/faq).

## Go further when you need to

You don't need the following techniques to complete a first task. Use them when a specific problem or recurring workflow calls for more control.

## Choose the right model

Start with Copilot Fusion or Auto when available. If results, speed, or cost don't meet your needs, compare models on the same representative task rather than changing several options at once.

For help choosing between Copilot Fusion, Auto, and individual models, see the [model selection guide](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-choose-a-model.md).

* Use the [model picker](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md) to browse available models and their requirements.
* Use [Compare Models](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-compare-models.md) in the Agents window to run the same prompt with multiple models and compare their results side by side.
* For reasoning models, adjust [thinking effort](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md) when the task needs more analysis.
* Compare the result and verification evidence alongside [AI credit usage](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-optimize-usage.md), not only response speed.

## Choose the right agent harness

Keep the Copilot harness for the workflow above. When you need another provider's tools or account, [compare harness requirements](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md) before switching. Organization policies can restrict the available choices.

Changing the model doesn't change the harness. Where tools run is another decision: use [remote sessions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions.md) for a host you manage, or [cloud sessions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-cloud-sandbox-sessions.md) feature(cloud-sessions) for managed execution without keeping your own machine online.
