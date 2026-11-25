---
title: "Understand language models"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/concepts/language-models.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Understand language models."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-language-models-2.md
---

# Understand language models

> Source: https://code.visualstudio.com/docs/agents/concepts/language-models.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Understand language models.

Visual Studio Code uses large language models (LLMs) to power its AI features. A model interprets the information provided to it and generates a response, such as an explanation, code, or a request to use a tool.

This article explains what models can and can't do, how tokens and context limits affect your work, and how to balance quality, speed, and cost when choosing a model. For setup steps, see [choose and configure language models](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md).

## How language models work

A language model generates a response based on patterns learned during training and the information in its current input, or prompt. In VS Code, the full prompt includes more than the message you type: it can contain conversation history, file contents, tool outputs, and custom instructions. Some models also accept images and other input formats.

Language models don't execute code or access files directly. Instead, they generate text that the [agent loop](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agents.md) interprets as actions. When a model requests a tool call, VS Code executes the tool and feeds the result back to the model for the next iteration.

Some key characteristics of language models include:

* Nondeterministic: the same prompt can produce different results. A successful response once doesn't guarantee the same result on another attempt.
* Context-dependent: the quality of the response depends on the quality and relevance of the [context](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-context.md) provided in the prompt.
* Limited training knowledge: training doesn't automatically include your current codebase or the latest API changes. Tools can retrieve current information for the model to use.
* Fallible: a model can produce a confident but incorrect answer, sometimes called a hallucination, even about familiar topics or code it has read. Tool results help ground an answer in evidence, but don't guarantee correctness.

Review explanations against their sources and validate generated code. A convincing response or a detailed reasoning summary is not a substitute for checking the result.

## Tokens

Models process text in units called tokens. A token can represent a word, part of a word, punctuation, or another piece of text. Token counts are not the same as word or character counts and vary by model.

Input tokens represent information sent to the model. Output tokens represent what it generates. Tokens help measure both the model's context limits and the cost of requests.

One user request can trigger many model requests as the agent reads files, calls tools, and checks results. Each step can process additional tokens.

## Context window

The context window is the amount of information a model can process in a single request, measured in tokens. Instructions, conversation history, file contents, tool outputs, and your message consume that budget, and room is also needed for the response. The available input and output limits depend on the model.

A larger window can accommodate more information, but doesn't automatically include your whole repository or guarantee that the model uses every detail correctly. Focused, relevant context still matters.

As a conversation approaches its limit, supported harnesses compact older content into a summary to make room. Details can be compressed or omitted, so a long conversation is not a perfect record of everything the model can still use.

Learn more about [how VS Code assembles context](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-context.md) and [context compaction](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md).
