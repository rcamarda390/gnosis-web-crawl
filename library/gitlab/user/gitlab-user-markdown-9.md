---
title: "GitLab Flavored Markdown (GLFM): GitLab-specific references (cont. 4)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/markdown
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Flavored Markdown (GLFM): GitLab-specific references (cont. 4)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-markdown.md
  - by-subject/gitlab/user/gitlab-user-markdown-8.md
  - by-subject/gitlab/user/gitlab-user-markdown-10.md
---

# GitLab Flavored Markdown (GLFM)

> Source: https://docs.gitlab.com/user/markdown · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Flavored Markdown (GLFM): GitLab-specific references (cont. 4).

## GitLab-specific references (cont. 4)

| References                                                                           | Input                                                 | Cross-project reference                        | Shortcut inside the same namespace |
|--------------------------------------------------------------------------------------|-------------------------------------------------------|------------------------------------------------|------------------------------------|
| Label by name (multiple words)[^labels-milestones-prepend]                                          | ~"feature request"                                  | namespace/project~"feature request"          | project~"feature request"        |
| Label by name (scoped)[^labels-milestones-prepend]                                                  | ~"priority::high"                                   | namespace/project~"priority::high"           | project~"priority::high"         |
| Project milestone by ID[^labels-milestones-prepend]                                                 | %123                                                | namespace/project%123                        | project%123                      |
| Milestone by name (one word)[^labels-milestones-prepend]                                            | %v1.23                                              | namespace/project%v1.23                      | project%v1.23                    |
| Milestone by name (multiple words)[^labels-milestones-prepend]                                      | %"release candidate"                                | namespace/project%"release candidate"        | project%"release candidate"      |
| Commit (specific)                                                                    | 9ba12248                                            | namespace/project@9ba12248                   | project@9ba12248                 |

## GitLab-specific references (cont. 5)

| References                                                                           | Input                                                 | Cross-project reference                        | Shortcut inside the same namespace |
|--------------------------------------------------------------------------------------|-------------------------------------------------------|------------------------------------------------|------------------------------------|
| Commit range comparison                                                              | 9ba12248...b19a04f5                                 | namespace/project@9ba12248...b19a04f5        | project@9ba12248...b19a04f5      |
| Repository file reference                                                            | [README](https://docs.gitlab.com/user/doc/README.md)                             |                                                |                                    |
| Repository file reference (specific line)                                            | [README](https://docs.gitlab.com/user/doc/README.md#L13)                         |                                                |                                    |
| [Alert](https://docs.gitlab.com/operations/incident_management/alerts.md)                                 | ^alert#123                                          | namespace/project^alert#123                  | project^alert#123                |
| [Contact](by-subject/gitlab/user/gitlab-user-crm.md)                                                    | [contact:test@example.com]                          |                                                |                                    |
| [Wiki page](by-subject/gitlab/user/gitlab-user-project-wiki.md) (if the page slug is the same as the title)      | `[[Home]]` or [wiki_page:Home]                      | [wiki_page:namespace/project:Home] or [wiki_page:group1/subgroup:Home] |        |
