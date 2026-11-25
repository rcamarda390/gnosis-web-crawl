---
title: "CI/CD YAML syntax reference: rules (cont. 6)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: rules (cont. 6)."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-51.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-53.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: rules (cont. 6).

## rules (cont. 6)

- You can use rules:changes:compare_to to [skip a job if the branch is empty](https://docs.gitlab.com/jobs/job_rules.md#skip-jobs-if-the-branch-is-empty).

##### rules:changes:regexp

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/236982) in GitLab 19.2.

Use rules:changes:regexp to match changed file paths using a Ruby regular expression
instead of glob patterns.

regexp: and paths: are mutually exclusive. Use exactly one per rules:changes block.

Keyword type: Job keyword. You can use it only as part of a job.

Supported values:

- A Ruby regular expression string. Maximum length is 255 characters.
  The pattern is matched against each changed file path.
  The rule is satisfied if at least one path matches.

CI/CD variables [are supported](https://docs.gitlab.com/variables/where_variables_can_be_used.md#gitlab-ciyml-file).
Variables in the pattern are expanded before the pattern is matched. The 255-character limit
also applies to the expanded pattern.

Example of rules:changes:regexp:

```yaml
backend-tests:
  script: rspec
  rules:
    - if: $CI_PIPELINE_SOURCE == "merge_request_event"
      changes:
        regexp: '\A(?!docs/).*'
```

In this example, backend-tests runs when at least one changed file is outside the docs/ directory.

Additional details:

## rules (cont. 7)

- The pattern matches any part of the path unless you anchor it. To match the full path,
  anchor the pattern with \A and \z.
- Anchor patterns with \A and \z instead of ^ and $. Git allows newlines in file paths,
  and ^ and $ match at newline boundaries. A pattern like ^(?!docs/) can match a crafted
  path that contains a newline, such as a file under docs/ followed by a newline and another path.
- Unlike rules:if, which uses RE2, rules:changes:regexp uses [Ruby's native regular expression engine](https://docs.ruby-lang.org/en/3.3/Regexp.html).
- Lookahead and lookbehind are supported.
- To prevent ReDoS attacks, the pattern is bounded by two timeouts. Each single-path match
  has a 50 ms timeout, and evaluation across all paths has a 2-second total budget.
  If either timeout is exceeded, the pipeline fails with a configuration error.
- If the expanded pattern is longer than 255 characters, the pipeline fails with a
  configuration error.
- For performance reasons, if more than 50,000 files changed, the rule evaluates to true
  without running the pattern.
- You can combine regexp: with compare_to: to control which ref to compare against.

#### rules:exists

- Maximum number of checks against exists patterns or file paths [increased](https://gitlab.com/gitlab-org/gitlab/-/issues/227632) from 10,000 to 50,000 in GitLab 17.7.
- Support for directory paths [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/327485) in GitLab 18.2.

Use exists to run a job when certain files or directories exist in the repository.

Keyword type: Job keyword. You can use it as part of a job or an include.

Supported values:

- An array of file or directory paths. Paths are relative to the project directory ($CI_PROJECT_DIR)
  and can't directly link outside it. File paths can use glob patterns and
  [CI/CD variables](https://docs.gitlab.com/variables/where_variables_can_be_used.md#gitlab-ciyml-file).

Example of rules:exists:

## rules (cont. 8)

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

- job1 runs if a Dockerfile exists in the root directory of the repository.
- job2 runs if a Dockerfile exists anywhere in the repository.

Additional details:
