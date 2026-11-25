---
title: "Environments: Set a dynamic environment URL (cont. 1)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/environments
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Environments: Set a dynamic environment URL (cont. 1)."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-environments.md
  - by-subject/gitlab/ci/gitlab-ci-environments-2.md
  - by-subject/gitlab/ci/gitlab-ci-environments-4.md
---

# Environments

> Source: https://docs.gitlab.com/ci/environments · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Environments: Set a dynamic environment URL (cont. 1).

## Set a dynamic environment URL (cont. 1)

```yaml
review:
  script:
    - DYNAMIC_ENVIRONMENT_URL=$(deploy-script)                                 # In script, get the environment URL.
    - echo "DYNAMIC_ENVIRONMENT_URL=$DYNAMIC_ENVIRONMENT_URL" >> deploy.env    # Add the value to a dotenv file.
  artifacts:
    reports:
      dotenv: deploy.env                                                       # Report back dotenv file to rails.
  environment:
    name: review/$CI_COMMIT_REF_SLUG
    url: $DYNAMIC_ENVIRONMENT_URL                                              # and set the variable produced in script to `environment:url`
    on_stop: stop_review

stop_review:
  script:
    - ./teardown-environment
  when: manual
  environment:
    name: review/$CI_COMMIT_REF_SLUG
    action: stop
```

Note the following:

- stop_review doesn't generate a dotenv report artifact, so it doesn't recognize the
  DYNAMIC_ENVIRONMENT_URL environment variable. Therefore you shouldn't set environment:url in the
  stop_review job.
- If the environment URL isn't valid (for example, the URL is malformed), the system doesn't update
  the environment URL.
- If the script that runs in stop_review exists only in your repository and therefore can't use
  GIT_STRATEGY: none or GIT_STRATEGY: empty, configure [merge request pipelines](https://docs.gitlab.com/pipelines/merge_request_pipelines.md)
  for these jobs. This ensures that runners can fetch the repository even after a feature branch is
  deleted. For more information, see [Ref Specs for Runners](https://docs.gitlab.com/jobs/job_execution.md#ref-specs-for-runners).

> [!note]
> For Windows runners, you should use the PowerShell Add-Content command to write to .env files.

```powershell
Add-Content -Path deploy.env -Value "DYNAMIC_ENVIRONMENT_URL=$DYNAMIC_ENVIRONMENT_URL"
```

## Deployment tier of environments

Projects in the same group can use different environment names for the same deployment tier.
For example, one project might use production while another uses custom-portal for the same tier.
Group protected environments use deployment tiers to handle these differences.

The following deployment tiers are available:

- development
- testing
- staging
- production
- other

GitLab guesses deployment tiers from [the environment name](by-subject/gitlab/ci/gitlab-ci-yaml.md) based on these patterns:

| Ruby Regexp pattern                                         | Deployment tier |
|-------------------------------------------------------------|-----------------|
| /(dev\|review\|trunk)/i                                   | development     |
| /(test\|tst\|int\|ac(ce\|)pt\|qa\|qc\|control\|quality)/i | testing         |
| /(st(a\|)g\|mod(e\|)l\|pre\|demo\|non)/i                  | staging         |
| /(pr(o\|)d\|live)/i                                       | production      |

Environment names that don't match any pattern are guessed as other.

To avoid the automatic guessing, use the [deployment_tier keyword](by-subject/gitlab/ci/gitlab-ci-yaml.md).

You cannot set deployment tiers in the UI.

### Rename an environment

You cannot rename an environment.

To achieve the same result as renaming an environment:

1. Stop the existing environment.
1. Delete the existing environment.
1. Create a new environment with the desired name.

## CI/CD variables

To customize your environments and deployments, you can use any of the
[predefined CI/CD variables](https://docs.gitlab.com/variables/predefined_variables.md),
and define custom CI/CD variables.
