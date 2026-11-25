---
title: "Configure AI for your codebase: Example: Customize an API project"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/customize-copilot-guide.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Configure AI for your codebase: Example: Customize an API project."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-customize-copilot-guide.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-customize-copilot-guide-3.md
---

# Configure AI for your codebase

> Source: https://code.visualstudio.com/docs/agents/guides/customize-copilot-guide.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configure AI for your codebase: Example: Customize an API project.

## Example: Customize an API project

Consider a TypeScript API project with existing application code and tests. The .github entries below show the optional customizations discussed in this example, not files that every project needs:

```text
your-project/
  CONTRIBUTING.md              # Build, lint, and test commands
  src/
    api/routes/                # HTTP handlers
    schemas/                   # Request validation
    repositories/              # Data access
  tests/
    api/                       # Endpoint tests named *.test.ts
    helpers/createTestApp.ts   # Shared application setup for tests
  .github/
    copilot-instructions.md    # Copilot project instructions
    instructions/
      api-tests.instructions.md
    agents/
      researcher.agent.md
    skills/
      validate-change/
        SKILL.md
```

The team wants new handlers to follow this structure, API tests to reuse their existing setup, a researcher to explain request flows, and a repeatable procedure for checking an API change. These are different needs, not reasons to keep adding rules to one instruction file.

The four files below show one way to separate them for the Copilot harness. Their full paths are relative to the repository root. Adapt them to files that exist in your project, and merge useful guidance into existing customizations rather than replacing them wholesale. You don't need all four files to get started.

```markdown
# API project conventions

* Put HTTP handlers in `src/api/routes`.
* Put shared request-validation schemas in `src/schemas`.
* Keep database access in `src/repositories`, not in HTTP handlers.
* Read a nearby implementation before adding a new handler or schema.

## Project commands

Use the build, lint, and test commands documented in `CONTRIBUTING.md`.
```

## Example: Customize an API project (cont. 1)

```markdown
---
applyTo: 'tests/api/**/*.test.ts'
---
# API tests

* Reuse application setup from `tests/helpers/createTestApp.ts`.
* Check the response status and body for the requested behavior.
* Keep each test's data independent of other tests.
```

```markdown
---
name: Researcher
description: Trace API request handling and explain existing patterns without editing files
tools: ['read', 'search']
---
Investigate the API behavior identified in the request.
Follow the handler through validation and data access.
Read related tests to understand the expected behavior.

Return:
* Relevant files and symbols.
* A concise explanation of the request flow.
* Existing patterns to reuse for the proposed change.
* Open questions that the available code does not answer.

Do not edit files or run terminal commands.
```

```markdown
---
name: validate-change
description: Check an API change using the project's tests and lint commands. Use when preparing a change for review.
---
# Validate an API change

1. Inspect the changed handlers, schemas, repositories, and related tests.
1. Read `CONTRIBUTING.md` for test, lint, and setup commands.
1. Choose the smallest set of checks that covers the changed behavior.
   If a command or required tool is unavailable, report the limitation.
1. Run those checks without changing application code or weakening tests.
1. Summarize the commands, results, and remaining gaps.
```

## Keep repository knowledge shared

Project instructions describe decisions that matter across tasks: where code belongs, how layers interact, and where to find project commands. Keep this knowledge in one place instead of repeating it in every prompt or custom agent. For your repository, replace the example paths and remove rules that don't address a recurring problem.

## Narrow guidance to the files that need it

The pattern targets API test files, such as tests/api/users.test.ts, rather than the handler in src/api/routes/users.ts. It is relative to the repository root, not the instructions directory. Use a scoped file when a part of your codebase needs guidance that would be distracting in the project-wide file.
