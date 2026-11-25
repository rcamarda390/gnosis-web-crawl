---
title: "Understand context in AI agents: Working effectively with context"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/concepts/context.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Understand context in AI agents: Working effectively with context."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-context.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-context-3.md
---

# Understand context in AI agents

> Source: https://code.visualstudio.com/docs/agents/concepts/context.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Understand context in AI agents: Working effectively with context.

## Working effectively with context

* Describe the goal and constraints. Explain the outcome you want and any requirements the agent should follow.
* Let the agent discover context. The agent can search your workspace and read related files as it works. You don't need to attach the entire codebase.
* Reference important sources. Explicitly add files, symbols, errors, or documentation that the agent must consider.
* Keep each conversation focused. Use a new chat for related work that doesn't need the current history, or a separate session for an unrelated task.

### How context improves a response

Consider asking an agent to explain how authentication works in your project.

With an ambiguous request:

```prompt
How does authentication work?
```

An agent with workspace search tools can look for authentication code, but this request doesn't identify the part of the system or the outcome you care about. It might search broadly or ask you to clarify.

After attaching src/auth.ts to the request as context:

```prompt
Explain the authentication flow and identify where tokens are validated.
```

The referenced file gives the agent a starting point, and the request identifies what to explain. The agent can then search for related code and ground its answer in specific functions and configuration values. Attaching the file focuses discovery; it isn't a prerequisite for the agent to search your workspace.

## Related resources

* [Language models](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-language-models.md)
* [Prompt examples](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-prompt-examples.md)
* [Context engineering guide](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-context-engineering-guide.md)
