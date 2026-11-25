---
title: "GitLab Secrets Manager: For group secrets"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/secrets/secrets_manager
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Secrets Manager: For group secrets."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-secrets-secrets-manager.md
  - by-subject/gitlab/ci/gitlab-ci-secrets-secrets-manager-3.md
  - by-subject/gitlab/ci/gitlab-ci-secrets-secrets-manager-5.md
---

# GitLab Secrets Manager

> Source: https://docs.gitlab.com/ci/secrets/secrets_manager · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Secrets Manager: For group secrets.

## For group secrets

Prerequisites:

- GitLab Runner 19.0 or later.

To access secrets stored in the Secret Manager for a group:

- Use the [secrets](by-subject/gitlab/ci/gitlab-ci-yaml.md) and gitlab_secrets_manager keywords.
- Specify the group as a secret manager source by using the source field with the group/ prefix followed by the <full-path-to-group>.
  The group must be the project's group or one of its parent groups.
  For example, a pipeline in a fork that belongs to another group cannot read the secret.

For example:

```yaml
job:
  secrets:
    KUBE_CA_PEM:
      gitlab_secrets_manager:
        name: kube_cert
        source: group/my-group/my-subgroup
  script:
   - kubectl config set-cluster e2e --server="https://example.com" --certificate-authority="$KUBE_CA_PEM"
```

## Use a secret as an environment variable with file: false

To use a secret as an environment variable and not have it stored in a file,
set file: false for the secret. For example:

```yaml
job:
  secrets:
    DEPLOY_SECRET:
      gitlab_secrets_manager:
        name: deploy_credentials
      file: false
  script:
    - my_deploy_command --user username --pass $DEPLOY_SECRET
```

In this example, the secret is made available to the job as the DEPLOY_SECRET variable,
which you can use like any other environment variable.

## Secret rotation notifications

Users with the Owner role in the project receive an email notification to rotate a secret on the day specified in a secret's configuration.

## Access secrets from external tools

Applications and tools can read secrets through the Secrets Manager API.
For more information, see [access secrets from external tools](https://docs.gitlab.com/ci/secrets/external-tools.md).

## Manage secrets permissions

After the Secrets Manager is set up for the project or group, users with the Owner role
can also go to the secrets permissions settings from the secrets list:

1. In the top bar, select Search or go to and find your project or group.
1. In the left sidebar, select Secure > Secrets manager.
1. In the upper-right corner, select Settings .

## For a project

- Write permission [updated](https://gitlab.com/gitlab-org/gitlab/-/work_items/630995) to separate create and update permissions in GitLab 19.6.
- Update permission without create permission [introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/270110) in GitLab 19.7.

Prerequisites:

- You must have the Owner role for the project to manage the secrets permissions.
- Users with the Maintainer role for the project can view the defined permissions.
- GitLab Secrets Manager must be enabled.

To update the secrets permissions for a project:

1. In the top bar, select Search or go to and find your project.
1. In the left sidebar, select Settings > General.
1. Expand Visibility, project features, permissions.
1. Under GitLab Secrets Manager, in the User permissions section:
   - Select Add to add permissions rules for specific users or roles.
   - You can set permission scopes to read metadata, read value, delete, create, and update secrets.
     You can select the update scope without the create scope, so a user can change
     existing secrets but cannot add new ones.
   - Optional. Set an Access expiration date to make the permissions expire.

For secrets managers enabled in GitLab 19.4 and later, users with the Maintainer role for the project have the
read metadata, create, and update permissions by default.

Users with the Developer role for the project have the read metadata and create permissions by default.
The create permission does not include update, so these users can add secrets
but cannot change secrets that already exist.

Users with the Owner role can remove or change these default permissions.
