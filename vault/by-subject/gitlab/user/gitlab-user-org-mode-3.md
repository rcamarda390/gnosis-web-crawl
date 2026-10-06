---
title: "Org mode: Comments"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/org_mode
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Org mode: Comments."
relates_to: ["gitlab-user-org-mode", "gitlab-user-org-mode-2", "gitlab-user-org-mode-4"]
---

# Org mode

> Source: https://docs.gitlab.com/user/org_mode · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Org mode: Comments.

## Comments

Lines that start with `#` followed by a space aren't rendered:

```org
Visible before.

# This line is a comment and isn't rendered.

Visible after.
```

When rendered, the example looks similar to:

> Visible before.
>
> Visible after.

Content between `#+BEGIN_COMMENT` and `#+END_COMMENT` isn't rendered:

```org
Visible before the block.

#+BEGIN_COMMENT
This entire block is a comment.
None of these lines are rendered.
#+END_COMMENT

Visible after the block.
```

When rendered, the example looks similar to:

> Visible before the block.
>
> Visible after the block.

A heading marked with `COMMENT` right after the heading markers,
and everything nested under it, isn't rendered:

```org
* Visible heading

Some visible text.

* COMMENT Hidden heading

This text isn't rendered.

** Nested under hidden heading

This text isn't rendered either.

* Another visible heading
```

Only `Visible heading` and `Another visible heading`, and the text between them,
appear in the rendered output.

## Text blocks

`#+BEGIN_QUOTE` and `#+END_QUOTE` create a quoted block:

```org
#+BEGIN_QUOTE
Everything should be made as simple as possible,
but not any simpler ---Albert Einstein
#+END_QUOTE
```

When rendered, the example looks similar to:

> > Everything should be made as simple as possible,
> > but not any simpler —Albert Einstein

`#+BEGIN_EXAMPLE` and `#+END_EXAMPLE` create a preformatted text block:

```org
#+BEGIN_EXAMPLE
Here is an example.
#+END_EXAMPLE
```

When rendered, the example looks similar to:

> ```plaintext
> Here is an example.
> ```

A colon (`:`) and a space also creates a preformatted text block:

```org
: Here is an example.
```

When rendered, the example looks similar to:

> ```plaintext
> Here is an example.
> ```

## Source code blocks

`#+BEGIN_SRC` and `#+END_SRC` with a language name create a syntax-highlighted code block:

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

GitLab uses the [Rouge Ruby library](https://github.com/rouge-ruby/rouge) for syntax highlighting.
For a list of supported languages, see the
[Rouge project wiki](https://github.com/rouge-ruby/rouge/wiki/List-of-supported-languages-and-lexers).

Adding `:exports both` to the block header includes the execution results (`#+RESULTS:`)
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
> print([data["username"], data["email"]])
> ```
>
> ```python
> ['Bret', 'Sincere@april.biz']
> ```

## Diagrams and flowcharts

You can generate diagrams from text in a source code block, the same way as in
[GitLab Flavored Markdown](markdown.md#diagrams-and-flowcharts).

### Mermaid

```org
#+BEGIN_SRC mermaid
graph TD;
    A-->B;
    A-->C;
    B-->D;
    C-->D;
#+END_SRC
```

When rendered, the example looks similar to:

```mermaid
graph TD;
    A-->B;
    A-->C;
    B-->D;
    C-->D;
```

### PlantUML

PlantUML integration is enabled on GitLab.com.
To make PlantUML available on GitLab Self-Managed,
a GitLab administrator [must enable it](../administration/integration/plantuml.md).

```org
#+BEGIN_SRC plantuml
Bob -> Alice : hello
Alice -> Bob : hi
#+END_SRC
```
