---
title: ".clineignore (deprecate soon): The hook script (cont. 5)"
category: customization
audience: agent
tags: ["cline"]
source_url: https://docs.cline.bot/customization/clineignore.md
last_reviewed: 2026-11-25
verified_against: "docs.cline.bot snapshot 2026-11-25"
task: "Use .clineignore (deprecate soon): The hook script (cont. 5)."
relates_to:
  - by-subject/cline/customization/cline-customization-clineignore.md
  - by-subject/cline/customization/cline-customization-clineignore-3.md
---

# .clineignore (deprecate soon)

> Source: https://docs.cline.bot/customization/clineignore.md · Verified against: docs.cline.bot snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use .clineignore (deprecate soon): The hook script (cont. 5).

## The hook script (cont. 5)

The .clineignore file tells Cline which files and directories to skip when analyzing your codebase. It works like .gitignore: create a file named .clineignore in your project root, add patterns for files you want excluded, and Cline will ignore them.

## Why It Matters

Without a .clineignore, Cline may load your entire project into context, including dependencies, build artifacts, and generated files. This wastes tokens, increases costs, and can push useful context out of the window.

Adding a .clineignore can cut your starting context from 200k+ tokens to under 50k. That means faster responses, lower costs, and the ability to use smaller, cheaper models effectively.

## Creating a .clineignore

Create a file named .clineignore in your project root:

```text theme={"system"}
# Dependencies
node_modules/
**/node_modules/

# Build outputs
/build/
/dist/
/.next/
/out/

# Testing artifacts
/coverage/

# Environment variables
.env
.env.*

# Large data files
*.csv
*.xlsx
*.sqlite

# Generated/minified code
*.min.js
*.map
```

## Pattern Syntax

.clineignore uses the same pattern syntax as .gitignore:

| Pattern | Matches |
| - | - |
| node_modules/ | The node_modules directory |
| **/node_modules/ | node_modules at any depth |
| *.csv | All CSV files |
| /build/ | The build directory at the project root only |
| *.env.* | Files like .env.local, .env.production |
| !important.csv | Exception: do not ignore this file |

Lines starting with # are comments. Blank lines are ignored.

## What to Exclude

Start with these categories and adjust for your project:

Almost always exclude:

* Package manager directories (node_modules/, vendor/, .venv/)
* Build outputs (dist/, build/, .next/, out/)
* Coverage reports (coverage/)
* Lock files if large (package-lock.json, yarn.lock)

Exclude if present:

* Large data files (.csv, .xlsx, .sqlite, .parquet)
* Binary assets (images, fonts, videos)
* Generated code (API clients, protobuf outputs, minified bundles)
* Environment files with secrets (.env, .env.local)

Keep accessible:

* Source code you actively work on
* Configuration files Cline needs to understand (tsconfig.json, package.json)
* Documentation and READMEs
* Test files (Cline often needs these for context)

## How It Works

When Cline scans your project to build context, it checks each file path against your .clineignore patterns. Matching files are excluded from:

* The file listing Cline sees when starting a task
* Automatic context gathering during conversations
* Search results when Cline looks for relevant code

As noted above, explicit [@ mentions](https://docs.cline.bot/core-workflows/working-with-files.md) still bypass these rules — for example, @/node_modules/some-package/index.js reads that file even though node_modules/ is ignored. Ignore rules control automatic loading, not explicit access.

> [!NOTE]
>
> .clineignore is separate from .gitignore. Files tracked by Git but irrelevant to Cline (like large test fixtures or data files) should go in .clineignore even if they're not in .gitignore.

## Tips

* Check your token usage in the task header after adding a .clineignore. The difference is often dramatic.
* If Cline seems to be missing context about a file, check whether it's being excluded by your ignore patterns.
* For monorepos or multi-root workspaces, each workspace root can have its own .clineignore. See [Multi-Root Workspaces](https://docs.cline.bot/features/multiroot-workspace.md) for details.

## Related

* [Cline Rules](by-subject/cline/customization/cline-customization-cline-rules.md) - Define persistent instructions for Cline
* [Task Management](https://docs.cline.bot/core-workflows/task-management#context-window) - Understand how context windows work
* [Auto-Compact](https://docs.cline.bot/features/auto-compact) - Automatic context compression during long tasks
