---
title: "Rules"
category: customization
audience: agent
tags: ["cline"]
source_url: https://docs.cline.bot/customization/cline-rules.md
last_reviewed: 2026-11-25
verified_against: "docs.cline.bot snapshot 2026-11-25"
task: "Use Rules."
relates_to:
  - by-subject/cline/customization/cline-customization-cline-rules-2.md
---

# Rules

> Source: https://docs.cline.bot/customization/cline-rules.md · Verified against: docs.cline.bot snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Rules.

> Define specific instructions and coding standards for Cline.

Rules are markdown files that provide persistent instructions across all conversations. Instead of repeating the same preferences every time you start a new task, rules let you define them once and have Cline follow them automatically.

Use rules when you want Cline to:

* Follow your team's coding standards (naming conventions, file organization, error handling patterns)
* Understand project-specific context (tech stack, architecture decisions, dependencies)
* Apply consistent documentation or testing requirements
* Remember constraints like "don't modify files in /legacy" or "always use TypeScript"

> [!TIP]
>
> New to Rules? Watch [Cline Rules Explained](https://youtu.be/xQwsy2vkK5M) to see them in action.

## Supported Rule Types

Cline recognizes rules from multiple sources, so you can use existing rule files from other tools:

| Rule Type | Location | Description |
| - | - | - |
| Cline Rules | .clinerules/, .cline/rules/ | Supported workspace rule directories |
| Cursor Rules | .cursorrules | Automatically detected |
| Windsurf Rules | .windsurfrules | Automatically detected |
| AGENTS.md | AGENTS.md, ~/.agents/AGENTS.md | [Standard format](https://agents.md/) for cross-tool compatibility |

All detected rule types appear in the Rules panel, where you can toggle them individually.

## Where Rules Live

Rules can be stored in two locations: your project workspace or globally on your system.

Workspace rules go in .clinerules/ or .cline/rules/ at your project root. Both layouts are supported by VS Code, Desktop, and the CLI. Use these for team standards, project-specific constraints, and anything you want to share with collaborators via version control.

Global rules go in your system's Cline Rules directory. Use these for personal preferences that apply across all projects. Cline also reads cross-tool global AGENTS instructions from ~/.agents/AGENTS.md.

```text theme={"system"}
your-project/
├── .clinerules/              # Workspace rules
│   ├── coding.md             # Coding standards
│   ├── testing.md            # Test requirements
│   └── architecture.md       # Structural decisions
├── src/
└── ...
```

The example uses .clinerules/; you can put the same rule files in .cline/rules/ instead. Both directories are searched when present, so you do not need to copy rules into both locations. The VS Code Rules panel still creates new workspace rules in .clinerules/.

Cline processes rule files inside either directory, combining them into a unified set of rules. Numeric prefixes (like 01-coding.md) help organize files but are optional.

When both workspace and global rules exist, Cline combines them. Workspace rules take precedence when they conflict with global rules. See [Configuration Directory Layout](https://docs.cline.bot/getting-started/config.md#configuration-directory-layout) for every location Cline reads.

### Global Rules Directory

| Operating System | Default Location |
| - | - |
| Windows | Documents\Cline\Rules |
| macOS | ~/Documents/Cline/Rules |
| Linux/WSL | ~/Documents/Cline/Rules |

> [!NOTE]
>
> Cline also searches ~/.cline/rules and ~/Cline/Rules for global rules. On Windows, it checks Documents\Cline\Rules under the OneDrive directories configured by OneDrive, OneDriveConsumer, and OneDriveCommercial.
