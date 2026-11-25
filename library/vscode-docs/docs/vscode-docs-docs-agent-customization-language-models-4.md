---
title: "AI language models in VS Code: Write a router file"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/language-models.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use AI language models in VS Code: Write a router file."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models-5.md
---

# AI language models in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/language-models.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AI language models in VS Code: Write a router file.

## Write a router file

Alternatively, create <name>.model-router.yaml in ~/.agents/model-routers/ on macOS or Linux, or %USERPROFILE%\.agents\model-routers\ on Windows. Use lowercase letters, digits, and single hyphens for <name>, such as daily-driver.

Routers in ~/.copilot/model-routers/ are also supported. For duplicate names, ~/.agents/ takes precedence.

Adapt this example's models to your account, manually or with /model-router:

```yaml
version: 1
display-name: Daily Driver
description: Reasoning for multi-file work, faster responses for small edits.
routes:
  - name: build
    model: opus
    effort: high
    when: Debugging, implementing features, or changing behavior across files.
    guidance: Inspect the relevant code before editing. Run the relevant tests after changes.
  - name: quick
    model: haiku
    effort: low
    when: Small, well-defined edits, such as renaming a local variable or updating a comment.
```

* Models: Use a family for its newest available released model, an exact ID for a particular version, or a preference list such as [opus, haiku].
* Criteria: Describe the work in when, with optional examples to distinguish requests. Put your preferred fallback first: an unclear first request uses the first available route.
* Effort: Set a supported effort level, or let the router choose when routing a request. Top-level effort: off keeps model defaults and ignores route effort.
* Context: Set context-size: long for a larger supported window. Once a chat uses long context, subsequent models retain it where supported.

After manual edits, ask /model-router to check for unavailable models, unsupported effort levels, and invalid YAML.

## Control switching and route guidance

By default, the first message after you select a router determines its route for the rest of the chat. To switch routes as the work changes, add at the top level:

```yaml
switching: auto
```

Short continuation replies generally keep the current route. Evaluate edited routing criteria in a new chat.

A route's guidance instructs the main agent, including steps, [skills](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-skills.md), or [custom agents](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-agents.md) to use. Switching routes replaces that guidance. Running background subagents delay guidance changes until a routed turn after they finish.

Top-level guidance influences routing decisions, not the agent's work. Put instructions such as running tests in route guidance. Guidance doesn't enforce workflows or permissions.

Switching models resets the prompt cache and can increase [AI credit usage](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-language-models.md). Guidance changes, higher effort, and larger context windows can also add cost.

## Check unexpected routing

For unexpected choices, ask /model-router to review overlapping criteria and add representative examples. Models must be available to your account and permitted by organization policies.

| Condition | Behavior |
|---|---|
| All models in a route are unavailable | The route is skipped. |
| Router file is invalid, missing, or has no available models | The chat keeps its current model and shows a notice. |
| Routing is unavailable for the first request | The first available route is used, with a notice. |
| Routing fails for a later request | The current route is kept. |

A fallback isn't necessarily the best match for your task.

<a name="use-on-device-models-experimental"></a>
