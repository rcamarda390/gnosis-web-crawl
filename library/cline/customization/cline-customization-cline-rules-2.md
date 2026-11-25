---
title: "Rules: Creating Rules"
category: customization
audience: agent
tags: ["cline"]
source_url: https://docs.cline.bot/customization/cline-rules.md
last_reviewed: 2026-11-25
verified_against: "docs.cline.bot snapshot 2026-11-25"
task: "Use Rules: Creating Rules."
relates_to:
  - by-subject/cline/customization/cline-customization-cline-rules.md
  - by-subject/cline/customization/cline-customization-cline-rules-3.md
---

# Rules

> Source: https://docs.cline.bot/customization/cline-rules.md · Verified against: docs.cline.bot snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Rules: Creating Rules.

## Creating Rules

1. Open the Rules menu

Click the scale icon at the bottom of the Cline panel, to the left of the model selector.

2. Create a new rule file

Click "New rule file..." and enter a filename (e.g., coding-standards). The file will be created with a .md extension.

3. Write your rule

Add your instructions in markdown format. Keep each rule file focused on a single concern.

You can also use the [/newrule slash command](https://docs.cline.bot/core-workflows/using-commands#newrule) to have Cline create a rule interactively.

### Toggling Rules

Every rule has a toggle to enable or disable it. This gives you fine-grained control over which rules apply to your current task without deleting the rule file.

For example, you might have a strict testing rule that you want to disable when prototyping, or a client-specific rule you only need when working on that client's features.

## Writing Effective Rules

### Structure

Rules work best when they're scannable and specific. Use markdown structure to organize instructions:

```markdown theme={"system"}
# Rule Title

Brief context about why this rule exists (optional but helpful).

## Category 1
- Specific instruction
- Another instruction with example: `like this`
- Reference to file: see /src/utils/example.ts

## Category 2
- More instructions
- Include the "why" when it's not obvious
```

Cline reads rules as context, so formatting matters. Headers help Cline understand the scope of each instruction. Bullet points make individual requirements clear. Code examples show exactly what you want.

### Best Practices

Be specific, not vague. "Use descriptive variable names" is too broad. "Use camelCase for variables, PascalCase for classes, UPPER\_SNAKE for constants" gives Cline something concrete to follow.

Include the why. When a rule might seem arbitrary, explain the reason. "Don't modify files in /legacy (this code is scheduled for removal in Q2)" helps Cline make better decisions in edge cases.

Point to examples. If your codebase already demonstrates the pattern you want, reference it. "Follow the error handling pattern in /src/utils/errors.ts" is more effective than describing the pattern from scratch.

Keep rules current. Outdated rules confuse Cline and waste context. If a constraint no longer applies, remove it. If your tech stack changes, update the rules.

One concern per file. Split rules by topic: coding.md for style, testing.md for test requirements, architecture.md for structural decisions. This makes it easy to toggle specific rules on or off.

> [!WARNING]
>
> Rules consume context tokens. Avoid lengthy explanations or pasting entire style guides. Keep rules concise and link to external documentation when detailed reference is needed.

## Example

```markdown theme={"system"}
# Project Guidelines

## Code Style
- Use TypeScript for all new files
- Prefer composition over inheritance
- Use repository pattern for data access
- Follow error handling pattern in /src/utils/errors.ts

## Documentation
- Update relevant docs when modifying features
- Keep README.md in sync with new capabilities

## Testing
- Unit tests required for business logic
- Integration tests for API endpoints
- E2E tests for critical user flows
```
