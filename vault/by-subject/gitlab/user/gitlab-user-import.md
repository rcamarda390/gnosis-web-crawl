---
title: "Import and migrate to GitLab"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/import
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Import and migrate to GitLab."
relates_to: ["gitlab-user-import-2"]
---

# Import and migrate to GitLab

> Source: https://docs.gitlab.com/user/import · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Import and migrate to GitLab.

{{< details >}}

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

{{< /details >}}

Bring your existing work into GitLab.

A migration tool is available for some third-party platforms. Some support
[post-migration mapping](mapping/post_migration_mapping.md) of user contribution and membership.

## Import and migrate to GitLab (continued 1)

| Migrate from                                                                   | Groups                  | Projects    | Migration tool | Post-migration mapping |
|:-------------------------------------------------------------------------------|:------------------------|:------------|:---------------|:-----------------------|
| [GitLab (by using direct transfer)](../group/import/_index.md)                 | {{< yes >}}             | {{< yes >}} | {{< yes >}}    | {{< yes >}}            |
| [GitLab (by using file export)](../project/settings/import_export.md)          | {{< yes >}}[^file-export-deprecated] | {{< yes >}} | {{< yes >}}    | {{< no >}}             |
| [Bitbucket Server](bitbucket_server.md)                                        | {{< no >}}              | {{< yes >}} | {{< yes >}}    | {{< yes >}}            |
| [GitHub](../project/import/github.md)                                          | {{< no >}}              | {{< yes >}} | {{< yes >}}    | {{< yes >}}            |
| [Gitea](gitea.md)                                                              | {{< no >}}              | {{< yes >}} | {{< yes >}}    | {{< yes >}}            |
| [Bitbucket Cloud](bitbucket_cloud.md)                                          | {{< no >}}              | {{< yes >}} | {{< yes >}}    | {{< no >}}             |
| [FogBugz](third_party_systems/fogbugz.md)                                      | {{< no >}}              | {{< yes >}} | {{< yes >}}    | {{< no >}}             |
| Git repository through a [manifest file](third_party_systems/manifest_file.md) | {{< no >}}              | {{< yes >}} | {{< yes >}}    | {{< no >}}             |
| Git repository through a [repository URL](third_party_systems/repo_by_url.md)  | {{< no >}}              | {{< yes >}} | {{< yes >}}    | {{< no >}}             |
| [IBM DevOps ClearCase](third_party_systems/clearcase.md)                       | {{< no >}}              | {{< yes >}} | {{< no >}}     | {{< no >}}             |

## Import and migrate to GitLab (continued 2)

| Migrate from                                                                   | Groups                  | Projects    | Migration tool | Post-migration mapping |
|:-------------------------------------------------------------------------------|:------------------------|:------------|:---------------|:-----------------------|
| [Concurrent Versions System (CVS)](third_party_systems/cvs.md)                 | {{< no >}}              | {{< yes >}} | {{< no >}}     | {{< no >}}             |
| [Perforce P4](third_party_systems/perforce.md)                                 | {{< no >}}              | {{< yes >}} | {{< no >}}     | {{< no >}}             |
| [Subversion](#migrate-from-subversion)                                         | {{< no >}}              | {{< yes >}} | {{< no >}}     | {{< no >}}             |
| [Team Foundation Version Control (TFVC)](third_party_systems/tfvc.md)          | {{< no >}}              | {{< yes >}} | {{< no >}}     | {{< no >}}             |
| [Jira (issues only)](third_party_systems/jira.md)                              | {{< no >}}              | {{< no >}}  | {{< yes >}}    | {{< no >}}             |

[^file-export-deprecated]: Using file exports for group migration is deprecated.

## Migrate from Subversion

GitLab cannot automatically migrate Subversion repositories to Git. To convert Subversion repositories to Git,
you can use external tools, for example:

- [`git svn`](https://git-scm.com/book/en/v2/Git-and-Other-Systems-Migrating-to-Git), for very small and basic repositories.
- [`reposurgeon`](http://www.catb.org/~esr/reposurgeon/repository-editing.html), for larger and more complex repositories.
