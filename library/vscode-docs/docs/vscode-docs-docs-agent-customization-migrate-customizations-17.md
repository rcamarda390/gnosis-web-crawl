---
title: "Migrate customizations to the Copilot harness in VS Code: If you maintain a participant (cont. 2)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/migrate-customizations.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Migrate customizations to the Copilot harness in VS Code: If you maintain a participant (cont. 2)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations-16.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations-18.md
---

# Migrate customizations to the Copilot harness in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/migrate-customizations.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Migrate customizations to the Copilot harness in VS Code: If you maintain a participant (cont. 2).

## If you maintain a participant (cont. 2)

| Participant responsibility | Migration approach | What to review |
|----------------------------|--------------------|----------------|
| A procedure that must run in a fixed order | Keep the procedure in a script or tool implementation and use the skill to describe when to call it. | Model instructions are not a substitute for deterministic execution or validation. |
| Custom model calls, conversation history, or response rendering | Refactor a bounded operation into a tool, or retain the bespoke experience in extension commands and views. | A custom agent or skill does not take over the harness's conversation loop. Participant history, feedback events, routing rules, and arbitrary response parts have no automatic mapping. |

Neither an elicitation response nor an MCP App confirmation replaces host tool approvals or service authorization.

MCP Apps require a client that supports their UI. Provide a useful text or structured tool result for clients without that support. Test app behavior in each target client instead of assuming that every Copilot interface renders the same controls. In VS Code, review the [MCP Apps behavior and limitations](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-mcp.md), including how apps add messages and context.

#### Example: migrate a code tutor to a plugin

Instead of replacing a code-tutor participant with one large custom-agent prompt, separate its capabilities:

## If you maintain a participant (cont. 3)

* Teaching workflow: a teach-concept skill asks conversational questions about the learner's experience, explains a concept, and proposes an exercise. Ordinary chat questions don't require elicitation or an MCP App.
* Exercise operations: MCP tools retrieve exercises and check answers.
* Structured tool input: an exercise tool uses elicitation to ask for a missing difficulty level before retrieving an exercise.
* Optional interactive exercise: an MCP App displays the question, accepts an answer, and shows feedback. Keep a text-based exercise path for clients without app support.
* Optional Tutor agent: a custom agent holds the teaching style for a longer conversation.
* Optional editor integration: an extension tool supplies diagnostics or selected code when the workflow needs live editor APIs. Otherwise, ask the learner to attach the code.

A plugin can package the portable parts together:

```text
code-tutor/
  plugin.json
  skills/
    teach-concept/
      SKILL.md
  mcp.json
  com.github.copilot/
    agents/
      tutor.agent.md
```

Use the [plugin manifest and format guidance](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-agent-plugin-reference.md) to configure the package. The MCP server supplies the exercise tools and app resources; the plugin does not automatically convert or embed the old participant extension.

For the teaching skill, preserve explicit invocation:

```markdown
---
name: teach-concept
description: Explain a programming concept and guide the learner through an exercise.
argument-hint: "[concept or code to explain]"
disable-model-invocation: true
---

Ask about the learner's experience and the concept or code they want to understand.
Explain the concept with a short example before offering an exercise.
Use the exercise server's tools when available. If they are unavailable, explain
that limitation and offer a text-only exercise instead.
```

## If you maintain a participant (cont. 4)

With a plugin named code-tutor, users invoke this skill as /code-tutor:teach-concept, rather than @tutor /teach. Test the installed plugin and authentication, accepted, declined, and canceled elicitation responses, any app interactions, and the text-only path before retiring the participant.
