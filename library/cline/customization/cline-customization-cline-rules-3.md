---
title: "Rules: Conditional Rules"
category: customization
audience: agent
tags: ["cline"]
source_url: https://docs.cline.bot/customization/cline-rules.md
last_reviewed: 2026-11-25
verified_against: "docs.cline.bot snapshot 2026-11-25"
task: "Use Rules: Conditional Rules."
relates_to:
  - by-subject/cline/customization/cline-customization-cline-rules.md
  - by-subject/cline/customization/cline-customization-cline-rules-2.md
  - by-subject/cline/customization/cline-customization-cline-rules-4.md
---

# Rules

> Source: https://docs.cline.bot/customization/cline-rules.md · Verified against: docs.cline.bot snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Rules: Conditional Rules.

## Conditional Rules

Conditional rules let you scope rules to specific parts of your codebase. Rules activate only when you're working with matching files, keeping your context focused and relevant.

* Without conditionals: every rule loads for every request.
* With conditionals, rules activate only when your current files match their defined scope.

For example, documentation style rules should only appear when you're editing docs, not when you're writing application code or tests.

As your rule library grows, loading every rule for every request wastes context tokens and can dilute Cline's focus. Conditional rules solve this by giving Cline only the instructions that matter for the files you're actually touching. This means faster, more accurate responses. Your frontend rules won't compete for attention when you're deep in backend code, and your testing standards appear exactly when you're writing tests. It's the difference between handing someone an entire policy manual versus the one page they need right now.

## How It Works

Conditional rules use YAML frontmatter at the top of your rule files. When Cline processes a request, it gathers context from your current work (open files, visible tabs, mentioned paths, edited files), evaluates each rule's conditions, and activates matching rules.

> [!NOTE]
>
> When a conditional rule activates, you'll see a notification: "Conditional rules applied: workspace:frontend-rules.md"

## Writing Conditional Rules

Add YAML frontmatter to the top of any rule file in your .clinerules/ directory:

```yaml theme={"system"}
---
paths:
  - "src/components/**"
  - "src/hooks/**"
---

# React Component Guidelines

When creating or modifying React components:
- Use functional components with React hooks
- Extract reusable logic into custom React hooks
- Keep components focused on a single responsibility
```

The --- markers delimit the frontmatter. Everything after the closing --- is your rule content.

#### The paths Conditional

Currently, paths is the supported conditional. It takes an array of glob patterns:

```yaml theme={"system"}
---
paths:
  - "src/**"           # All files under src/
  - "*.config.js"      # Config files in root
  - "packages/*/src/"  # Monorepo package sources
---
```

Glob pattern syntax:

* * matches any characters except /
* ** matches any characters including / (recursive)
* ? matches a single character
* [abc] matches any character in the brackets
* {a,b} matches either pattern

| Pattern | Matches |
| - | - |
| src//*.ts | All TypeScript files under src/ |
| *.md | Markdown files in root only |
| /*.test.ts | Test files anywhere in the project |
| packages/{web,api}/** | Files in web or api packages |
| src/components/*.tsx | TSX files directly in components (not nested) |

#### Behavior Details

Multiple patterns: A rule activates if any pattern matches any file in your context.

```yaml theme={"system"}
---
paths:
  - "frontend/**"
  - "mobile/**"
---
# Activates when working in frontend OR mobile
```

No frontmatter: Rules without frontmatter are always active.

Empty paths array: paths: [] means the rule never activates. Use this to temporarily disable a rule.

Invalid YAML: If frontmatter can't be parsed, Cline fails open. The rule activates with raw content visible to help debugging.

## What Counts as "Current Context"

Cline evaluates rules based on:

1. Your message: File paths mentioned in your prompt (e.g., "update src/App.tsx")
2. Open tabs: Files currently open in your editor
3. Visible files: Files visible in your active editor panes
4. Edited files: Files Cline has created, modified, or deleted during the task
5. Pending operations: Files Cline is about to edit

Conditional rules can activate on your first message, when relevant files are open, or mid-task when Cline starts working with matching files.

> [!TIP]
>
> Be explicit about file paths in your prompts. "Update src/services/user.ts" reliably triggers path-based rules; "update the user service" may not.
