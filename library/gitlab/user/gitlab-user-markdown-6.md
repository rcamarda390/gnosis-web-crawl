---
title: "GitLab Flavored Markdown (GLFM): Links"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/markdown
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Flavored Markdown (GLFM): Links."
relates_to:
  - by-subject/gitlab/user/gitlab-user-markdown.md
  - by-subject/gitlab/user/gitlab-user-markdown-5.md
  - by-subject/gitlab/user/gitlab-user-markdown-7.md
---

# GitLab Flavored Markdown (GLFM)

> Source: https://docs.gitlab.com/user/markdown · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Flavored Markdown (GLFM): Links.

## Links

You can create links in multiple ways:

```markdown
- This line shows an [inline-style link](https://example.com)
- This line shows a [link to a repository file in the same directory](permissions.md)
- This line shows a [relative link to a file one directory higher](../_index.md)
- This line shows a [link that also has title text](https://example.com "This link takes you to Example!")
```

When rendered, the examples look similar to:

> - This line shows an [inline-style link](https://example.com)
> - This line shows a [link to a repository file in the same directory](https://docs.gitlab.com/user/permissions.md)
> - This line shows a [relative link to a file one directory higher](by-subject/gitlab/general/gitlab-user.md)
> - This line shows a [link that also has title text](https://example.com "This link takes you to Example!")

You cannot use relative links to reference project files in a wiki
page, or a wiki page in a project file. This limitation exists because wikis are always
in separate Git repositories in GitLab. For example, [I'm a reference-style link](https://docs.gitlab.com/user/style)
points to wikis/style only when the link is inside a wiki Markdown file.
For more information, see [Wiki-specific Markdown](https://docs.gitlab.com/user/project/wiki/markdown.md).

Use heading anchors to link to a specific section in a page:

```markdown
- This line links to [a section on a different Markdown page, using a `#` and the heading anchor](permissions.md#project-permissions)
- This line links to [a different section on the same page, using a `#` and the heading anchor](#heading-anchors)
```

When rendered, the examples look similar to:

> - This line links to [a section on a different Markdown page, using a # and the heading anchor](https://docs.gitlab.com/user/permissions.md#project-permissions)
> - This line links to a different section on the same page, using a # and the heading anchor

Using link references:

## Links (cont. 1)

  ```markdown
  - This line shows a [reference-style link, see below][Arbitrary case-insensitive reference text]
  - You can [use numbers for reference-style link definitions, see below][1]
  - Or leave it empty and use the [link text itself][], see below.

  Some text to show that the reference links can follow later.

  [arbitrary case-insensitive reference text]: https://www.mozilla.org/en-US/
  [1]: https://slashdot.org
  [link text itself]: https://about.gitlab.com/
  ```

When rendered, the example look similar to:

> - This line is a [reference-style link, see below](https://www.mozilla.org/en-US/)
> - You can [use numbers for reference-style link definitions, see below](https://slashdot.org)
> - Or leave it empty and use the [link text itself](https://about.gitlab.com/), see below.
>
> Some text to show that the reference links can follow later.

## URL auto-linking

Almost any URL you put into your text is auto-linked:

```markdown
- https://example.com
- ftp://ftp.us.debian.org/debian/
- smb://foo/bar/baz
- irc://irc.freenode.net/
- http://localhost:3000
```

When rendered, the example looks similar to:

> - <https://example.com>
> - <ftp://ftp.us.debian.org/debian/>
> - <a href="smb://foo/bar/baz">smb://foo/bar/baz</a>
> - <a href="irc://irc.freenode.net/">irc://irc.freenode.net/</a>
> - <http://localhost:3000>

Punctuation at the end of a URL, like a period or comma, is not part of the link.
