---
title: "Org mode: Text blocks"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/org_mode
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Org mode: Text blocks."
relates_to:
  - by-subject/gitlab/user/gitlab-user-org-mode.md
  - by-subject/gitlab/user/gitlab-user-org-mode-2.md
---

# Org mode

> Source: https://docs.gitlab.com/user/org_mode · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Org mode: Text blocks.

## Text blocks

#+BEGIN_QUOTE and #+END_QUOTE create a quoted block:

```org
#+BEGIN_QUOTE
Everything should be made as simple as possible,
but not any simpler ---Albert Einstein
#+END_QUOTE
```

When rendered, the example looks similar to:

> > Everything should be made as simple as possible,
> > but not any simpler —Albert Einstein

#+BEGIN_EXAMPLE and #+END_EXAMPLE create a preformatted text block:

```org
#+BEGIN_EXAMPLE
Here is an example.
#+END_EXAMPLE
```

When rendered, the example looks similar to:

> ```plaintext
> Here is an example.
> ```

A colon (:) and a space also creates a preformatted text block:

```org
: Here is an example.
```

When rendered, the example looks similar to:

> ```plaintext
> Here is an example.
> ```

## Source code blocks

#+BEGIN_SRC and #+END_SRC with a language name create a syntax-highlighted code block:

```org
#+BEGIN_SRC python
import requests
data = requests.get("https://jsonplaceholder.typicode.com/users/1").json()
#+END_SRC
```

When rendered, the example looks similar to:

> ```python
> import requests
> data = requests.get("https://jsonplaceholder.typicode.com/users/1").json()
> ```

GitLab uses the [Rouge Ruby library](https://codeberg.org/rouge-ruby/rouge) for syntax highlighting.
For a list of supported languages, see the
[Rouge project](https://codeberg.org/rouge-ruby/rouge/src/branch/main/docs/Languages.md).

Adding :exports both to the block header includes the execution results (#+RESULTS:)
of a source block in the rendered output:

```org
#+BEGIN_SRC python :exports both :results output code
import requests
data = requests.get("https://jsonplaceholder.typicode.com/users/1").json()
print([data["username"], data["email"]])
#+END_SRC

#+RESULTS:
#+begin_src python
['Bret', 'Sincere@april.biz']
#+end_src
```

When rendered, the example looks similar to:

> ```python
> import requests
> data = requests.get("https://jsonplaceholder.typicode.com/users/1").json()
> print([data["username"], data["email"] ])
> ```
>
> ```python
> ['Bret', 'Sincere@april.biz']
> ```

## Diagrams and flowcharts

You can generate diagrams from text in a source code block, the same way as in
[GitLab Flavored Markdown](by-subject/gitlab/user/gitlab-user-markdown.md).

### Mermaid

```org
#+BEGIN_SRC mermaid
graph TD;
    accTitle: Basic Mermaid diagram example
    accDescr: Node A connects to nodes B and C, which both connect to node D.
    A-->B;
    A-->C;
    B-->D;
    C-->D;
#+END_SRC
```

When rendered, the example looks similar to:

```mermaid
graph TD;
    accTitle: Basic Mermaid diagram example
    accDescr: Node A connects to nodes B and C, which both connect to node D.
    A-->B;
    A-->C;
    B-->D;
    C-->D;
```

### PlantUML

PlantUML integration is enabled on GitLab.com.
To make PlantUML available on GitLab Self-Managed,
a GitLab administrator [must enable it](https://docs.gitlab.com/administration/integration/plantuml.md).

```org
#+BEGIN_SRC plantuml
Bob -> Alice : hello
Alice -> Bob : hi
#+END_SRC
```

## Math equations

Math written in a source code block with the language declared as math is rendered with
[KaTeX](https://github.com/KaTeX/KaTeX).
KaTeX only supports a [subset](https://katex.org/docs/supported.html) of LaTeX.

```org
#+BEGIN_SRC math
\left( \sum_{k=1}^n a_k b_k \right)^2 \leq \left( \sum_{k=1}^n a_k^2 \right) \left( \sum_{k=1}^n b_k^2 \right)
#+END_SRC
```

When rendered, the example looks like:

Example of math in GitLab

## GitLab Query Language (GLQL)

A source code block with the language declared as glql embeds a
[GitLab Query Language (GLQL)](by-subject/gitlab/user/gitlab-user-glql.md) view:

```yaml
#+BEGIN_SRC glql
display: table
title: GLQL table 🎉
description: This view lists my open issues
fields: title, state, health, epic, milestone, weight, updated
limit: 5
query: type = Issue AND group = "gitlab-org" AND assignee = currentUser() AND state = opened
#+END_SRC
```

When rendered, the example looks like:

A table listing issues assigned to the current user
