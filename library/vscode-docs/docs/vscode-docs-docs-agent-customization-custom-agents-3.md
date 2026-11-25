---
title: "Custom agents in VS Code: Write effective agent instructions"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/custom-agents.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Custom agents in VS Code: Write effective agent instructions."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-agents.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-agents-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-agents-4.md
---

# Custom agents in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/custom-agents.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Custom agents in VS Code: Write effective agent instructions.

## Write effective agent instructions

Give the agent concrete decisions to make and a useful result to return, rather than only naming a persona.

* Keep the role focused. Define the task, the input it needs, and when it should stop. For example, replace 'Be an expert reviewer' with 'Review the supplied code for error-handling defects and missing tests. Report findings without editing files.'
* Specify the output. Ask for actionable findings with file and line references, not general feedback. For a planning agent, request implementation steps, affected files, tests to update, and decisions that need confirmation before coding.
* Keep shared rules in project instructions. Don't duplicate your repository's coding conventions in every agent. Use the agent body for role-specific guidance.
* Match tools to the task. A reviewer that only reads code doesn't need editing, terminal, or delegation tools. Use [editor completions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-agent-file-reference.md) to select tools supported by your harness.
* Refine from observed results. Add a rule when it addresses a recurring failure, then repeat a representative task to check its effect.

Instructions guide the model. They don't guarantee compliance. A 'do not edit' instruction alone is not a permission boundary. Configure the tools the role needs and check their actual use. Tool restrictions differ by harness, so review [harness compatibility](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-agent-file-reference.md) before sharing an agent across harnesses.

For more examples to adapt and verify, see the community-contributed [Awesome Copilot agents](https://github.com/github/awesome-copilot/blob/main/docs/README.agents.md).

## Use a custom agent

Select the intended harness from the Session Target control, then choose your custom agent from the Agent dropdown. Enter a request for its role and review the response and tool calls. The custom agent remains selected until you switch agents. Switch back to a general-purpose agent when you're ready for a different task, such as implementing a review finding.

In Local feature(local-harness) and Copilot sessions, selecting an agent applies its preferred model and supported reasoning effort. You can choose a different model unless the agent uses model-policy: required, which limits your choices to its configured models. See [Model preferences](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-agent-file-reference.md).

In the Copilot harness, the agent's instructions are added to your custom instructions and take precedence if they conflict. Keep the guidance consistent rather than relying on conflicting rules. For details, see the [agent file reference](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-agent-file-reference.md).

Another agent can also invoke a custom agent as a [subagent](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-subagents.md). Delegation is optional. You don't need it to use the reviewer yourself.
