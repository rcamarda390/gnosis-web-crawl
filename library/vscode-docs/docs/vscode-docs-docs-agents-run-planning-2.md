---
title: "Plan work with agents in VS Code: Review and refine the plan"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/planning.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Plan work with agents in VS Code: Review and refine the plan."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-planning.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-planning-3.md
---

# Plan work with agents in VS Code

> Source: https://code.visualstudio.com/docs/agents/run/planning.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Plan work with agents in VS Code: Review and refine the plan.

## Review and refine the plan

When Copilot presents a Review Plan card, read the full plan before starting implementation:

1. Select Open Full Plan to open the plan file in the Markdown editor.
1. Review the approach, affected code, and verification steps. You can edit the plan or add inline comments.
1. To request revisions, add an overall comment in the card's feedback area and select Submit Feedback. This sends your overall and inline comments to the agent without approving implementation.

The card offers Open Full Plan when the session provides a plan file. Other sessions can show Plan summary or Open Plan labels instead.

Check the plan against your intended outcome:

* Scope: it solves the requested problem and excludes unrelated changes.
* Project fit: it identifies affected files and reuses existing patterns.
* Decisions: assumptions, dependencies, and unresolved choices are explicit.
* Verification: the proposed tests and manual checks demonstrate that the change works without breaking existing behavior.

For example, submit this feedback:

```prompt
Keep the current response format unchanged and exclude UI changes.
Split the implementation into independently testable steps.
Add a compatibility check for requests that omit pagination parameters.
```

Review the updated plan and resolve open questions before choosing an implementation action. Pending feedback disables approval until you submit or clear it. The review controls save edits to the plan file before submitting approval or feedback.

## Implement or save the plan

After reviewing the plan, choose an action from the plan-review card. The available actions depend on the session:

| Action | What it does |
|--------|--------------|
| Implement Plan | Approves the plan and starts implementation in the current session. |
| Approve Plan Only | Approves the plan without executing it. |
| Implement with Autopilot | Continues autonomously using the selected approval level in the Copilot session. |
| Reject | Declines the plan without starting implementation. |

To share the plan or keep it with your project, open the full plan and save a separate copy. To implement it in another session, start a session with the desired agent and attach the saved plan. This shares the plan rather than transferring the entire conversation.

> [!NOTE]
> Approving a plan and approving tool actions are separate decisions. Review the session's [permissions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md) before starting implementation. In a Copilot session, Autopilot controls how the agent continues working, while the selected approval level controls which actions need confirmation.

## Customize planning

Use a capable reasoning model for complex planning, then choose a lower-cost model that can reliably implement the reviewed, well-scoped plan. This can reduce AI credit usage, but compare total cost and quality because retries and rework can outweigh a cheaper model's savings.

In a Copilot session, use the [language model picker](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md) to choose the planning model. To use a different model for a separate implementation request:

1. Choose Approve Plan Only, when offered, and wait for the planning request to finish.
1. Select the implementation model and switch from Plan to Interactive in the agent mode picker.
1. Ask the agent to implement the approved plan in the same conversation.

For model-selection guidance, see [Optimize AI credit usage](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-optimize-usage.md).

For a repeatable planning workflow, define a [custom agent](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-agents.md) with instructions such as architectural guidelines or required planning deliverables.

<a name="plan-in-a-local-session"></a>
