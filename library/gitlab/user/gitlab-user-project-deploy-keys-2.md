---
title: "Deploy keys: View deploy keys"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/deploy_keys
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Deploy keys: View deploy keys."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-deploy-keys.md
  - by-subject/gitlab/user/gitlab-user-project-deploy-keys-3.md
---

# Deploy keys

> Source: https://docs.gitlab.com/user/project/deploy_keys · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Deploy keys: View deploy keys.

## View deploy keys

To view the deploy keys available to a project:

1. In the top bar, select Search or go to and find your project.
1. In the left sidebar, select Settings > Repository.
1. Expand Deploy keys.

The deploy keys available are listed:

- Enabled deploy keys: Deploy keys that have access to the project.
- Privately accessible deploy keys: Project deploy keys that don't have access to the project.
- Public accessible deploy keys: Public deploy keys that don't have access to the project.

The [GitLab CLI](https://docs.gitlab.com/editor_extensions/gitlab_cli/_index.md) provides a glab deploy-key list command.

## Create a project deploy key

Prerequisites:

- You must have the Maintainer or Owner role for the project.
- [Generate an SSH key pair](https://docs.gitlab.com/ssh.md#generate-an-ssh-key-pair). Put the private SSH
  key on the host that requires access to the repository.

1. In the top bar, select Search or go to and find your project.
1. In the left sidebar, select Settings > Repository.
1. Expand Deploy keys.
1. Select Add new key.
1. Complete the fields.
1. Optional. To grant read-write permission, select the Grant write permissions to this key
   checkbox.
1. Optional. Update the Expiration date.

A project deploy key is enabled when it is created. You can modify only a project deploy key's
name and permissions. If the deploy key is enabled in more than one project, you can't modify the deploy key name.

The [GitLab CLI](https://docs.gitlab.com/editor_extensions/gitlab_cli/_index.md) provides a glab deploy-key add command.

## Create a public deploy key

- Tier: Free, Premium, Ultimate
- Offering: GitLab Self-Managed, GitLab Dedicated

Prerequisites:

- You must have administrator access to the instance.
- You must [generate an SSH key pair](https://docs.gitlab.com/ssh.md#generate-an-ssh-key-pair).
- You must put the private SSH key on the host that requires access to the repository.

To create a public deploy key:

1. In the upper-right corner, select Admin.
1. In the left sidebar, select Access > Deploy keys.
1. Select New deploy key.
1. Complete the fields.
   - Use a meaningful description for Name. For example, include the name of the external host
     or application that uses the public deploy key.

You can modify only a public deploy key's name.

## Grant project access to a public deploy key

Prerequisites:

- You must have the Maintainer or Owner role for the project.

To grant a public deploy key access to a project:

1. In the top bar, select Search or go to and find your project.
1. In the left sidebar, select Settings > Repository.
1. Expand Deploy keys.
1. Select Publicly accessible deploy keys.
1. In the key's row, select Enable.
1. To grant read-write permission to the public deploy key:
   1. In the key's row, select Edit .
   1. Select the Grant write permissions to this key checkbox.

### Edit project access permissions of a deploy key

Prerequisites:

- You must have the Maintainer or Owner role for the project.

To edit the project access permissions of a deploy key:

1. In the top bar, select Search or go to and find your project.
1. In the left sidebar, select Settings > Repository.
1. Expand Deploy keys.
1. In the key's row, select Edit .
1. Select or clear the Grant write permissions to this key checkbox.

## Revoke project access of a deploy key

To revoke a deploy key's access to a project, you can disable it. Any service that relies on
a deploy key stops working when the key is disabled.

Prerequisites:

- You must have the Maintainer or Owner role for the project.

To disable a deploy key:

1. In the top bar, select Search or go to and find your project.
1. In the left sidebar, select Settings > Repository.
1. Expand Deploy keys.
1. Select Disable .

What happens to the deploy key when it is disabled depends on the following:

- If the key is publicly accessible, it is removed from the project but still available in the
  Publicly accessible deploy keys tab.
- If the key is privately accessible and only in use by this project, it is deleted.
- If the key is privately accessible and also in use by other projects, it is removed from the
  project, but still available in the Privately accessible deploy keys tab.
