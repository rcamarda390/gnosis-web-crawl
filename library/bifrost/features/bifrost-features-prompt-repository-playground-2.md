---
title: "Playground: Key Capabilities"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/prompt-repository/playground.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Playground: Key Capabilities."
relates_to:
  - by-subject/bifrost/features/bifrost-features-prompt-repository-playground.md
---

# Playground

> Source: https://docs.getbifrost.ai/features/prompt-repository/playground.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Playground: Key Capabilities.

## Key Capabilities

### Version Control

Each committed version creates a permanent record of your prompt.

This allows teams to track changes and safely iterate without breaking production prompts.

Key characteristics:

* Sequential versioning - v1, v2, v3, ...
* Commit messages explaining what changed
* Immutable history

### Multi-Provider Testing

You can switch between providers and models directly in the Playground.

Supported providers may include:

* OpenAI
* Anthropic
* AWS Bedrock
* Others configured in your Bifrost instance

You can also choose which API key to use:

* Auto: Uses the first available key.
* Specific key: Select a particular key.
* Virtual key: Uses governance-managed keys.

This makes it easy to compare how different models respond to the same prompt.

### Message Types

The Playground supports several message roles:

* System: Defines behavior or instructions.
* User: Input to the model.
* Assistant: The model's response to the user's input.
* Tool Calls: Function calls made by the model.
* Tool Results: Mock or real responses from called tools.

These allow you to simulate complex conversations and agent workflows.

### Attachments

For models that support multimodal input, you can attach files directly to user messages.

Supported attachments may include:

* Images
* PDFs
* Other supported file types

Attachments are only enabled when the selected model supports them.

### Drag-and-Drop Organization

Prompts can be reorganized easily using drag and drop in the sidebar.

You can move prompts:

* Between folders
* Back to the root level

## Session Management

Sessions store the state of your prompt experiments.

Each prompt maintains its own session history, allowing you to explore different approaches without losing previous work.

With sessions you can:

* Save specific conversation states
* Rename sessions for clarity
* Switch between past experiments

Sessions

## Using prompts in production

To attach committed versions to Chat Completions or Responses requests through the gateway (HTTP headers, merging, and caching behavior), see the [Prompts plugin](by-subject/bifrost/features/bifrost-features-prompt-repository-prompts-plugin.md).
