---
title: "Description templates: Set a default template for merge requests and issues (cont. 1)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/description_templates
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Description templates: Set a default template for merge requests and issues (cont. 1)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-description-templates.md
  - by-subject/gitlab/user/gitlab-user-project-description-templates-4.md
---

# Description templates

> Source: https://docs.gitlab.com/user/project/description_templates · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-11-25 · Task: Use Description templates: Set a default template for merge requests and issues (cont. 1).

## Set a default template for merge requests and issues (cont. 1)

Because GitLab merge requests and issues support [Markdown](by-subject/gitlab/user/gitlab-user-markdown.md), you can use it to format
text like headings and lists.

You can also provide issues_template and merge_requests_template attributes in the
[Projects REST API](https://docs.gitlab.com/api/projects.md) to keep your default issue and merge request templates up to date.

#### Priority of default description templates

When you set issue description templates
in various places, they have the following priorities in a project.
The ones higher up override the ones below:

1. Template set in project settings.
1. Default.md (case-insensitive) from the parent group.
1. Default.md (case-insensitive) from the project repository.

Merge requests have [additional inheritance rules](https://docs.gitlab.com/user/project/merge_requests/creating_merge_requests.md)
that depend on the contents of commit messages and branch names.

## Example description template

For examples, see the description templates for issues and merge requests in the
[.gitlab folder](https://gitlab.com/gitlab-org/gitlab/-/tree/master/.gitlab) of the
GitLab project.

> [!note]
> It's possible to use [quick actions](by-subject/gitlab/user/gitlab-user-project-quick-actions.md) in description templates to quickly add
> labels, assignees, and milestones. The quick actions are only executed if the user submitting
> the issue or merge request has the permissions to perform the relevant actions.

Here is an example of a bug report template:

```markdown
## Summary

<!-- HTML comments are not displayed -->
(Summarize the bug encountered concisely)

## Steps to reproduce

(How one can reproduce the issue - this is very important)

## Example Project

(If possible, create an example project here on GitLab.com that exhibits the problematic
behavior, and link to it here in the bug report.
If you are using an older version of GitLab, this will also determine whether the bug has been fixed
in a more recent version)

## What is the current bug behavior?

(What actually happens)

## What is the expected correct behavior?

(What you should see instead)

## Relevant logs and/or screenshots

(Paste any relevant logs - use code blocks (```) to format console output, logs, and code, as
it's very hard to read otherwise.)

## Possible fixes

(If you can, link to the line of code that might be responsible for the problem)

/label ~bug ~reproduced ~needs-investigation
/cc @project-manager
/assign @qa-tester
```
