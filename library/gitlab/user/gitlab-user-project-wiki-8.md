---
title: "Wiki: Link an external wiki"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/wiki
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Wiki: Link an external wiki."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-wiki.md
  - by-subject/gitlab/user/gitlab-user-project-wiki-7.md
  - by-subject/gitlab/user/gitlab-user-project-wiki-9.md
---

# Wiki

> Source: https://docs.gitlab.com/user/project/wiki · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Wiki: Link an external wiki.

## Link an external wiki

To add a link to an external wiki from a project's left sidebar:

1. In the top bar, select and find your project.
1. In the left sidebar, select >.
1. Select.
1. Add the URL to your external wiki.
1. Optional. Select.
1. Select.

You can now see the option from your project's
left sidebar.

When you enable this integration, the link to the external
wiki doesn't replace the link to the internal wiki.
To hide the internal wiki from the sidebar, disable the project's wiki.

To hide the link to an external wiki:

1. In the top bar, select and find your project.
1. In the left sidebar, select >.
1. Select.
1. Under, clear the checkbox.
1. Select.

## Disable the project's wiki

To disable a project's internal wiki:

1. In the top bar, select and find your project.
1. In the left sidebar, select >.
1. Expand.
1. Scroll down to find and turn off the toggle (in gray).
1. Select.

The internal wiki is now disabled, and users and project members:

- Cannot find the link to the wiki from the project's sidebar.
- Cannot add, delete, or edit wiki pages.
- Cannot view any wiki page.

Previously added wiki pages are preserved in case you
want to re-enable the wiki. To re-enable it, repeat the process
to disable the wiki but toggle it on (in blue).

## Rich text editor

GitLab provides a rich text editing experience for GitLab Flavored Markdown in wikis.

Support includes:

- Formatting text, including using bold, italics, block quotes, headings, and inline code.
- Formatting ordered lists, unordered lists, and checklists.
- Creating and editing table structure.
- Inserting and formatting code blocks with syntax highlighting.
- Previewing Mermaid, PlantUML, and Kroki diagrams.

### Use the rich text editor

- Immersive editor:
  - [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/231662) in GitLab 19.1 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named wiki_immersive_editor. Enabled by default.
  - [Generally available](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/238053) in GitLab 19.2. Feature flags wiki_immersive_editor removed.

1. Create a new wiki page, or edit an existing one.
1. Select Markdown as your format. Select 
    in the editor header to change the format.
1. In the editor's header, select.
1. Customize your page's content using the various formatting options available in the rich text editor.
1. Select for a new page, or for an existing page.

To switch back to plain text, select.

See also:

- [Rich text editor](https://docs.gitlab.com/rich_text_editor.md)

### GitLab Flavored Markdown support

Supporting all GitLab Flavored Markdown content types in the rich text editor is a work in progress.
For the status of the ongoing development for CommonMark and GitLab Flavored Markdown support, read:

- [Basic Markdown formatting extensions](https://gitlab.com/groups/gitlab-org/-/epics/5404) epic.
- [GitLab Flavored Markdown extensions](https://gitlab.com/groups/gitlab-org/-/epics/5438) epic.

## Track wiki events

GitLab tracks wiki creation, deletion, and update events. These events are displayed on the following pages:

- [User profile](by-subject/gitlab/user/gitlab-user-profile.md).
- Activity pages, depending on the type of wiki:
  - [Group activity](https://docs.gitlab.com/group/manage.md#view-group-activity).
  - [Project activity](by-subject/gitlab/user/gitlab-user-project-working-with-projects.md).

Commits to wikis are not counted in [repository analytics](by-subject/gitlab/user/gitlab-user-analytics-repository-analytics.md).
