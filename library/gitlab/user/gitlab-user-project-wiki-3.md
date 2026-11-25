---
title: "Wiki: Create or edit wiki pages locally"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/wiki
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Wiki: Create or edit wiki pages locally."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-wiki.md
  - by-subject/gitlab/user/gitlab-user-project-wiki-2.md
  - by-subject/gitlab/user/gitlab-user-project-wiki-4.md
---

# Wiki

> Source: https://docs.gitlab.com/user/project/wiki · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Wiki: Create or edit wiki pages locally.

## Create or edit wiki pages locally

Wikis are based on Git repositories, so you can clone them locally and edit
them as you would do with every other Git repository. To clone a wiki repository
locally:

1. In the top bar, select and find your project or group.
1. In the left sidebar, select >.
1. Select , then.
1. Follow the on-screen instructions.

Files you add to your wiki locally must use one of the following
supported extensions, depending on the markup language you wish to use.
Files with unsupported extensions don't display when pushed to GitLab:

- Markdown extensions: .mdown, .mkd, .mkdn, .md, .markdown.
- AsciiDoc extensions: .adoc, .ad, .asciidoc.
- Other markup extensions: .textile, .rdoc, .org, .creole, .wiki, .mediawiki, .rst.

## Special characters in page paths

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/133521) front matter based titles in GitLab 16.7 [with feature flags](https://docs.gitlab.com/administration/feature_flags/_index.md) named wiki_front_matter and wiki_front_matter_title. Disabled by default.
- Feature flags [wiki_front_matter](https://gitlab.com/gitlab-org/gitlab/-/issues/435056) and [wiki_front_matter_title](https://gitlab.com/gitlab-org/gitlab/-/issues/428259) enabled by default in GitLab 17.2.
- Feature flags wiki_front_matter and wiki_front_matter_title removed in GitLab 17.3.

Wiki pages are stored as files in a Git repository, and by default, the filename of
a page is also its title. Certain characters in the filename have a special meaning:

- Spaces are converted into hyphens when storing a page.
- Hyphens (-) are converted back into spaces when displaying a page.
- Slashes (/) are used as path separators, and can't be displayed in titles. If you
  create a file with a title containing / characters, GitLab creates all the subdirectories
  needed to build that path. For example, a title of docs/my-page creates a wiki
  page with a path /wikis/docs/my-page.

To circumvent these limitations, you can also store the title of a wiki page in a
front matter block before a page's contents. For example:

```yaml
---
title: Page title
---
```

## Length restrictions for file and directory names

Many common file systems have a [limit of 255 bytes](https://en.wikipedia.org/wiki/Comparison_of_file_systems#Limits)
for file and directory names. Git and GitLab both support paths exceeding
those limits. However, if your file system enforces these limits, you cannot check out a
local copy of a wiki that contains filenames exceeding this limit. To prevent this
problem, the GitLab web interface and API enforce these limits:

- 245 bytes for filenames (reserving 10 bytes for the file extension).
- 255 bytes for directory names.

Non-ASCII characters take up more than one byte.

While you can still create files locally that exceed these limits, your teammates
might not be able to check out the wiki locally afterward.
