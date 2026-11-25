---
title: "git git-config: BUGS"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-config
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-11-25"
task: "Use git git-config: BUGS."
relates_to:
  - by-subject/git/general/git-git-config.md
  - by-subject/git/general/git-git-config-94.md
---

# git git-config

> Source: https://git-scm.com/docs/git-config · Verified against: git-scm.com docs Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use git git-config: BUGS.

## BUGS

When using the deprecated [section.subsection] syntax, changing a value will result in adding a multi-line key instead of a change, if the subsection is given with at least one uppercase character. For example when the config looks like

```
  [section.subsection]
    key = value1
```

and running git config section.Subsection.key value2 will result in

```
  [section.subsection]
    key = value1
    key = value2
```

## GIT

Part of the [git[1] ](/docs/git) suite

### config
