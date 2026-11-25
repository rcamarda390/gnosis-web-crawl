---
title: "GitLab Flavored Markdown (GLFM): GitLab-specific references (cont. 6)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/markdown
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Flavored Markdown (GLFM): GitLab-specific references (cont. 6)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-markdown.md
  - by-subject/gitlab/user/gitlab-user-markdown-9.md
  - by-subject/gitlab/user/gitlab-user-markdown-11.md
---

# GitLab Flavored Markdown (GLFM)

> Source: https://docs.gitlab.com/user/markdown · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Flavored Markdown (GLFM): GitLab-specific references (cont. 6).

## GitLab-specific references (cont. 6)

| References                                                                           | Input                                                 | Cross-project reference                        | Shortcut inside the same namespace |
|--------------------------------------------------------------------------------------|-------------------------------------------------------|------------------------------------------------|------------------------------------|
| [Wiki page](by-subject/gitlab/user/gitlab-user-project-wiki.md) (if the page slug is different from the title)   | `[[How to use GitLab\|how-to-use-gitlab]]`            |                                                |                                    |

[^iteration-cadence-references]: Iteration cadence references are always rendered following the format [cadence:<ID>].
    For example, the text reference [cadence:"plan"] renders as [cadence:1] if the referenced
    iterations cadence's ID is 1.
[^labels-milestones-prepend]: For labels or milestones, prepend a / before namespace/project to specify the exact label
    or milestone, removing any possible ambiguity.
[^snippet-ids-unique]: Snippet IDs are unique across personal and project snippets, so a given ID always identifies
    a single snippet.

For example, referencing an issue by using #123 formats the output as a link
to issue number 123 with text #123. Likewise, a link to issue number 123 is
recognized and formatted with text #123. If you don't want #123 to link to an issue,
add a leading backslash \#123.

In addition to this, links to some objects are also recognized and formatted.
For example:

- Comments on issues: "https://gitlab.com/gitlab-org/gitlab/-/issues/1234#note_101075757", rendered as #1234 (comment 101075757)
- The issues designs tab: "https://gitlab.com/gitlab-org/gitlab/-/issues/1234/designs", rendered as #1234 (designs).
- Links to individual designs: "https://gitlab.com/gitlab-org/gitlab/-/issues/1234/designs/layout.png", rendered as #1234[layout.png].

## Show item title

- Support for epics introduced in GitLab 17.7, with the flag named work_item_epics, enabled by default.
- Generally available for epics in GitLab 18.1. Feature flag work_item_epics removed.

To include the title in the rendered link of an issue, task, objective, key result, merge request, or epic:

- Add a plus (+) at the end of the reference.

For example, a reference like #123+ is rendered as The issue title (#123).

URL references like https://gitlab.com/gitlab-org/gitlab/-/issues/1234+ are also expanded.

## Show item summary

- Support for epics introduced in GitLab 17.7, with the flag named work_item_epics, enabled by default.
- Generally available for epics in GitLab 18.1. Feature flag work_item_epics removed.

To include an extended summary in the rendered link of an epic, issue, task, objective, key result, or merge request:

- Add a +s at the end of the reference.

Summary includes information about assignees, milestone, and health status, as applicable by work item type, of referenced item.

For example, a reference like #123+s is rendered as
The issue title (#123) • First Assignee, Second Assignee+ • v15.10 • Needs attention.

URL references like https://gitlab.com/gitlab-org/gitlab/-/issues/1234+s are also expanded.

To update the rendered references if the assignee, milestone, or health status changed:

- Refresh the page.

## Comment preview on hover

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/29663) in GitLab 17.3 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named comment_tooltips. Disabled by default.
- Feature flag removed in GitLab 17.6

Hovering over a link to a comment shows the author and first line of the comment.

## Embed Observability dashboards

You can embed GitLab Observability UI dashboards descriptions and comments, for example in epics, issues, and MRs.

To embed an Observability dashboard URL:

1. In GitLab Observability UI, copy the URL in the address bar.
1. Paste your link in a comment or description. GitLab Flavored Markdown recognizes the URL and displays the source.
