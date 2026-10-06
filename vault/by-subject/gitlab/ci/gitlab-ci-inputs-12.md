---
title: "CI/CD inputs: Input value looks like `#<Gitlab::Ci::Config::Yaml::Tags::Reference...>`"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/inputs
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use CI/CD inputs: Input value looks like `#<Gitlab::Ci::Config::Yaml::Tags::Reference...>`."
relates_to: ["gitlab-ci-inputs", "gitlab-ci-inputs-11"]
---

# CI/CD inputs

> Source: https://docs.gitlab.com/ci/inputs · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use CI/CD inputs: Input value looks like `#<Gitlab::Ci::Config::Yaml::Tags::Reference...>`.

## Input value looks like `#<Gitlab::Ci::Config::Yaml::Tags::Reference...>`

An input value might contain a string like `#<Gitlab::Ci::Config::Yaml::Tags::Reference:0x000079ec9b09bda0>`
instead of your expected value.

This happens when you use a [`!reference` tag](../yaml/yaml_optimization.md#reference-tags)
as an input value. For example:

```yaml
.my-shared-list:
  - value1
  - value2

include:
  - local: include.yml
    inputs:
      my_input: !reference [.my-shared-list]
```

Inputs are interpolated before reference tags, so the input resolves to the reference tag's
internal object. For an alternative, you can define an array input in an
[external file](#define-pipeline-inputs-in-external-files) and
[extend it with additional items](#extend-an-array-input-with-additional-items).
