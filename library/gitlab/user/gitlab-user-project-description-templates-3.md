---
title: "Description templates: Supported variables in merge request templates (cont. 1)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/description_templates
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Description templates: Supported variables in merge request templates (cont. 1)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-description-templates.md
  - by-subject/gitlab/user/gitlab-user-project-description-templates-2.md
  - by-subject/gitlab/user/gitlab-user-project-description-templates-4.md
---

# Description templates

> Source: https://docs.gitlab.com/user/project/description_templates · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-11-25 · Task: Use Description templates: Supported variables in merge request templates (cont. 1).

## Supported variables in merge request templates (cont. 1)

| Variable                                | Description                                                                                                                                                 | Output example                                                                                                                                                                                   |
|-----------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| %{co_authored_by}                     | Names and emails of commit authors in a Co-authored-by Git commit trailer format. Limited to authors of 100 most recent commits in merge request.         | Co-authored-by: Zane Doe <zdoe@example.com> <br> Co-authored-by: Blake Smith <bsmith@example.com>                                                                                            |
| %{first_commit}                       | Full message of the first commit in merge request diff.                                                                                                     | Update README.md                                                                                                                                                                               |
| %{first_multiline_commit}             | Full message of the first commit that's not a merge commit and has more than one line in message body. Merge request title if all commits aren't multiline. | Update README.md <br><br> Improved project description in readme file.                                                                                                                       |

## Supported variables in merge request templates (cont. 2)

| Variable                                | Description                                                                                                                                                 | Output example                                                                                                                                                                                   |
|-----------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| %{first_multiline_commit_description} | Description (without the first line/title) of the first commit that's not a merge commit and has more than one line in message body.                        | Improved project description in readme file.                                                                                                                                                   |
| %{source_branch}                      | The name of the branch being merged.                                                                                                                        | my-feature-branch                                                                                                                                                                              |
| %{target_branch}                      | The name of the branch that the changes are applied to.                                                                                                     | main                                                                                                                                                                                           |
