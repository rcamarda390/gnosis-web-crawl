---
title: "Configure AI for your codebase: Put specialized conventions beside their scope"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/customize-copilot-guide.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Configure AI for your codebase: Put specialized conventions beside their scope."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-customize-copilot-guide.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-customize-copilot-guide-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-customize-copilot-guide-4.md
---

# Configure AI for your codebase

> Source: https://code.visualstudio.com/docs/agents/guides/customize-copilot-guide.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configure AI for your codebase: Put specialized conventions beside their scope.

## Put specialized conventions beside their scope

These rules describe how this team writes API tests. They complement the shared architecture rules rather than repeating them. Adapt the fixture path and conventions to existing tests in your project. You don't need a separate agent just because one directory follows different rules.

## Define a role for a recurring task

The researcher has a focused purpose and access to reading and search tools. Use it to trace an API request from its handler through validation and data access before deciding where to make a change. It is not another file of general coding conventions. Tool access is harness-specific, so configure available tools and permissions rather than relying on role text to restrict actions.

## Describe the result, not the repository again

The agent body defines the investigation and the answer it should return. It doesn't repeat the directory rules or test setup. This keeps role-specific guidance separate from shared project knowledge, so each can change without maintaining several copies of the same rules.

## Package a procedure for repeated use

The skill describes a sequence: inspect a change, select checks, run them, and summarize the result. Its description explains when to use that procedure. Unlike the scoped test rules, it is a task you invoke or the agent selects when relevant, not a convention for every matching file. Use it with an agent that has the required tools: the researcher above has no command-execution tools, and this skill's instructions don't change that configuration.

These responsibilities are useful across harnesses, but their file locations, activation rules, and tool controls differ. Use the harness-specific steps below to create your files. Instructions guide the model; they don't guarantee that it follows your conventions.

## Add project instructions

The first useful change is often one focused rule in an existing project instructions file. For example, point the agent to src/api/routes and a representative handler when it repeatedly creates handlers in the wrong layer. Keep an example of the current result so you can compare it after adding guidance. If the existing behavior already meets your needs, don't add a rule for it.

1. Open or create the project instructions file for your harness, relative to the repository root:

    * Copilot: .github/copilot-instructions.md or AGENTS.md
    * Claude: CLAUDE.md
    * Codex: AGENTS.md

    To open the [Agent Customizations editor](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview.md), run Chat: Open Customizations from the Command Palette.

1. Add the guidance needed for your recurring problem. Use the API project example as a starting point, replacing its paths and conventions with your repository's own.
1. Preserve useful existing rules, remove conflicting or duplicate guidance, and save the file.

The example's project file is plain Markdown. You can adapt that body for another harness's project file, but don't assume that scoped-rule metadata or custom-agent tool lists transfer in the same way.

> [!TIP]
> You can ask an agent in chat to improve a customization. Identify the file and describe the behavior you want to change. Ask it to inspect relevant project conventions, preserve useful existing guidance, and limit changes to the customization. Use the intended harness and review the proposed changes.
