---
title: "Prompt examples: Schedule follow-up work"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/prompt-examples.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Prompt examples: Schedule follow-up work."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-prompt-examples.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-prompt-examples-2.md
---

# Prompt examples

> Source: https://code.visualstudio.com/docs/agents/guides/prompt-examples.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Prompt examples: Schedule follow-up work.

## Schedule follow-up work

These examples use the Agents window. For a one-time reminder in the same conversation, enable [Send Later](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md) feature(agents-window-send-later) with a supported local desktop Agent Host, then ask:

```prompt
In 30 minutes, remind me in this chat to review the test results.
```

For work that repeats, [create an automation from chat](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-automations.md):

```prompt
/automate Create a local automation for this repository that runs daily
at 9:00 AM in my local time zone.
Summarize commits from the last 24 hours. Do not modify files or publish anything.
Save it disabled so I can review the configuration before enabling it.
```

Review the proposed configuration before confirming creation, then test the automation before enabling its schedule. Normal tool approvals apply to both examples. Local scheduled work requires your computer to be awake and the Agent Host available.

## Tips for crafting effective prompts

* Be specific: Include details about what you want to accomplish, the technologies to use, and the expected output format.
* Add context: Select relevant files and symbols with the # picker or Add Context. Include error output and expected behavior when investigating a failure.
* Iterate: Start with a simple prompt and refine it based on the response. Ask follow-up questions to improve the results.
* Break down complex tasks: Instead of asking for everything at once, break large tasks into smaller, manageable steps.

Learn more about [best practices for crafting prompts](by-subject/vscode-docs/docs/vscode-docs-docs-agents-best-practices.md) and [adding context to your prompts](by-subject/vscode-docs/docs/vscode-docs-docs-chat-copilot-chat-context.md).

## Related resources

* [Chat overview](by-subject/vscode-docs/docs/vscode-docs-docs-chat-chat-overview.md)
* [Add context to your chat prompt](by-subject/vscode-docs/docs/vscode-docs-docs-chat-copilot-chat-context.md)
* [Inline chat](by-subject/vscode-docs/docs/vscode-docs-docs-chat-inline-chat.md)
* [Copilot Chat Cookbook](https://docs.github.com/en/copilot/example-prompts-for-github-copilot-chat) in the GitHub documentation
