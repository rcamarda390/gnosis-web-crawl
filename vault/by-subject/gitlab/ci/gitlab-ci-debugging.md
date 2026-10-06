---
title: "Debugging CI/CD pipelines"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/debugging
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Debugging CI/CD pipelines."
relates_to: ["gitlab-ci-debugging-2"]
---

# Debugging CI/CD pipelines

> Source: https://docs.gitlab.com/ci/debugging · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Debugging CI/CD pipelines.

{{< details >}}

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

{{< /details >}}

GitLab provides several tools to help make it easier to debug your CI/CD configuration.

If you are unable to resolve pipeline issues, you can get help from:

- The [GitLab community forum](https://forum.gitlab.com/)
- GitLab [Support](https://support.gitlab.com/)

If you are having issues with a specific CI/CD feature, see the related troubleshooting section
for that feature:

- [Caching](caching/_index.md#troubleshooting)
- [CI/CD job tokens](jobs/ci_job_token.md#troubleshooting)
- [Container registry](../user/packages/container_registry/troubleshoot_container_registry.md)
- [Docker](docker/docker_build_troubleshooting.md)
- [Downstream pipelines](pipelines/downstream_pipelines_troubleshooting.md)
- [Environments](environments/_index.md#troubleshooting)
- [GitLab Runner](https://docs.gitlab.com/runner/faq/)
- [ID tokens](secrets/id_token_authentication.md#troubleshooting)
- [Jobs](jobs/job_troubleshooting.md)
- [Job artifacts](jobs/job_artifacts_troubleshooting.md)
- [Merge request pipelines](pipelines/mr_pipeline_troubleshooting.md),
  [merged results pipelines](pipelines/merged_results_pipelines.md#troubleshooting),
  and [merge trains](pipelines/merge_trains.md#troubleshooting)
- [Pipeline editor](pipeline_editor/_index.md#troubleshooting)
- [Variables](variables/variables_troubleshooting.md)
- [YAML `includes` keyword](yaml/includes.md#troubleshooting)
- [YAML `script` keyword](yaml/script_troubleshooting.md)

## Verify syntax

An early source of problems can be incorrect syntax. The pipeline shows a `yaml invalid`
badge and does not start running if any syntax or formatting problems are found.

#### Edit `.gitlab-ci.yml` with the pipeline editor

The [pipeline editor](pipeline_editor/_index.md) is the recommended editing
experience (rather than the single file editor or the Web IDE). It includes:

- Code completion suggestions that ensure you are only using accepted keywords.
- Automatic syntax highlighting and validation.
- The [CI/CD configuration visualization](pipeline_editor/_index.md#visualize-cicd-configuration),
  a graphical representation of your `.gitlab-ci.yml` file.

#### Edit `.gitlab-ci.yml` locally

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

You can use the [CI Lint tool](yaml/lint.md) to verify that the syntax of a CI/CD configuration
snippet is correct. Paste in full `.gitlab-ci.yml` files or individual job configurations,
to verify the basic syntax.

When a `.gitlab-ci.yml` file is present in a project, you can also use the CI Lint
tool to [simulate the creation of a full pipeline](yaml/lint.md#simulate-a-pipeline).
It does deeper verification of the configuration syntax.
