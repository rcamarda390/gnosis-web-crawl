---
title: "Wiki: Move or rename a wiki page"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/wiki
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Wiki: Move or rename a wiki page."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-wiki.md
  - by-subject/gitlab/user/gitlab-user-project-wiki-4.md
  - by-subject/gitlab/user/gitlab-user-project-wiki-6.md
---

# Wiki

> Source: https://docs.gitlab.com/user/project/wiki · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Wiki: Move or rename a wiki page.

## Move or rename a wiki page

- Redirects for moved or renamed wiki pages [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/257892) in GitLab 17.1 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named wiki_redirection. Enabled by default.
- Separation of page title and path [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/30758) in GitLab 17.2 [with feature flags](https://docs.gitlab.com/administration/feature_flags/_index.md) named wiki_front_matter and wiki_front_matter_title. Enabled by default.
- Feature flags wiki_redirection, wiki_front_matter, and wiki_front_matter_title removed in GitLab 17.3.

In GitLab 17.1 and later, when you move or rename a page, a redirect is
automatically set up from the old page to the new page. A list of redirects
is stored in the .gitlab/redirects.yml file in the wiki repository.

For more information about the page history after a move, see
history of moved or renamed pages.

Prerequisites:

- You must have the Developer, Maintainer, or Owner role.

1. In the top bar, select and find your project or group.
1. In the left sidebar, select >.
1. Go to the page you want to move or rename.
1. Select.
1. In the editor header, select .
1. To move the page, change the field. For example,
   if you have a wiki page called About under Company and you want to
   move it to the wiki's root, change the from About to /About.
1. To rename the page, change the.
1. Select.

## Export a wiki page

You can export a wiki page as a PDF file:

1. In the top bar, select and find your project or group.
1. In the left sidebar, select >.
1. Go to the page you want to export.
1. In the upper right, select , then select.

A PDF of the wiki page is created.

## Creating diagrams in the wiki using Draw.io

With the diagrams.net integration, you can create and embed SVG diagrams on wiki pages. The diagram editor is available in both the plain text editor and the rich text editor.

On GitLab.com, this integration is enabled for all users and does not require any additional configuration.

On GitLab Self-Managed, you can integrate with the free diagrams.net website or host your own diagrams.net site in offline environments.

To set up the integration, you must:

1. Choose to integrate with the free diagrams.net website or configure your diagrams.net server.
1. Enable the integration.

After completing the integration, the diagrams.net editor opens with the URL you provided.

## Wiki page templates

You can create templates to use when creating new pages, or to apply
to existing pages. Templates are wiki pages that are stored in the templates/
directory in the wiki repository.

## Create a template

Prerequisites:

- You must have the Developer, Maintainer, or Owner role.

1. In the top bar, select and find your project or group.
1. In the left sidebar, select >.
1. Select , then.
1. Select.
1. Enter the template title, format, and content.

The template path is generated from the title and cannot be edited. To rename a template,
change its title. The title is stored only as part of the path, so applying the template
to a page does not insert any title metadata into the page content. To create nested
templates, use / as a path separator in the title.

Templates of a particular format can only be applied to pages of the same format.
For example, Markdown templates only apply to Markdown pages.

## Apply a template

When you are creating or editing a wiki page,
you can apply a template.

Prerequisites:

- You must have created at least one template already.

1. In the section, select the dropdown list.
1. Select a template from the list.
   If the page already has some content, a warning displays indicating that the existing content will be overwritten.
1. To replace the content with the template, select.
