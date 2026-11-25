---
title: "Plan work with agents in VS Code: Plan in a Local harness session"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/planning.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Plan work with agents in VS Code: Plan in a Local harness session."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-planning.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-planning-2.md
---

# Plan work with agents in VS Code

> Source: https://code.visualstudio.com/docs/agents/run/planning.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Plan work with agents in VS Code: Plan in a Local harness session.

## Plan in a Local harness session

feature(local-harness)

The Local harness feature(local-harness) provides a built-in Plan agent with different controls from Copilot Plan mode. Select Local feature(local-harness) from the Session Target UI control, then select Plan from the agents dropdown or enter /plan followed by your task.

By default, this agent researches your project without editing project files. After it creates a plan, use these actions:

| Goal | Action |
|------|--------|
| Read the full plan | Run Chat: Show Memory Files from the Command Palette (kb(workbench.action.showCommands)) and select the session's plan.md. The plan is stored in [session memory](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-memory.md) at /memories/session/plan.md, not as a project file. |
| Implement in the current conversation | Select Start Implementation. This switches to Agent and submits the implementation request immediately. |
| Hand off to another destination | Open the dropdown next to Start Implementation and select an available Continue in destination. The dropdown appears only when supported destinations are available. Learn more about [continuing with a different harness](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md). |
| Save an editable copy | Select Open in Editor. This switches to Agent and asks it to create an untitled copy of the plan, which you can save in your project. Unlike Open Full Plan, it creates a copy rather than opening the existing plan file. |

> [!CAUTION]
> In a Local harness feature(local-harness) session, Start with Autopilot (Preview) starts implementation with automatic tool approval and continues autonomously. This includes approval for file edits, terminal commands, and external tool calls. Your organization can restrict this option.

## Local planning settings

These options apply to the built-in Plan agent in Local harness feature(local-harness) sessions, not to Copilot Plan mode:

* Choose default models. Use setting(chat.planAgent.defaultModel) for planning. The experimental setting(github.copilot.chat.implementAgent.model) setting selects the model used by Start Implementation in the current conversation.

* Add tools (Experimental). Use setting(github.copilot.chat.planAgent.additionalTools) to add research tools. Additional tools can expand the agent's capabilities beyond its default read-only project access.

* Let Agent switch to Plan (Experimental). With setting(github.copilot.chat.switchAgent.enabled) enabled, Agent can choose to switch to Plan for research or complex tasks. The model decides when to switch. Use /plan when you want to start the dedicated workflow explicitly.

## Related resources

* [Review AI-generated code edits](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md)
* [Write effective prompts](by-subject/vscode-docs/docs/vscode-docs-docs-agents-best-practices.md)
