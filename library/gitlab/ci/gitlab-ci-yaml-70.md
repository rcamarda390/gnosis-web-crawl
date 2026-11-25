---
title: "CI/CD YAML syntax reference: variables:expand"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: variables:expand."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-69.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: variables:expand.

## variables:expand

Use the expand keyword to configure a variable to be expandable or not.

Keyword type: You can use this keyword with both default and job variables.

Supported values:

- true (default): The variable is expandable.
- false: The variable is not expandable.

Example of variables:expand:

```yaml
variables:
  VAR1: value1
  VAR2: value2 $VAR1
  VAR3:
    value: value3 $VAR1
    expand: false
```

- The result of VAR2 is value2 value1.
- The result of VAR3 is value3 $VAR1.

Additional details:

- The expand keyword can only be used with default and job variables keywords.
  You can't use it with rules:variables or workflow:rules:variables.
