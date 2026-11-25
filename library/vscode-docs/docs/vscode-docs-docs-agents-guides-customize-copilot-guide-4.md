---
title: "Configure AI for your codebase: Keep the guidance focused"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/customize-copilot-guide.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Configure AI for your codebase: Keep the guidance focused."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-customize-copilot-guide.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-customize-copilot-guide-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-customize-copilot-guide-5.md
---

# Configure AI for your codebase

> Source: https://code.visualstudio.com/docs/agents/guides/customize-copilot-guide.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configure AI for your codebase: Keep the guidance focused.

## Keep the guidance focused

Keep only rules that help with your project:

* Name real paths, commands, and conventions instead of generic advice.
* Document decisions the agent cannot reliably infer from the code alone.
* Resolve conflicts and remove guidance duplicated elsewhere.
* Leave rules already enforced by formatters, linters, or CI in those tools. Explain how to run the existing checks instead of copying their configuration into prose.
* Move specialized rules into a narrower customization when they don't belong at project scope.

Learn more about [writing effective instructions](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-instructions.md). If this file addresses your need, skip the optional extensions and try the guidance.

## Extend only where needed

Add another customization only when it addresses a specific need that your existing setup does not cover. Choose from the options below, or skip to trying and refining your guidance. You don't need to use every type.

## Scoped rules for specialized conventions

Use scoped instructions when the agent needs conventions that apply only to particular files or directories. Keep broadly applicable rules in project instructions. A separate folder doesn't need its own instructions unless its conventions differ.

In the API project example, endpoint tests reuse a shared application setup. The scoped rules describe that test-specific convention without repeating the project-wide architecture rules.

Create the file for your harness below, or ask the agent to create it from your existing test conventions.

{% tabs id="customization-harness" %}
{% tab label="Copilot" %}

Create .github/instructions/api-tests.instructions.md. For the example project's TypeScript API tests, include this YAML frontmatter before the Markdown instructions:

```yaml
---
applyTo: 'tests/api/**/*.test.ts'
---
```

Add the API test rules from the example, adapted to your repository. The pattern matches .test.ts files under tests/api, including subdirectories.

Learn more about [targeted instructions](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-instructions.md) and [pattern syntax](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-instructions-reference.md).

{% /tab %}
{% tab label="Claude" %}

Create .claude/rules/api-tests.md. Claude uses paths rather than applyTo for path-scoped rules:

```yaml
---
paths:
  - 'tests/api/**/*.test.ts'
---
```

Add your API test conventions below the header. Without paths, the rule file applies generally rather than only to matching files.

Learn more about [Claude path-specific rules](https://code.claude.com/docs/en/memory#path-specific-rules).

{% /tab %}
{% tab label="Codex" %}

Put your API test conventions in tests/api/AGENTS.md. Codex discovers instructions from the repository root down to the session's working directory. This is directory-based guidance, not an applyTo or paths glob.

## Scoped rules for specialized conventions (cont. 1)

To test the nested instructions, start a new Codex harness session with that subdirectory as its working folder. Opening a file in the editor doesn't change the session's working directory.

Learn more about [Codex instruction discovery](https://developers.openai.com/codex/guides/agents-md).

{% /tab %}
{% /tabs %}

Save the scoped rules and use a matching file when you try the guidance. If you change the session's working folder for nested instructions, return to the repository root before creating other workspace customizations.
