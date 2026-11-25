---
title: "CI/CD inputs: Define input parameters with spec:inputs (cont. 1)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/inputs
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD inputs: Define input parameters with spec:inputs (cont. 1)."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-inputs.md
  - by-subject/gitlab/ci/gitlab-ci-inputs-3.md
---

# CI/CD inputs

> Source: https://docs.gitlab.com/ci/inputs · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD inputs: Define input parameters with spec:inputs (cont. 1).

## Define input parameters with spec:inputs (cont. 1)

- Run a new pipeline using this configuration file.
  You should always set default values when using inputs to configure new pipelines
  with any method other than include. Otherwise the pipeline could fail to start
  if a new pipeline triggers automatically, including in:
  - Merge request pipelines
  - Branch pipelines
  - Tag pipelines
- Include the configuration in your pipeline.
  Any inputs that are mandatory must be added to the include:inputs section, and are used
  every time the configuration is included.

## Input configuration

To configure inputs, use:

- [spec:inputs:default](by-subject/gitlab/ci/gitlab-ci-yaml.md) to define default values for inputs
  when not specified. When you specify a default, the inputs are no longer mandatory.
- [spec:inputs:description](by-subject/gitlab/ci/gitlab-ci-yaml.md) to give a description to
  a specific input. The description does not affect the input, but can help people
  understand the input details or expected values.
- [spec:inputs:options](by-subject/gitlab/ci/gitlab-ci-yaml.md) to specify a list of allowed values
  for an input.
- [spec:inputs:regex](by-subject/gitlab/ci/gitlab-ci-yaml.md) to specify a regular expression
  that the input must match.
- [spec:inputs:type](by-subject/gitlab/ci/gitlab-ci-yaml.md) to force a specific input type, which
  can be string (default when not specified), array, number, or boolean.
- [spec:inputs:rules](by-subject/gitlab/ci/gitlab-ci-yaml.md) to define conditional options
  and default values based on the values of other inputs.

You can define multiple inputs per CI/CD configuration file, and each input can have
multiple configuration parameters.

For example, in a file named scan-website-job.yml:

## Input configuration (cont. 1)

```yaml
spec:
  inputs:
    job-prefix:     # Mandatory string input
      description: "Define a prefix for the job name"
    job-stage:      # Optional string input with a default value when not provided
      default: test
    environment:    # Mandatory input that must match one of the options
      options: ['test', 'staging', 'production']
    concurrency:
      type: number  # Optional numeric input with a default value when not provided
      default: 1
    version:        # Mandatory string input that must match the regular expression
      type: string
      regex: ^v\d\.\d+(\.\d+)$
    export_results: # Optional boolean input with a default value when not provided
      type: boolean
      default: true
---

"$[[ inputs.job-prefix ]]-scan-website":
  stage: $[[ inputs.job-stage ]]
  script:
    - echo "scanning website -e $[[ inputs.environment ]] -c $[[ inputs.concurrency ]] -v $[[ inputs.version ]]"
    - if $[[ inputs.export_results ]]; then echo "export results"; fi
```

In this example:

- job-prefix is a mandatory string input and must be defined.
- job-stage is optional. If not defined, the value is test.
- environment is a mandatory string input that must match one of the defined options.
- concurrency is an optional numeric input. When not specified, it defaults to 1.
- version is a mandatory string input that must match the specified regular expression.
- export_results is an optional boolean input. When not specified, it defaults to true.
