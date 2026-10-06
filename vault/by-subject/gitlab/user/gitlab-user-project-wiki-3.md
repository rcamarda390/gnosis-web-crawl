---
title: "Wiki: From a template"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/wiki
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Wiki: From a template."
relates_to: ["gitlab-user-project-wiki", "gitlab-user-project-wiki-2", "gitlab-user-project-wiki-4"]
---

# Wiki

> Source: https://docs.gitlab.com/user/project/wiki · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Wiki: From a template.

## From a template

{{< history >}}

- Create a new wiki page directly from a template [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/474328) in GitLab 18.6.

{{< /history >}}

You can create a new wiki page from a [template](#create-a-template) if you have at least one
template in your project.

Prerequisites:

- You must have [created](#create-a-template) at least one template already.

{{< tabs >}}

{{< tab title="From template list" >}}

1. In the top bar, select **Search or go to** and find your project or group.
1. In the left sidebar, select **Plan** > **Wiki**.
1. Select **Templates** to view all available templates.
1. Next to the template you want to use, select **Create from template**.
1. The new page form opens with:
   - The template content pre-filled in the content area.
   - The template selected in the template dropdown list.
1. Enter a title for your new page.
1. Modify the content as needed.
1. Select **Create page**.

{{< /tab >}}

{{< tab title="From template page" >}}

1. In the top bar, select **Search or go to** and find your project or group.
1. In the left sidebar, select **Plan** > **Wiki**.
1. Select **Templates** to view all available templates.
1. Choose and select the template you want to use.
1. In the page header, select **Create from template**.
1. The new page form opens with the current template pre-selected and its content loaded.
1. Enter a title for your new page.
1. Modify the content as needed.
1. Select **Create page**.

{{< /tab >}}

{{< tab title="From new page form" >}}

1. In the top bar, select **Search or go to** and find your project or group.
1. In the left sidebar, select **Plan** > **Wiki**.
1. Select **New page**.
1. In the **Choose a template** dropdown list, select your desired template.
1. The template content is automatically loaded into the content area.
1. Enter a title for your page.
1. Modify the content as needed.
1. Select **Create page**.

{{< /tab >}}

{{< /tabs >}}

## Create or edit wiki pages locally

Wikis are based on Git repositories, so you can clone them locally and edit
them as you would do with every other Git repository. To clone a wiki repository
locally:

1. In the top bar, select **Search or go to** and find your project or group.
1. In the left sidebar, select **Plan** > **Wiki**.
1. Select **Wiki actions** ({{< icon name="ellipsis_v" >}}), then **Clone repository**.
1. Follow the on-screen instructions.

Files you add to your wiki locally must use one of the following
supported extensions, depending on the markup language you wish to use.
Files with unsupported extensions don't display when pushed to GitLab:

- Markdown extensions: `.mdown`, `.mkd`, `.mkdn`, `.md`, `.markdown`.
- AsciiDoc extensions: `.adoc`, `.ad`, `.asciidoc`.
- Other markup extensions: `.textile`, `.rdoc`, `.org`, `.creole`, `.wiki`, `.mediawiki`, `.rst`.
