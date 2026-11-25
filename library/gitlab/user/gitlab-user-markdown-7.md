---
title: "GitLab Flavored Markdown (GLFM): GitLab-specific references"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/markdown
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Flavored Markdown (GLFM): GitLab-specific references."
relates_to:
  - by-subject/gitlab/user/gitlab-user-markdown.md
  - by-subject/gitlab/user/gitlab-user-markdown-6.md
  - by-subject/gitlab/user/gitlab-user-markdown-8.md
---

# GitLab Flavored Markdown (GLFM)

> Source: https://docs.gitlab.com/user/markdown · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Flavored Markdown (GLFM): GitLab-specific references.

## GitLab-specific references

- Option to reference labels from groups [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/455120) in GitLab 17.1.
- Option to reference issues, epics, and work items with [work_item:123] syntax:
  - [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/352861) in GitLab 18.1 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named extensible_reference_filters. Disabled by default.
  - [Generally available](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/197052) in GitLab 18.2. Feature flag extensible_reference_filters removed.
- Option to reference epics with [epic:123] syntax [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/352864) in GitLab 18.4.
- Ability to reference personal snippets:
  - [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/217306) in GitLab 19.0 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named personal_snippet_reference_filters. Disabled by default.
  - [Generally available](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/241935) in GitLab 19.2. Feature flag personal_snippet_reference_filters removed.

GitLab Flavored Markdown renders GitLab-specific references. For example, you can reference
an issue, a commit, a team member, or even an entire project team. GitLab Flavored Markdown turns
that reference into a link so you can navigate between them. All references to projects should use the
project slug rather than the project name.

Additionally, GitLab Flavored Markdown recognizes certain cross-project references and also has a shorthand
version to reference other projects from the same namespace.

> [!note]
> GitLab-specific references are not supported in Markdown snippet files.

GitLab Flavored Markdown recognizes the following:

## GitLab-specific references (cont. 1)

| References                                                                           | Input                                                 | Cross-project reference                        | Shortcut inside the same namespace |
|--------------------------------------------------------------------------------------|-------------------------------------------------------|------------------------------------------------|------------------------------------|
| Specific user                                                                        | @user_name                                          |                                                |                                    |
| Specific group                                                                       | @group_name                                         |                                                |                                    |
| Entire team                                                                          | [@all](by-subject/gitlab/user/gitlab-user-discussions.md) |                                               |                                    |
| Project                                                                              | namespace/project>                                  |                                                |                                    |
| Issue                                                                                | #123, GL-123, or [issue:123]                  | namespace/project#123 or [issue:namespace/project/123] | project#123 or [issue:project/123] |
| [Work item](by-subject/gitlab/user/gitlab-user-work-items.md)                                                    | [work_item:123]                                     | [work_item:namespace/project/123]            | [work_item:project/123]          |
