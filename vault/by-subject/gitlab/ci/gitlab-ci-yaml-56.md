---
title: "CI/CD YAML syntax reference: `rules` (cont. 11)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use CI/CD YAML syntax reference: `rules` (cont. 11)."
relates_to: ["gitlab-ci-yaml", "gitlab-ci-yaml-55", "gitlab-ci-yaml-57"]
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use CI/CD YAML syntax reference: `rules` (cont. 11).

## `rules` (cont. 11)

- `exists:project`: A full project path, including namespace and group.
- `exists:ref`: Optional. The commit ref to use to search for the file. The ref can be a tag, branch name, or SHA. Defaults to the `HEAD` of the project when not specified.

**Example of `rules:exists:project`**:

```yaml
docker build:
  script: docker build -t my-image:$CI_COMMIT_REF_SLUG .
  rules:
    - exists:
        paths:
          - Dockerfile
        project: my-group/my-project
        ref: v1.0.0
```

In this example, the `docker build` job is only included when the `Dockerfile` exists in
the project `my-group/my-project` on the commit tagged with `v1.0.0`.

---

##### `rules:exists:regexp`

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/236982) in GitLab 19.2.

{{< /history >}}

Use `rules:exists:regexp` to match file paths in the repository using a Ruby regular expression
instead of glob patterns.

`regexp:` and `paths:` are mutually exclusive. Use exactly one per `rules:exists` block.

**Keyword type**: Job keyword. You can use it as part of a job or an [`include`](#include).

**Supported values**:

- A Ruby regular expression string. Maximum length is 255 characters.
  The pattern is matched against every file path in the repository.
  The rule is satisfied if at least one path matches.

CI/CD variables [are supported](../variables/where_variables_can_be_used.md#gitlab-ciyml-file).
Variables in the pattern are expanded before the pattern is matched. The 255-character limit
also applies to the expanded pattern.

**Example of `rules:exists:regexp`**:

```yaml
run-if-go-files-exist:
  script: go test ./...
  rules:
    - exists:
        regexp: '\.go$'
```

In this example, the job runs if any `.go` file exists anywhere in the repository.

**Additional details**:

## `rules` (cont. 12)

- The pattern matches any part of the path unless you anchor it. To match the full path,
  anchor the pattern with `\A` and `\z`.
- Anchor patterns with `\A` and `\z` instead of `^` and `$`. Git allows newlines in file paths,
  and `^` and `$` match at newline boundaries. A pattern like `^(?!docs/)` can match a crafted
  path that contains a newline, such as a file under `docs/` followed by a newline and another path.
- Unlike `rules:if`, which uses RE2, `rules:exists:regexp` uses [Ruby's native regular expression engine](https://docs.ruby-lang.org/en/3.3/Regexp.html).
- Lookahead and lookbehind are supported.
- To prevent ReDoS attacks, the pattern is bounded by two timeouts. Each single-path match
  has a 50 ms timeout, and evaluation across all paths has a 2-second total budget.
  If either timeout is exceeded, the pipeline fails with a configuration error.
- If the expanded pattern is longer than 255 characters, the pipeline fails with a
  configuration error.
- For performance reasons, if the repository contains more than 50,000 files, the rule
  evaluates to `true` without running the pattern.
- You can combine `regexp:` with `project:` and `ref:` to search in a different project.

---

#### `rules:when`

Use `rules:when` alone or as part of another rule to control conditions for adding
a job to a pipeline. `rules:when` is similar to [`when`](#when), but with slightly
different input options.

If a `rules:when` rule is not combined with `if`, `changes`, or `exists`, it always matches
if reached when evaluating a job's rules.

**Keyword type**: Job-specific. You can use it only as part of a job.

**Supported values**:
