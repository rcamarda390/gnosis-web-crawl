---
title: "CI/CD YAML syntax reference: `rules` (cont. 7)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use CI/CD YAML syntax reference: `rules` (cont. 7)."
relates_to: ["gitlab-ci-yaml", "gitlab-ci-yaml-53", "gitlab-ci-yaml-55"]
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use CI/CD YAML syntax reference: `rules` (cont. 7).

## `rules` (cont. 7)

- The pattern matches any part of the path unless you anchor it. To match the full path,
  anchor the pattern with `\A` and `\z`.
- Anchor patterns with `\A` and `\z` instead of `^` and `$`. Git allows newlines in file paths,
  and `^` and `$` match at newline boundaries. A pattern like `^(?!docs/)` can match a crafted
  path that contains a newline, such as a file under `docs/` followed by a newline and another path.
- Unlike `rules:if`, which uses RE2, `rules:changes:regexp` uses [Ruby's native regular expression engine](https://docs.ruby-lang.org/en/3.3/Regexp.html).
- Lookahead and lookbehind are supported.
- To prevent ReDoS attacks, the pattern is bounded by two timeouts. Each single-path match
  has a 50 ms timeout, and evaluation across all paths has a 2-second total budget.
  If either timeout is exceeded, the pipeline fails with a configuration error.
- If the expanded pattern is longer than 255 characters, the pipeline fails with a
  configuration error.
- For performance reasons, if more than 50,000 files changed, the rule evaluates to `true`
  without running the pattern.
- You can combine `regexp:` with `compare_to:` to control which ref to compare against.

---

#### `rules:exists`

{{< history >}}

- Maximum number of checks against `exists` patterns or file paths [increased](https://gitlab.com/gitlab-org/gitlab/-/issues/227632) from 10,000 to 50,000 in GitLab 17.7.
- Support for directory paths [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/327485) in GitLab 18.2.

{{< /history >}}

Use `exists` to run a job when certain files or directories exist in the repository.

**Keyword type**: Job keyword. You can use it as part of a job or an [`include`](#include).

**Supported values**:

- An array of file or directory paths. Paths are relative to the project directory (`$CI_PROJECT_DIR`)
  and can't directly link outside it. File paths can use glob patterns and
  [CI/CD variables](../variables/where_variables_can_be_used.md#gitlab-ciyml-file).

## `rules` (cont. 8)

**Example of `rules:exists`**:

```yaml
job1:
  script: docker build -t my-image:$CI_COMMIT_REF_SLUG .
  rules:
    - exists:
        - Dockerfile

job2:
  variables:
    DOCKERPATH: "**/Dockerfile"
  script: docker build -t my-image:$CI_COMMIT_REF_SLUG .
  rules:
    - exists:
        - $DOCKERPATH
```

In this example:

- `job1` runs if a `Dockerfile` exists in the root directory of the repository.
- `job2` runs if a `Dockerfile` exists anywhere in the repository.

**Additional details**:
