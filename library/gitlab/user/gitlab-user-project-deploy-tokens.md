---
title: "Deploy tokens"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/deploy_tokens
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Deploy tokens."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-deploy-tokens-2.md
---

# Deploy tokens

> Source: https://docs.gitlab.com/user/project/deploy_tokens · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Deploy tokens.

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

Deploy tokens provide secure access to GitLab resources without tying permissions to individual user accounts. Use them with Git operations, container registries, and package registries, giving your deployment
automation access to exactly what it needs.

With deploy tokens, you have:

- More secure deployments by removing personal credentials from automation systems
- Fine-grained access control with specific permissions for each token
- Simplified CI/CD pipelines with built-in authentication variables
- Reliable deployment processes that won't break when team members change
- Better audit trails by tracking deployments through dedicated token identities
- Seamless integration with external build systems and deployment tools

A deploy token is a pair of values:

- username: username in the HTTP authentication framework. The default username format is
  gitlab+deploy-token-{n}. You can specify a custom username when you create the deploy token.
- token: password in the HTTP authentication framework.

Deploy tokens do not support [SSH authentication](https://docs.gitlab.com/ssh.md).

You can use a deploy token for [HTTP authentication](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Authentication)
to the following endpoints:

- GitLab package registry public API.
- [Git commands](https://git-scm.com/docs/gitcredentials#_description).
- [GitLab virtual registry package operations](https://docs.gitlab.com/api/maven_virtual_registries.md#manage-package-operations).

You can create deploy tokens at either the project or group level:

- Project deploy token: Permissions apply only to the project.
- Group deploy token: Permissions apply to all projects in the group.

## Deploy tokens (continued 1)

Group deploy tokens are different from [group access tokens](https://docs.gitlab.com/group/settings/group_access_tokens.md).
On GitLab.com, group access tokens require a Premium or Ultimate subscription and are not available during a trial.
On GitLab Self-Managed and GitLab Dedicated, group access tokens are available with any license.

By default, a deploy token does not expire. You can optionally set an expiry date when you create
it. Expiry occurs at midnight UTC on that date.

> [!warning]
> You cannot use new or existing deploy tokens for Git operations and package registry operations if
> [external authorization](https://docs.gitlab.com/administration/settings/external_authorization.md) is enabled.

## Scope

A deploy token's scope determines the actions it can perform.

| Scope                    | Description                                                                                                  |
|--------------------------|--------------------------------------------------------------------------------------------------------------|
| read_repository        | Read-only access to the repository using git clone.                                                        |
| read_registry          | Read-only access to the images in the project's [container registry](https://docs.gitlab.com/packages/container_registry/_index.md). |
| write_registry         | Write access (push) to the project's [container registry](https://docs.gitlab.com/packages/container_registry/_index.md). You need both read and write access to push images. |
| read_virtual_registry  | Grants read-only (pull) access to container images through the group-level Dependency Proxy and virtual registry. Does not grant direct access to the project's container registry. Available only when the Dependency Proxy is enabled. |
| write_virtual_registry | Grants write access to the group-level Dependency Proxy cache and implicitly permits pulls through that cache. Does not grant push or delete access to the project's container registry. Available only when the Dependency Proxy is enabled. |
| read_package_registry  | Read-only access to the project's package registry.                                                          |
| write_package_registry | Write access to the project's package registry.                                                              |
