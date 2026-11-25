---
title: "Rules: Practical Examples"
category: customization
audience: agent
tags: ["cline"]
source_url: https://docs.cline.bot/customization/cline-rules.md
last_reviewed: 2026-11-25
verified_against: "docs.cline.bot snapshot 2026-11-25"
task: "Use Rules: Practical Examples."
relates_to:
  - by-subject/cline/customization/cline-customization-cline-rules.md
  - by-subject/cline/customization/cline-customization-cline-rules-3.md
---

# Rules

> Source: https://docs.cline.bot/customization/cline-rules.md · Verified against: docs.cline.bot snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Rules: Practical Examples.

## Practical Examples

Copy these patterns and adapt them to your project structure.

#### Frontend vs Backend Rules

Keep frontend and backend rules separate to avoid noise. Frontend rules only load when working with UI code, backend rules only load when working with API or service code.

```yaml theme={"system"}
# .clinerules/frontend.md
---
paths:
  - "src/components/**"
  - "src/pages/**"
  - "src/hooks/**"
---

# Frontend Guidelines

- Use Tailwind CSS for styling
- Prefer server components where possible
- Keep client components small and focused
```

```yaml theme={"system"}
# .clinerules/backend.md
---
paths:
  - "src/api/**"
  - "src/services/**"
  - "src/db/**"
---

# Backend Guidelines

- Use dependency injection for services
- All database queries go through repositories
- Return typed errors, not thrown exceptions
```

#### Test File Rules

Enforce testing standards automatically. This rule activates only when you're writing or modifying tests, so testing guidance appears exactly when you need it.

```yaml theme={"system"}
# .clinerules/testing.md
---
paths:
  - "**/*.test.ts"
  - "**/*.spec.ts"
  - "**/__tests__/**"
---

# Testing Standards

- Use descriptive test names: "should [expected behavior] when [condition]"
- One assertion per test when possible
- Mock external dependencies, not internal modules
- Use factories for test data, not fixtures
```

#### Documentation Rules

Apply documentation standards only when editing docs. Prevents style rules from cluttering your context when you're writing code.

```yaml theme={"system"}
# .clinerules/docs.md
---
paths:
  - "docs/**"
  - "**/*.md"
  - "**/*.mdx"
---

# Documentation Guidelines

- Use sentence case for headings
- Include code examples for all features
- Keep paragraphs short (3-4 sentences max)
- Link to related documentation
```

## Combining with Rule Toggles

Conditional rules work alongside the rule toggle UI. Toggle off a conditional rule to disable it entirely (it won't activate even if paths match). Toggle on to let it activate when conditions are met.

This provides two levels of control: manual toggles and automatic condition-based activation.

## Tips for Effective Conditional Rules

Start Broad, Then Narrow. Begin with broader patterns and refine as you learn what works:

```yaml theme={"system"}
# Start here
paths:
  - "src/**"

# Then narrow down
paths:
  - "src/features/auth/**"
```

Use Descriptive Filenames. Name your rule files to indicate their scope:

```text theme={"system"}
.clinerules/
├── api-endpoints.md      # Rules for API code
├── database-models.md    # Rules for DB layer
├── react-components.md   # Rules for React
└── universal.md          # No frontmatter = always active
```

Keep Universal Rules Separate. Put always-on rules (coding standards, project conventions) in files without frontmatter. Reserve conditional rules for context-specific guidance.

Test Your Patterns. Not sure if a pattern matches? Create a simple test rule:

```yaml theme={"system"}
---
paths:
  - "your/pattern/here/**"
---
TEST: This rule should activate for your/pattern/here files.
```

Then work with a file in that path and check if you see the activation notification.

## Troubleshooting Conditional Rules

Rule not activating:

* Check that file paths in your context match the glob pattern
* Verify the rule is toggled on in the rules panel
* Ensure YAML frontmatter has proper --- delimiters

Rule activating unexpectedly:

* Review glob patterns. ** is recursive and may match more than intended
* Check for open files that match the pattern
* File paths mentioned in your message also count as context

Frontmatter showing in output:

* YAML couldn't be parsed
* Check for syntax errors (unquoted special characters, improper indentation)
