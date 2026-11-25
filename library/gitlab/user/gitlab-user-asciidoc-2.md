---
title: "AsciiDoc: Includes"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/asciidoc
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use AsciiDoc: Includes."
relates_to:
  - by-subject/gitlab/user/gitlab-user-asciidoc.md
  - by-subject/gitlab/user/gitlab-user-asciidoc-3.md
---

# AsciiDoc

> Source: https://docs.gitlab.com/user/asciidoc · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-11-25 · Task: Use AsciiDoc: Includes.

## Includes

> [!note]
> [Wiki pages](by-subject/gitlab/user/gitlab-user-project-wiki.md) created with the AsciiDoc
> format are saved with the file extension .asciidoc. When working with AsciiDoc wiki
> pages, change the filename from .adoc to .asciidoc.

```plaintext
include::basics.adoc[]
```

```plaintext
// you can also include other files from you repository
[,language]
----
include::my_code_file.language[]
----
```

To guarantee good system performance and prevent malicious documents from causing
problems, GitLab enforces a maximum limit on the number of include directives
processed in any one document. By default, a document can have up to 32 include directives, which is
inclusive of transitive dependencies. To customize the number of processed includes directives, change
the application setting asciidoc_max_includes with the
[application settings API](https://docs.gitlab.com/api/settings.md#available-settings).

> [!note]
> The current maximum allowed value for asciidoc_max_includes is 64. If the value is
> too high, it might cause performance issues in some situations.

To use includes from separate pages or external URLs, enable the allow-uri-read
in [application settings](https://docs.gitlab.com/administration/wikis/_index.md#allow-uri-includes-for-asciidoc).

```plaintext
// define application setting allow-uri-read to true to allow content to be read from URI
include::https://example.org/installation.adoc[]
```

## Attributes

### User-defined

```plaintext
// define attributes in the document header
:name: value
```

```plaintext
:url-gem: https://rubygems.org/gems/asciidoctor

You can download and install Asciidoctor {asciidoctor-version} from {url-gem}.
C{pp} is not required, only Ruby.
Use a leading backslash to output a word enclosed in curly braces, like \{name}.
```

### Environment

GitLab sets the following environment attributes:

| Attribute       | Description                                                                                                            |
| :-------------- | :--------------------------------------------------------------------------------------------------------------------- |
| docname       | Root name of the source document (no leading path or file extension).                                                  |
| outfilesuffix | File extension corresponding to the backend output (defaults to .adoc to make inter-document cross references work). |

## Blocks

```plaintext
--
open - a general-purpose content wrapper; useful for enclosing content to attach to a list item
--
```

```plaintext
// recognized types include CAUTION, IMPORTANT, NOTE, TIP, and WARNING
// enable admonition icons by setting `:icons: font` in the document header
[NOTE]
====
admonition - a notice for the reader, ranging in severity from a tip to an alert
====
```

```plaintext
====
example - a demonstration of the concept being documented
====
```

```plaintext
.Toggle Me
[%collapsible]
====
collapsible - these details are revealed by clicking the title
====
```

```plaintext
****
sidebar - auxiliary content that can be read independently of the main content
****
```

```plaintext
....
literal - an exhibit that features program output
....
```

```plaintext
----
listing - an exhibit that features program input, source code, or the contents of a file
----
```

```plaintext
[,language]
----
source - a listing that is embellished with (colorized) syntax highlighting
----
```

````plaintext
\```language
fenced code - a shorthand syntax for the source block
\```
````

```plaintext
[,attribution,citetitle]
____
quote - a quotation or excerpt; attribution with title of source are optional
____
```

```plaintext
[verse,attribution,citetitle]
____
verse - a literary excerpt, often a poem; attribution with title of source are optional
____
```

```plaintext
++++
pass - content passed directly to the output document; often raw HTML
++++
```

```plaintext
// activate stem support by adding `:stem:` to the document header
[stem]
++++
x = y^2
++++
```

```plaintext
////
comment - content which is not included in the output document
////
```
