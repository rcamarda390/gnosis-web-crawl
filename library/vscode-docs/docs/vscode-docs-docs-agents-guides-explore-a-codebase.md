---
title: "Explore a codebase with an agent"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/explore-a-codebase.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Explore a codebase with an agent."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-explore-a-codebase-2.md
---

# Explore a codebase with an agent

> Source: https://code.visualstudio.com/docs/agents/guides/explore-a-codebase.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Explore a codebase with an agent.

Before you change an unfamiliar project, you need to know where its behavior is implemented and how to verify it. An agent can help you find entry points, follow calls across files, and locate relevant tests. Treat its explanation as a starting point to check against the code, not as an authoritative description of the project.

In this guide, you investigate one behavior in an existing repository without editing it. You finish with a map of the relevant code, supporting source references, and a list of questions to resolve before making a change.

## Prerequisites

* [Set up GitHub Copilot](by-subject/vscode-docs/docs/vscode-docs-docs-setup-copilot.md).
* Open the repository you want to explore in VS Code.
* Choose a question about the project, such as how a request is authorized, how a form saves data, or where an API response is assembled.

Review the [security guidance for working with agents](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-security.md) before you trust or run unfamiliar code. You don't need to install dependencies or run the application to begin reading its source.

## 1. Define the question

Start with one behavior rather than asking the agent to explain the entire repository. A bounded question makes it easier to check whether the explanation is complete.

1. Open the [Chat view](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-chat-view.md) and start a new chat.
1. Select Copilot from the Session Target UI control and select the Agent role. Keep Manual permissions selected.
1. Describe the behavior you want to understand. Include an entry point if you know one, such as a route, command, or UI element.

For example, adapt this prompt to an endpoint in your project:

```prompt
Explain how a request to GET /issues becomes a paginated response in
this repository. Start with the route registration and follow the
implementation to the returned response.

Do not edit files, install dependencies, start services, or run project
code. Cite the files and symbols that support your explanation.
Separate facts you verified from assumptions and open questions.
```

> [!IMPORTANT]
> A prompt that says not to edit or run code is an instruction, not a permission boundary. Review the session's [permissions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md) and tool activity. Don't assume that selecting manual permissions requires approval for every file edit.

## 2. Find the relevant code

Ask the agent for a small map of the parts that answer your question:

```prompt
Identify the entry point, implementation modules, configuration, and
tests relevant to this request. Explain each file's role and why it
belongs in the investigation. Do not summarize unrelated directories
or read secret values.
```

Open the referenced files as you read the answer. Check that:

* The route or other entry point is registered in the application you are investigating.
* The cited functions exist in the current checkout.
* The implementation is active code, not an unused example, generated copy, or test fixture.
* Any configuration claim names the configuration source without exposing credentials.

If the repository contains multiple applications or implementations, identify which one you mean. Add the relevant files as [chat context](by-subject/vscode-docs/docs/vscode-docs-docs-chat-copilot-chat-context.md) rather than asking the agent to search the entire repository again.
