---
title: "Read-only namespaces and projects"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/read_only_namespaces
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Read-only namespaces and projects."
relates_to:
---

# Read-only namespaces and projects

> Source: https://docs.gitlab.com/user/read_only_namespaces · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-11-25 · Task: Use Read-only namespaces and projects.

## Read-only namespaces

- Tier: Free
- Offering: GitLab.com

A namespace is placed in a read-only state when it exceeds the [free user limit](by-subject/gitlab/user/gitlab-user-free-user-limit.md), and when the namespace visibility is private.

To remove the read-only state of a namespace and its projects, you can:

- [Reduce the number of members](by-subject/gitlab/user/gitlab-user-free-user-limit.md) in your namespace.
- [Start a free trial](https://gitlab.com/-/trial_registrations/new), which includes an unlimited number of members.
- [Purchase a paid tier](https://about.gitlab.com/pricing/).

### Restricted actions

When a namespace is in a read-only state, you cannot execute the actions listed in the following table.
If you try to execute a restricted action, you might get a 404 error.

| Feature | Action restricted |
|---------|-------------------|
| Container registry | Create, edit, and delete cleanup policies. <br> Push an image to the container registry. |
| Merge requests | Create and update a merge request. |
| Package registry | Publish a package. |
| CI/CD | Create, edit, administer, and run pipelines. <br>  Create, edit, administer, and run builds. <br>  Create and edit admin environments. <br> Create and edit admin deployments. <br>  Create and edit admin clusters. <br> Create and edit admin releases. |
| Namespaces | For exceeded free user limits: Invite new users. |

## Read-only projects

- Tier: Free, Premium, Ultimate

A project is placed in a read-only state when it exceeds the allocated storage limit on the:

- Free tier, when any project in the namespace is over the [free limit](by-subject/gitlab/user/gitlab-user-storage-usage-quotas.md).
- Premium and Ultimate tiers, when any project in the namespace is over the [fixed project limit](by-subject/gitlab/user/gitlab-user-storage-usage-quotas.md).

### Restricted actions

When a project is read-only due to storage limits, you can't push or add large files (LFS) to the project's repository.
A banner at the top of the project or namespace page indicates the read-only status.
