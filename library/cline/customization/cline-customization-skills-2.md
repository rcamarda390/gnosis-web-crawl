---
title: "Skills: Creating a Skill"
category: customization
audience: agent
tags: ["cline"]
source_url: https://docs.cline.bot/customization/skills.md
last_reviewed: 2026-11-25
verified_against: "docs.cline.bot snapshot 2026-11-25"
task: "Use Skills: Creating a Skill."
relates_to:
  - by-subject/cline/customization/cline-customization-skills.md
  - by-subject/cline/customization/cline-customization-skills-3.md
---

# Skills

> Source: https://docs.cline.bot/customization/skills.md · Verified against: docs.cline.bot snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Skills: Creating a Skill.

## Creating a Skill

1. Open the Skills menu

Click the scale icon at the bottom of the Cline panel, to the left of the model selector. Switch to the Skills tab.

2. Create a new skill

Click "New skill..." and enter a name for your skill (e.g., aws-deploy). Cline creates a skill directory with a template SKILL.md file.

3. Write your skill instructions

Edit the SKILL.md file:

* Update the description field to specify when this skill should trigger
* Add detailed instructions in the body
* Optionally add supporting files in docs/, templates/, or scripts/ subdirectories

You can also create skills manually by creating the directory structure in your file system. Place skill directories in .cline/skills/ (workspace) or ~/.cline/skills/ (global) and Cline will detect them automatically.

Put the important information first in your SKILL.md. Cline reads the file sequentially, so front-load the common cases. Use clear section headers like "## Error Handling" or "## Configuration" so Cline can scan for relevant sections.

### Toggling Skills

Every skill has a toggle to enable or disable it. This lets you control which skills are active without deleting the skill directory. Skills are enabled by default when discovered.

For example, you might disable a CI/CD skill when working on local development, or enable a client-specific skill only when working on that client's project.

## Writing Your SKILL.md

### Naming Conventions

The skill name appears in the name field and must match the directory name exactly. Use lowercase with hyphens (kebab-case) and be descriptive about what the skill does.

Good names:

* aws-cdk-deploy
* pr-review-checklist
* database-migration
* api-client-generator

Avoid:

* aws (too vague)
* my_skill (underscores, not descriptive)
* DeployToAWS (use kebab-case, not PascalCase)
* misc-helpers (too generic)

### Writing Effective Descriptions

The description determines when Cline activates the skill. A vague description means the skill won't trigger when you expect it to.

Good descriptions are specific and actionable:

```yaml theme={"system"}
description: Deploy applications to AWS using CDK. Use when deploying, updating infrastructure, or managing AWS resources.

description: Generate release notes from git commits. Use when preparing releases, writing changelogs, or summarizing recent changes.

description: Analyze CSV and Excel data files. Use when exploring datasets, generating statistics, or creating visualizations from tabular data.
```

Weak descriptions leave too much ambiguity:

```yaml theme={"system"}
description: Helps with AWS stuff.

description: Data analysis helper.

description: Useful for releases.
```

Start with what the skill does (action verbs), include trigger phrases users might say, and mention specific file types, tools, or domains. Test your descriptions by trying different phrasings of requests to see if the skill triggers.

### Keeping Skills Focused

Keep SKILL.md under 5k tokens. If your skill needs more content, split it into separate files in a docs/ directory and reference them from the main instructions. Cline loads referenced files only when needed.

Include real examples. Show what commands to run, what output to expect, and what the result should look like. Abstract instructions are harder to follow than concrete examples.

## Where Skills Live

Skills can be stored globally or in a project workspace. See [What Goes Where?](https://docs.cline.bot/getting-started/config.md#what-goes-where) for guidance on when to use each.

Project skills:

* .cline/skills/ (recommended)
* .clinerules/skills/
* .claude/skills/

Global skills:

* ~/.cline/skills/ (macOS/Linux)
* C:\Users\USERNAME\.cline\skills\ (Windows)

When a global skill and project skill have the same name, the global skill takes precedence. This lets you keep general-purpose skills globally while using project-specific skills in .cline/skills/ so the whole team can use them.

Version control your project skills by committing .cline/skills/. Your team can share, review, and improve them together.
