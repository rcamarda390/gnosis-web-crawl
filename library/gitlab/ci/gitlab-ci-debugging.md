---
title: "Debugging CI/CD pipelines"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/debugging
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Debugging CI/CD pipelines."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-debugging-2.md
---

# Debugging CI/CD pipelines

> Source: https://docs.gitlab.com/ci/debugging · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Debugging CI/CD pipelines.

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

GitLab provides several tools to help make it easier to debug your CI/CD configuration.

If you are unable to resolve pipeline issues, you can get help from:

- The [GitLab community forum](https://forum.gitlab.com/)
- GitLab [Support](https://support.gitlab.com/)

If you are having issues with a specific CI/CD feature, see the related troubleshooting section
for that feature:

- [Caching](https://docs.gitlab.com/ci/caching/_index.md#troubleshooting)
- [CI/CD job tokens](https://docs.gitlab.com/ci/jobs/ci_job_token.md#troubleshooting)
- [Container registry](https://docs.gitlab.com/user/packages/container_registry/troubleshoot_container_registry.md)
- [Docker](https://docs.gitlab.com/ci/docker/docker_build_troubleshooting.md)
- [Downstream pipelines](https://docs.gitlab.com/ci/pipelines/downstream_pipelines_troubleshooting.md)
- [Environments](by-subject/gitlab/ci/gitlab-ci-environments.md)
- [GitLab Runner](https://docs.gitlab.com/runner/faq/)
- [ID tokens](https://docs.gitlab.com/ci/secrets/id_token_authentication.md#troubleshooting)
- [Jobs](https://docs.gitlab.com/ci/jobs/job_troubleshooting.md)
- [Job artifacts](https://docs.gitlab.com/ci/jobs/job_artifacts_troubleshooting.md)
- [Merge request pipelines](https://docs.gitlab.com/ci/pipelines/mr_pipeline_troubleshooting.md),
  [merged results pipelines](https://docs.gitlab.com/ci/pipelines/merged_results_pipelines.md#troubleshooting),
  and [merge trains](https://docs.gitlab.com/ci/pipelines/merge_trains.md#troubleshooting)
- [Pipeline editor](https://docs.gitlab.com/ci/pipeline_editor/_index.md#troubleshooting)
- [Variables](https://docs.gitlab.com/ci/variables/variables_troubleshooting.md)
- [YAML includes keyword](https://docs.gitlab.com/ci/yaml/includes.md#troubleshooting)
- [YAML script keyword](https://docs.gitlab.com/ci/yaml/script_troubleshooting.md)

## Verify syntax

An early source of problems can be incorrect syntax. The pipeline shows a yaml invalid
badge and does not start running if any syntax or formatting problems are found.

#### Edit .gitlab-ci.yml with the pipeline editor

The [pipeline editor](https://docs.gitlab.com/ci/pipeline_editor/_index.md) is the recommended editing
experience (rather than the single file editor or the Web IDE). It includes:

- Code completion suggestions that ensure you are only using accepted keywords.
- Automatic syntax highlighting and validation.
- The [CI/CD configuration visualization](https://docs.gitlab.com/ci/pipeline_editor/_index.md#visualize-cicd-configuration),
  a graphical representation of your .gitlab-ci.yml file.

#### Edit .gitlab-ci.yml locally

If you prefer to edit your pipeline configuration locally, you can use the
GitLab CI/CD schema in your editor to verify basic syntax issues. Any
[editor with Schemastore support](https://www.schemastore.org/) uses
the GitLab CI/CD schema by default.

If you need to link to the schema directly, use this URL:

```plaintext
https://gitlab.com/gitlab-org/gitlab/-/blob/master/app/assets/javascripts/editor/schema/ci.json
```

To see the full list of custom tags covered by the CI/CD schema, check the
latest version of the schema.

#### Verify syntax with CI Lint tool

You can use the [CI Lint tool](https://docs.gitlab.com/ci/yaml/lint.md) to verify that the syntax of a CI/CD configuration
snippet is correct. Paste in full .gitlab-ci.yml files or individual job configurations,
to verify the basic syntax.

When a .gitlab-ci.yml file is present in a project, you can also use the CI Lint
tool to [simulate the creation of a full pipeline](https://docs.gitlab.com/ci/yaml/lint.md#simulate-a-pipeline).
It does deeper verification of the configuration syntax.

## Use pipeline names

Use [workflow:name](by-subject/gitlab/ci/gitlab-ci-yaml.md) to give names to all your pipeline types,
which makes it easier to identify pipelines in the pipelines list. For example:

```yaml
variables:
  PIPELINE_NAME: "Default pipeline name"

workflow:
  name: '$PIPELINE_NAME'
  rules:
    - if: '$CI_PIPELINE_SOURCE == "merge_request_event"'
      variables:
        PIPELINE_NAME: "Merge request pipeline"
    - if: '$CI_PIPELINE_SOURCE == "schedule" && $PIPELINE_SCHEDULE_TYPE == "hourly_deploy"'
      variables:
        PIPELINE_NAME: "Hourly deployment pipeline"
    - if: '$CI_PIPELINE_SOURCE == "schedule"'
      variables:
        PIPELINE_NAME: "Other scheduled pipeline"
    - if: '$CI_COMMIT_BRANCH == $CI_DEFAULT_BRANCH'
      variables:
        PIPELINE_NAME: "Default branch pipeline"
    - if: '$CI_COMMIT_BRANCH =~ /^\d{1,2}\.\d{1,2}-stable$/'
      variables:
        PIPELINE_NAME: "Stable branch pipeline"
```
