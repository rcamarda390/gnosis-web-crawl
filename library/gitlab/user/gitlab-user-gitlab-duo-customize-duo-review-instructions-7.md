---
title: "Customize review instructions for GitLab Duo: Use case examples (cont. 5)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo/customize_duo/review_instructions
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Customize review instructions for GitLab Duo: Use case examples (cont. 5)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-customize-duo-review-instructions.md
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-customize-duo-review-instructions-6.md
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-customize-duo-review-instructions-8.md
---

# Customize review instructions for GitLab Duo

> Source: https://docs.gitlab.com/user/gitlab_duo/customize_duo/review_instructions · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Customize review instructions for GitLab Duo: Use case examples (cont. 5).

## Use case examples (cont. 5)

```yaml
instructions:
  - name: SQL Style Guide
    fileFilters:
      - "**/*.sql"
    instructions: |
      1. Use uppercase for SQL keywords (SELECT, FROM, WHERE, JOIN)
      2. Always specify column names explicitly instead of using SELECT *
      3. For PostgreSQL use SERIAL/RETURNING, for MySQL use AUTO_INCREMENT, for Oracle use SEQUENCE
      4. For NoSQL (MongoDB) use proper indexing and aggregation pipelines to avoid N+1 queries
      5. Document database-specific features and expected performance characteristics
      6. Use proper indentation for complex queries and subqueries
```

VHDL:

```yaml
instructions:
  - name: VHDL Style Guide
    fileFilters:
      - "**/*.vhd"
      - "**/*.vhdl"
    instructions: |
      1. Follow IEEE VHDL coding standards
      2. Use meaningful signal and entity names with clear prefixes
      3. Document all entities, architectures, and processes with comments
      4. Use synchronous design practices with proper clock and reset handling
      5. Avoid combinational loops and ensure proper timing constraints
```

Configuration files:

```yaml
instructions:
  - name: Configuration Files
    fileFilters:
      - "*.yaml"
      - "*.yml"
      - "*.json"
      - "config/**/*"
      - "!.gitlab/**/*"
    instructions: |
      1. Do not include sensitive data (passwords, API keys)
      2. Use environment variables for environment-specific values
      3. Document all configuration options
      4. Validate configuration schema if possible
```

Infrastructure-as-Code:
