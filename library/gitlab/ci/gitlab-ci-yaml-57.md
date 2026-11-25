---
title: "CI/CD YAML syntax reference: script"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: script."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-56.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-58.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: script.

## script

Use script to specify commands for the runner to execute.

All jobs except trigger jobs require a script keyword.

Keyword type: Job keyword. You can use it only as part of a job.

Supported values: A string or an array of strings, including:

- Single line commands.
- Long commands [split over multiple lines](https://docs.gitlab.com/ci/script.md#split-long-commands).
- [YAML anchors](https://docs.gitlab.com/ci/yaml_optimization.md#yaml-anchors-for-scripts).

CI/CD variables [are supported](https://docs.gitlab.com/variables/where_variables_can_be_used.md#gitlab-ciyml-file).

Example of script:

```yaml
job1:
  script: "bundle exec rspec"

job2:
  script:
    - uname -a
    - bundle exec rspec
```

Additional details:

- When you use [these special characters in script](https://docs.gitlab.com/ci/script.md#use-special-characters-with-script), you must use single quotes (') or double quotes (").

Related topics:

- You can [ignore non-zero exit codes](https://docs.gitlab.com/ci/script.md#ignore-non-zero-exit-codes).
- [Use color codes with script](https://docs.gitlab.com/ci/script.md#add-color-codes-to-script-output)
  to make job logs easier to review.
- [Create custom collapsible sections](https://docs.gitlab.com/jobs/job_logs.md#create-custom-collapsible-sections)
  to simplify job log output.

## secrets

- Tier: Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

Use secrets to specify [CI/CD secrets](by-subject/gitlab/ci/gitlab-ci-secrets.md) to:

- Retrieve from an external secrets provider.
- Make available in the job as [CI/CD variables](by-subject/gitlab/ci/gitlab-ci-variables.md)
  ([file type](by-subject/gitlab/ci/gitlab-ci-variables.md) by default).

#### secrets:vault

Use secrets:vault to specify secrets provided by a [HashiCorp Vault](https://www.vaultproject.io/).

Keyword type: Job keyword. You can use it only as part of a job.

Supported values:

- engine:name: Name of the secrets engine. Can be one of kv-v2 (default), kv-v1, or generic.
- engine:path: Path to the secrets engine.
- path: Path to the secret.
- field: Name of the field where the password is stored.

Example of secrets:vault:

To specify all details explicitly and use the [KV-V2](https://developer.hashicorp.com/vault/docs/secrets/kv/kv-v2) secrets engine:

```yaml
job:
  secrets:
    DATABASE_PASSWORD:  # Store the path to the secret in this CI/CD variable
      vault:  # Translates to secret: `ops/data/production/db`, field: `password`
        engine:
          name: kv-v2
          path: ops
        path: production/db
        field: password
```

You can shorten this syntax. With the short syntax, engine:name and engine:path
both default to kv-v2:

```yaml
job:
  secrets:
    DATABASE_PASSWORD:  # Store the path to the secret in this CI/CD variable
      vault: production/db/password  # Translates to secret: `kv-v2/data/production/db`, field: `password`
```

To specify a custom secrets engine path in the short syntax, add a suffix that starts with @:

```yaml
job:
  secrets:
    DATABASE_PASSWORD:  # Store the path to the secret in this CI/CD variable
      vault: production/db/password@ops  # Translates to secret: `ops/data/production/db`, field: `password`
```

#### secrets:gcp_secret_manager
