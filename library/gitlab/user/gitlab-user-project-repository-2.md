---
title: "Repository: Repository languages"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/repository
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Repository: Repository languages."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-repository.md
  - by-subject/gitlab/user/gitlab-user-project-repository-3.md
---

# Repository

> Source: https://docs.gitlab.com/user/project/repository · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Repository: Repository languages.

## Repository languages

GitLab detects programming languages used in the default branch.
This information is displayed on the Project overview page.

Repository Languages bar

When new files are added, this information can take up to five minutes to update.

### Add repository languages

Not all files are detected and listed on the Project overview page. Documentation,
vendor code, and [most markup languages](https://docs.gitlab.com/user/project/files/_index.md#supported-markup-languages) are excluded.
To view a list of supported files and languages, see [supported data types](https://github.com/github/linguist/blob/master/lib/linguist/languages.yml).

To change this behavior and include additional file types in the default settings:

1. In your repository's root directory, create a file named .gitattributes.
1. Add a line that tells GitLab to include a specific file type. For example,
   to enable .proto files, add the following:

   ```plaintext
   *.proto linguist-detectable=true
   ```

This feature can use excessive CPU. If you experience an issue, see the
[excessive CPU use](https://docs.gitlab.com/user/project/files/_index.md#repository-languages-excessive-cpu-use) troubleshooting section.

## Repository license

GitLab detects the license for a project from a file such as LICENSE or
COPYING in the root of the default branch.
When the root has more than one license file, GitLab prefers LICENSE, COPYING,
and their .md or .txt versions over a variant such as LICENSE-3RD-PARTY.md.
GitLab displays the detected license on the
[project overview](by-subject/gitlab/user/gitlab-user-project-working-with-projects.md) and when you view the license file.

GitLab compares the license text against the SPDX License List.
If the text does not match a license in that list, the project overview shows LICENSE,
and the license file view shows Other.

[License templates](https://docs.gitlab.com/user/project/web_editor.md#from-a-template), including custom instance and group templates,
do not affect license detection.

## Repository contributor analytics

You can view a line chart with the number of commits to the selected project branch over time,
and line charts with the number of commits by each project member.
For more information, see [contributor analytics](by-subject/gitlab/user/gitlab-user-analytics-contributor-analytics.md).

## Repository history graph

A repository graph displays a visual history of the repository network, including branches and merges.
This graph helps you see the flow of changes in the repository.

To view the repository history graph, go to your project's Code > Repository graph.

A graph showing the flow of commits in a repository.

## Repository path changes

When a repository path changes, GitLab handles the transition from the
old location to the new one with a redirect.

When you [rename a user](by-subject/gitlab/user/gitlab-user-profile.md),
[change a group path](https://docs.gitlab.com/group/manage.md#change-a-groups-path), or [rename a repository](by-subject/gitlab/user/gitlab-user-project-working-with-projects.md):

- URLs for the namespace and everything under it, like projects, are
  redirected to the new URLs.
- Git remote URLs for projects under the
  namespace redirect to the new remote URL. When you push or pull to a
  repository that has changed location, a warning message to update
  your remote is displayed. Automation scripts or Git clients continue to
  work after a rename.
- The redirects are available as long as the original path is not claimed by
  another group, user, or project.
- [API redirects](https://docs.gitlab.com/api/rest/_index.md#redirects) might need to be followed explicitly.

After you change a path, you must update the existing URL in the following resources:

- [Include statements](https://docs.gitlab.com/ci/yaml/includes.md) except [include:component](by-subject/gitlab/ci/gitlab-ci-components.md),
  otherwise pipelines fail with a syntax error. CI/CD component references can follow redirects.
- Namespaced API calls that use the [encoded path](https://docs.gitlab.com/api/rest/_index.md#namespaced-paths)
  instead of the numeric namespace and project IDs.
- [Docker image references](by-subject/gitlab/ci/gitlab-ci-yaml.md).
- Variables that specify a project or namespace.
- [CODEOWNERS file](https://docs.gitlab.com/user/codeowners/_index.md#codeowners-file).
