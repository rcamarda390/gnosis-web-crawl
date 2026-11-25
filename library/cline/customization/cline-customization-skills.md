---
title: "Skills"
category: customization
audience: agent
tags: ["cline"]
source_url: https://docs.cline.bot/customization/skills.md
last_reviewed: 2026-11-25
verified_against: "docs.cline.bot snapshot 2026-11-25"
task: "Use Skills."
relates_to:
  - by-subject/cline/customization/cline-customization-skills-2.md
---

# Skills

> Source: https://docs.cline.bot/customization/skills.md · Verified against: docs.cline.bot snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Skills.

> Modular instruction sets that extend Cline's capabilities for specific tasks.

Skills are modular instruction sets that extend Cline's capabilities for specific tasks. Each skill packages detailed guidance, processes, and optional resources that Cline loads only when relevant to your request.

Install multiple skills and Cline only loads what it needs. A deployment skill stays dormant until you ask about deploying. Unlike [rules](by-subject/cline/customization/cline-customization-cline-rules.md) (which are always active), skills load on-demand so they don't consume context when you're working on something unrelated.

> [!NOTE]
>
> Manage skills from the Skills menu: click the scale icon at the bottom of the Cline panel, to the left of the model selector, then switch to the Skills tab.

## How Skills Work

Skills use progressive loading to maximize efficiency:

| Level | When Loaded | Token Cost | Content |
| - | - | - | - |
| Metadata | Always (at startup) | \~100 tokens per skill | name and description from YAML frontmatter |
| Instructions | When skill is triggered | Under 5k tokens | SKILL.md body with instructions and guidance |
| Resources | As needed | Effectively unlimited | Bundled files accessed via read_files or executed scripts |

When you send a message, Cline sees a list of available skills with their descriptions. If your request matches a skill's description, Cline activates it using the skills tool, which loads the full instructions from SKILL.md.

## Triggering Skills with Slash Commands

You can also invoke enabled skills explicitly from the chat input using slash commands.

1. Type / in chat to open command suggestions.
2. Select the skill command you want to run (for example, /aws-deploy).
3. Cline triggers that skill and loads its SKILL.md instructions.

This is useful when you want to force a specific skill immediately instead of waiting for auto-matching based on description.

## Skill Structure

Every skill is a directory containing a SKILL.md file with YAML frontmatter.

```text title="Skill directory structure" theme={"system"}
my-skill/
├── SKILL.md          # Required: main instructions
├── docs/             # Optional: additional documentation
│   └── advanced.md
└── scripts/          # Optional: utility scripts
    └── helper.sh
```

The SKILL.md file has two parts: metadata and instructions.

```markdown title="SKILL.md" theme={"system"}
---
name: my-skill
description: Brief description of what this skill does and when to use it.
---

# My Skill

Detailed instructions for Cline to follow when this skill is activated.

## Steps
1. First, do this
2. Then do that
3. For advanced usage, see [advanced.md](docs/advanced.md)
```

Required fields:

* name must exactly match the directory name
* description tells Cline when to use this skill (max 1024 characters)
