---
title: "Customize review instructions for GitLab Duo: Best practices"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo/customize_duo/review_instructions
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Customize review instructions for GitLab Duo: Best practices."
relates_to: ["gitlab-user-gitlab-duo-customize-duo-review-instructions", "gitlab-user-gitlab-duo-customize-duo-review-instructions-3", "gitlab-user-gitlab-duo-customize-duo-review-instructions-5"]
---

# Customize review instructions for GitLab Duo

> Source: https://docs.gitlab.com/user/gitlab_duo/customize_duo/review_instructions · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Customize review instructions for GitLab Duo: Best practices.

## Best practices

When writing custom review instructions:

- Be specific and actionable.
- Number your instructions for clarity.
- Focus on the most important standards.
- Explain the "why" when helpful.
- Start with straightforward instructions, and add complexity as needed.
- Write instructions as guidance, not mandates. Instructions are hints that
  shape review behavior, not policies that GitLab Duo is required to follow. Avoid
  wording like "always flag" or "never allow". This phrasing can mislead collaborators into thinking the behavior is guaranteed.

For example:

```yaml
instructions: |
  1. All public functions must include docstrings with parameter descriptions
  2. Use parameterized queries to prevent SQL injection
  3. Validate user input before processing (check type, length, format)
  4. Include error handling for all external API calls
  5. Avoid hardcoded credentials - use environment variables
```

For language-specific examples, see the [use case examples](#use-case-examples).

## File pattern reference

Use glob patterns in `fileFilters` to target specific files.

For example, for a project that contains Ruby files:

| Pattern | Match |
| --- | --- |
| `**/*.rb`       | All Ruby files in any directory |
| `*.rb`          | Ruby files in root directory only |
| `lib/**/*.rb`   | Ruby files in the `lib` directory and its subdirectories |
| `!**/*.test.rb` | Exclude all Ruby test files |
| `!spec/**/*.rb` | Exclude all Ruby files in the `spec` directory and its subdirectories |
| `!tests/**/*`   | Exclude all files in the `tests` directory and its subdirectories |
| `**/*.{js,jsx}` | JavaScript and JSX files in all directories (GitLab 19.1 and later) |

The following example shows the difference between `**/*.rb` and `*.rb`:

```plaintext
project/
├── app.rb              ← matched by both *.rb and **/*.rb
├── lib/
│   └── helper.rb       ← matched only by **/*.rb
└── app/
    └── models/
        └── user.rb     ← matched only by **/*.rb
```

- `*.rb` would only match app.rb
- `**/*.rb` would match all three files

For the `mr-review-instructions.yaml` file, `**/*.rb` ensures that review instructions
apply to Ruby files anywhere in the project structure, not just the root directory.

## Use case examples

<!-- 2025-11-12 Use case examples are maintained by DevRel, @dnsmichi
Inspired by the reference in <https://gitlab.com/gitlab-da/use-cases/ai/gitlab-duo-agent-platform/demo-environments/tanuki-iot-platform/-/blob/main/.gitlab/duo/mr-review-instructions.yaml?ref_type=heads>
-->

{{< tabs >}}

{{< tab title="Assembly" >}}

```yaml
instructions:
  - name: Assembly Style Guide
    fileFilters:
      - "**/*.asm"
      - "**/*.s"
      - "**/*.S"
    instructions: |
      1. Document the target architecture (x86-64, ARM, RISC-V, AVR, etc.) at the top
      2. Use meaningful labels and comment all non-obvious instructions
      3. Document register usage and calling conventions
      4. Align code sections properly for readability
      5. Include memory layout and stack usage documentation
```

{{< /tab >}}

{{< tab title="C" >}}

```yaml
instructions:
  - name: C Style Guide
    fileFilters:
      - "**/*.c"
      - "**/*.h"
    instructions: |
      1. goto is not allowed
      2. Avoid using global variables
      3. Use meaningful variable names
      4. Add comments for complex logic
```

{{< /tab >}}

{{< tab title="C++" >}}

```yaml
instructions:
  - name: C++ Style Guide
    fileFilters:
      - "**/*.cpp"
      - "**/*.{h,hpp}"
    instructions: |
      1. Ensure all methods have proper documentation
      2. Use smart pointers for dynamic memory management
      3. Avoid raw pointers
```

{{< /tab >}}

{{< tab title="C#" >}}

```yaml
instructions:
  - name: C# Style Guide
    fileFilters:
      - "**/*.cs"
    instructions: |
      1. Follow Microsoft C# coding conventions
      2. Use XML documentation comments for public APIs
      3. Prefer async/await for asynchronous operations
      4. Use nullable reference types appropriately
      5. Follow .NET naming conventions (PascalCase for public members)
```

{{< /tab >}}

{{< tab title="COBOL" >}}
