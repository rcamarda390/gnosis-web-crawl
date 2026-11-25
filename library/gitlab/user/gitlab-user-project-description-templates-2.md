---
title: "Description templates: Use the templates"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/description_templates
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Description templates: Use the templates."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-description-templates.md
  - by-subject/gitlab/user/gitlab-user-project-description-templates-3.md
---

# Description templates

> Source: https://docs.gitlab.com/user/project/description_templates · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-11-25 · Task: Use Description templates: Use the templates.

## Use the templates

When you create or edit an issue or a merge request, it shows in the Choose a template dropdown list.

To apply a template:

1. Create or edit an issue, work item, or a merge request.
1. Select the Choose a template dropdown list.
1. If the Description text box isn't empty, select Apply template to confirm.
1. Select Save changes.

When you select a description template, its content is copied to the description text box.

To discard any changes to the description you've made after selecting the template: expand the Choose a template dropdown list and select Reset template.

Choosing a description template in an issue.

> [!note]
> You can create shortcut links to create an issue using a designated template.
> For example: https://gitlab.com/gitlab-org/gitlab/-/work_items/new?description_template=Feature%20proposal. Read more about [creating issues using a URL with prefilled values](https://docs.gitlab.com/user/project/issues/create_issues.md#using-a-url-with-prefilled-values).

## Supported variables in merge request templates

> [!note]
> This feature is available only for
> the default template.

When you save a merge request for the first time, GitLab replaces these variables in
your merge request template with their values:

| Variable                                | Description                                                                                                                                                 | Output example                                                                                                                                                                                   |
|-----------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| %{all_commits}                        | Messages from all commits in the merge request. Limited to 100 most recent commits. Skips commit bodies exceeding 100 KiB and merge commit messages.        | * Feature introduced <br><br> This commit implements feature <br> Changelog:added <br><br> * Bug fixed <br><br> * Documentation improved <br><br>This commit introduced better docs. |
| %{closes_issue}                       | A reference to the issue inferred from the source branch name, if there is one. Uses Related to instead of Closes when the project has automatic issue closing turned off. When a template uses this variable, the reference is not also appended to the end of the description. | Closes #123                                                                                                                                                                    |
