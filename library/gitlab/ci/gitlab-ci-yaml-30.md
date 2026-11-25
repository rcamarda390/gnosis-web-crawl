---
title: "CI/CD YAML syntax reference: environment (cont. 6)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: environment (cont. 6)."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-29.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-31.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: environment (cont. 6).

## environment (cont. 6)

- production
- staging
- testing
- development
- other
- [CI/CD variables](https://docs.gitlab.com/variables/where_variables_can_be_used.md#gitlab-ciyml-file),
  including predefined, project, group, instance, or variables defined in the
  .gitlab-ci.yml file. You can't use variables defined in a script section.

Example of environment:deployment_tier:

```yaml
deploy:
  script: echo
  environment:
    name: customer-portal
    deployment_tier: production
```

Additional details:

- Environments created from this job definition are assigned a [tier](by-subject/gitlab/ci/gitlab-ci-environments.md) based on this value.
- Existing environments don't have their tier updated if this value is added later. Existing environments must have their tier updated by using the [Environments API](https://docs.gitlab.com/api/environments.md#update-an-existing-environment).

Related topics:

- [Deployment tier of environments](by-subject/gitlab/ci/gitlab-ci-environments.md).

#### Dynamic environments

Use CI/CD [variables](by-subject/gitlab/ci/gitlab-ci-variables.md) to dynamically name environments.

For example:

```yaml
deploy as review app:
  stage: deploy
  script: make deploy
  environment:
    name: review/$CI_COMMIT_REF_SLUG
    url: https://$CI_ENVIRONMENT_SLUG.example.com/
```

The deploy as review app job is marked as a deployment to dynamically
create the review/$CI_COMMIT_REF_SLUG environment. $CI_COMMIT_REF_SLUG
is a [CI/CD variable](by-subject/gitlab/ci/gitlab-ci-variables.md) set by the runner. The
$CI_ENVIRONMENT_SLUG variable is based on the environment name, but suitable
for inclusion in URLs. If the deploy as review app job runs in a branch named
pow, this environment would be accessible with a URL like https://review-pow.example.com/.

The common use case is to create dynamic environments for branches and use them
as review apps. You can see an example that uses review apps at
<https://gitlab.com/gitlab-examples/review-apps-nginx/>.

## extends

Use extends to reuse configuration sections. It's an alternative to [YAML anchors](https://docs.gitlab.com/ci/yaml_optimization.md#anchors)
and is a little more flexible and readable.

Keyword type: Job keyword. You can use it only as part of a job.

Supported values:

- The name of another job in the pipeline.
- A list (array) of names of other jobs in the pipeline.

Example of extends:

```yaml
.tests:
  stage: test
  image: ruby:3.0

rspec:
  extends: .tests
  script: rake rspec

rubocop:
  extends: .tests
  script: bundle exec rubocop
```

In this example, the rspec job uses the configuration from the .tests template job.
When creating the pipeline, GitLab:

- Performs a reverse deep merge based on the keys.
- Merges the .tests content with the rspec job.
- Doesn't merge the values of the keys.

The combined configuration is equivalent to these jobs:

```yaml
rspec:
  stage: test
  image: ruby:3.0
  script: rake rspec

rubocop:
  stage: test
  image: ruby:3.0
  script: bundle exec rubocop
```

Additional details:

- You can use multiple parents for extends.
- The extends keyword supports up to eleven levels of inheritance, but you should
  avoid using more than three levels.
- In the previous example, .tests is a [hidden job](by-subject/gitlab/ci/gitlab-ci-jobs.md),
  but you can extend configuration from regular jobs as well.

Related topics:

- [Reuse configuration sections by using extends](https://docs.gitlab.com/ci/yaml_optimization.md#use-extends-to-reuse-configuration-sections).
- Use extends to reuse configuration from [included configuration files](https://docs.gitlab.com/ci/yaml_optimization.md#use-extends-and-include-together).
