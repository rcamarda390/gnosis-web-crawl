---
title: "Custom agents in VS Code: Manage and share custom agents"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/custom-agents.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Custom agents in VS Code: Manage and share custom agents."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-agents.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-agents-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-agents-5.md
---

# Custom agents in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/custom-agents.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Custom agents in VS Code: Manage and share custom agents.

## Manage and share custom agents

Use the Agent Customizations editor to find and edit your agents. You can open it with Chat: Open Customizations, from Customizations in the Agents window, or from Configure Custom Agents in the agent dropdown. Hover over an agent to check its source location.

* Share with your repository. Review and commit the workspace agent file after verifying its behavior. Teammates who use a compatible harness can select it from the agent dropdown.
* Reuse across your projects. Select New Agent next to User in the editor. Store the file in a [user location supported by your harness](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-agent-file-reference.md).
* Share across an organization. Use [organization-level custom agents](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-agent-file-reference.md) for supported experiences.
* Distribute a bundle. Package agents with related skills, instructions, or tools in an [agent plugin](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins.md). Supported components depend on the selected harness and plugin format.

To remove an agent you maintain, delete its file or hover over it in the editor and select the trash icon. Deleting a shared workspace file removes it for teammates when they receive the repository change. You can't delete extension-provided agents in this editor. Disable or uninstall the contributing extension instead, which also affects its other features.

## Customize the agents dropdown list

To keep a custom agent available as a [subagent](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-subagents.md) without listing it in the Agent dropdown, set user-invocable: false in its YAML frontmatter:

```yaml
user-invocable: false
```

This property controls picker visibility in both Local feature(local-harness) and Copilot. To show the agent again, set it to true or remove the property. Subagent invocation is controlled separately by disable-model-invocation.

Editing this property changes the agent definition, not a personal visibility preference. If you share the file in a repository, the change applies to everyone who uses that definition. It doesn't delete the agent file.

## Handoffs

> [!NOTE]
> Custom-agent handoffs are supported only in the Local harness feature(local-harness). A Local handoff can still offer Continue in options for other supported session targets.

Handoffs connect agents into a workflow with suggested next steps. After a chat response completes, handoff buttons let you switch to another agent with the conversation context and a pre-filled prompt.

Use handoffs to review one stage of a task before starting the next. For example:

* Planning to implementation: Review a plan, then hand off to an implementation agent to start coding.
* Implementation to review: Complete implementation, then switch to a code review agent.
* Failing tests to passing tests: Review generated tests, then hand off to an agent that implements the changes needed to pass them.

For an optional planning-to-implementation workflow:

1. Select Local feature(local-harness) as the harness in the Chat view.
1. Open the Agent Customizations editor, select Agents, and select New Agent (plus icon) next to Workspace.
1. Choose the workspace location, enter planner as the file name, and replace the generated content with the following example.

```markdown
---
name: Planner
description: Generate an implementation plan without changing code
tools: ['read', 'search']
handoffs:
  - label: Implement Plan
    agent: agent
    prompt: Implement the plan outlined above.
    send: false
---
Research the requested feature or refactoring task.
Do not edit files. Return a Markdown plan with these sections:
* Overview
* Requirements
* Implementation steps
* Tests to add or update
```

Save the file, then try the handoff. If you prefer to create the file directly, save the example as .github/agents/planner.agent.md.

1. In a Local harness feature(local-harness) session, select Planner and ask it to plan a change.
1. Review the completed plan, then select Implement Plan.
1. Review the pre-filled implementation prompt and send it when you're ready for code changes.
