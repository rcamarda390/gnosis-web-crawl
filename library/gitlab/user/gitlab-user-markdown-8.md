---
title: "GitLab Flavored Markdown (GLFM): GitLab-specific references (cont. 2)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/markdown
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Flavored Markdown (GLFM): GitLab-specific references (cont. 2)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-markdown.md
  - by-subject/gitlab/user/gitlab-user-markdown-7.md
  - by-subject/gitlab/user/gitlab-user-markdown-9.md
---

# GitLab Flavored Markdown (GLFM)

> Source: https://docs.gitlab.com/user/markdown · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Flavored Markdown (GLFM): GitLab-specific references (cont. 2).

## GitLab-specific references (cont. 2)

| References                                                                           | Input                                                 | Cross-project reference                        | Shortcut inside the same namespace |
|--------------------------------------------------------------------------------------|-------------------------------------------------------|------------------------------------------------|------------------------------------|
| Merge request                                                                        | !123                                                | namespace/project!123                        | project!123                      |
| Snippet[^snippet-ids-unique]                                                                              | $123                                                | namespace/project$123                        | project$123                      |
| Personal snippet[^snippet-ids-unique]                                                                     | $123                                                |                                                |                                    |
| [Epic](https://docs.gitlab.com/user/group/epics/_index.md)                                                        | #123, &123, [work_item:123], or [epic:123]    | group1/subgroup#123, group1/subgroup&123, [work_item:group1/subgroup/123], or [epic:group1/subgroup/123] |  |
| [Iteration](by-subject/gitlab/user/gitlab-user-group-iterations.md)                                              | *iteration:"iteration title"                        |                                                |                                    |
| [Iteration cadence](by-subject/gitlab/user/gitlab-user-group-iterations.md) by ID[^iteration-cadence-references]                    | [cadence:123]                                       |                                                |                                    |

## GitLab-specific references (cont. 3)

| References                                                                           | Input                                                 | Cross-project reference                        | Shortcut inside the same namespace |
|--------------------------------------------------------------------------------------|-------------------------------------------------------|------------------------------------------------|------------------------------------|
| [Iteration cadence](by-subject/gitlab/user/gitlab-user-group-iterations.md) by title (one word)[^iteration-cadence-references]      | [cadence:plan]                                      |                                                |                                    |
| [Iteration cadence](by-subject/gitlab/user/gitlab-user-group-iterations.md) by title (multiple words)[^iteration-cadence-references] | [cadence:"plan a"]                                 |                                                |                                    |
| [Vulnerability](https://docs.gitlab.com/user/application_security/vulnerabilities/_index.md)                       | [vulnerability:123]                                | [vulnerability:namespace/project/123]        | [vulnerability:project/123]      |
| Feature flag                                                                         | [feature_flag:123]                                  | [feature_flag:namespace/project/123]         | [feature_flag:project/123]       |
| Label by ID[^labels-milestones-prepend]                                                             | ~123                                                | namespace/project~123                        | project~123                      |
| Label by name (one word)[^labels-milestones-prepend]                                                | ~bug                                                | namespace/project~bug                        | project~bug                      |
