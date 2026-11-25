---
title: "CI/CD YAML syntax reference: include (cont. 6)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: include (cont. 6)."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-5.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-7.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: include (cont. 6).

## include (cont. 6)

```yaml
# File sourced from the GitLab template collection
include:
  - template: Auto-DevOps.gitlab-ci.yml
```

Multiple include:template files:

```yaml
include:
  - template: Android-Fastlane.gitlab-ci.yml
  - template: Auto-DevOps.gitlab-ci.yml
```

Additional details:

- All templates can be viewed in [lib/gitlab/ci/templates](https://gitlab.com/gitlab-org/gitlab/-/tree/master/lib/gitlab/ci/templates).
  Not all templates are designed to be used with include:template, so check template
  comments before using one.
- All [nested includes](https://docs.gitlab.com/ci/includes.md#use-nested-includes) are executed without context as a public user,
  so you can only include public projects or templates. No variables are available in the include section of nested includes.

#### include:inputs

- [Made generally available](https://gitlab.com/gitlab-com/www-gitlab-com/-/merge_requests/134062) in GitLab 17.0.

Use include:inputs to set the values for input parameters when the included configuration
uses spec:inputs and is added to the pipeline.

Keyword type: Global keyword.

Supported values: A string, numeric value, or boolean.

Example of include:inputs:

```yaml
include:
  - local: 'custom_configuration.yml'
    inputs:
      website: "My website"
```

In this example:

- The configuration contained in custom_configuration.yml is added to the pipeline,
  with a website input set to a value of My website for the included configuration.

Additional details:

- If the included configuration file uses spec:inputs:type,
  the input value must match the defined type.
- If the included configuration file uses spec:inputs:options,
  the input value must match one of the listed options.

Related topics:

- [Set input values when using include](by-subject/gitlab/ci/gitlab-ci-inputs.md).

#### include:rules

You can use rules with include to conditionally include other configuration files.

Keyword type: Global keyword.

## include (cont. 7)

Supported values: These rules subkeys:

- rules:if.
- rules:exists.
- rules:changes.

Some [CI/CD variables are supported](https://docs.gitlab.com/ci/includes.md#use-variables-with-include).

Example of include:rules:

```yaml
include:
  - local: build_jobs.yml
    rules:
      - if: $INCLUDE_BUILDS == "true"

test-job:
  stage: test
  script: echo "This is a test job"
```

In this example, if the INCLUDE_BUILDS variable is:

- true, the build_jobs.yml configuration is included in the pipeline.
- Not true or does not exist, the build_jobs.yml configuration is not included in the pipeline.

Related topics:

- Examples of using include with:
  - [rules:if](https://docs.gitlab.com/ci/includes.md#include-with-rulesif).
  - [rules:changes](https://docs.gitlab.com/ci/includes.md#include-with-ruleschanges).
  - [rules:exists](https://docs.gitlab.com/ci/includes.md#include-with-rulesexists).

#### include:integrity

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/178593) in GitLab 17.9.

Use integrity with include:remote to specify a SHA256 hash of the included remote file.
If integrity does not match the actual content, the remote file is not processed
and the pipeline fails.

Keyword type: Global keyword.

Supported values: Base64-encoded SHA256 hash of the included content.

Example of include:integrity:

```yaml
include:
  - remote: 'https://gitlab.com/example-project/-/raw/main/.gitlab-ci.yml'
    integrity: 'sha256-L3/GAoKaw0Arw6hDCKeKQlV1QPEgHYxGBHsH4zG1IY8='
```

#### include:cache

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/351252) in GitLab 18.9 as an
  [experiment](https://docs.gitlab.com/policy/development_stages_support.md#experiment) with a
  [feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named ci_cache_remote_includes.
  Disabled by default.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/235028) in GitLab 19.0. Feature flag ci_cache_remote_includes removed.
