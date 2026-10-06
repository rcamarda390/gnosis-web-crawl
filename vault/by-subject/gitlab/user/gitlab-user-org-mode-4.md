---
title: "Org mode: Math equations"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/org_mode
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Org mode: Math equations."
relates_to: ["gitlab-user-org-mode", "gitlab-user-org-mode-3"]
---

# Org mode

> Source: https://docs.gitlab.com/user/org_mode · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Org mode: Math equations.

## Math equations

Math written in a source code block with the language declared as `math` is rendered with
[KaTeX](https://github.com/KaTeX/KaTeX).
KaTeX only supports a [subset](https://katex.org/docs/supported.html) of LaTeX.

```org
#+BEGIN_SRC math
\left( \sum_{k=1}^n a_k b_k \right)^2 \leq \left( \sum_{k=1}^n a_k^2 \right) \left( \sum_{k=1}^n b_k^2 \right)
#+END_SRC
```

When rendered, the example looks like:

![Example of math in GitLab](img/org_mode_math_v19_1.png)

## GitLab Query Language (GLQL)

A source code block with the language declared as `glql` embeds a
[GitLab Query Language (GLQL)](glql/_index.md) view:

<!--
Translation note: DO NOT TRANSLATE this example.
The example must stay untranslated to stay in sync with the image.
-->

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

![A table listing issues assigned to the current user](img/glql_table_v18_5.png)
