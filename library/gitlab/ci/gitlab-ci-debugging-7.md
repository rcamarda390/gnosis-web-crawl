---
title: "Debugging CI/CD pipelines: config should be an array of hashes error message"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/debugging
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Debugging CI/CD pipelines: config should be an array of hashes error message."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-debugging.md
  - by-subject/gitlab/ci/gitlab-ci-debugging-6.md
---

# Debugging CI/CD pipelines

> Source: https://docs.gitlab.com/ci/debugging · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Debugging CI/CD pipelines: config should be an array of hashes error message.

## config should be an array of hashes error message

You might see an error similar to the following when using multiple [!reference tags](https://docs.gitlab.com/ci/yaml/yaml_optimization.md#reference-tags) in an array:

```plaintext
This GitLab CI configuration is invalid: jobs:my_job_name:parallel:matrix config should be an array of hashes.
```

While the script, rules, and stages keywords support using multiple reference tags, other keywords expecting an array do not.
You can [use nesting to work around this limitation](https://gitlab.com/gitlab-org/gitlab/-/issues/439828#note_1918858137),
or use [YAML anchors](https://docs.gitlab.com/ci/yaml/yaml_optimization.md#anchors) instead.

## Error: jobs:<job-name> config should contain either a trigger or a needs:pipeline.

This error can happen when a job in your .gitlab-ci.yml uses the needs keyword,
but does not use the script: or trigger: keywords.

Every job must use either the script or the trigger keywords, so add the appropriate
keyword to any jobs not using either.

## Error: config contains unknown keys: <key-name>

You might get an error similar to <keyword> config contains unknown keys: <key-name>.

This error message can be caused by several issues:

- A typo in a keyword, for example imag (invalid) instead of image (valid).
- Incorrect spacing or indentation for a keyword or job.

For example:

```yaml
test-job:
  artifacts:
    path:        # This is a typo, it should be `paths`
      - test
    image: test  # This indentation is incorrect, it should be at the same level as `script`.
  script:
    - echo
```
