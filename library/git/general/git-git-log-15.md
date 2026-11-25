---
title: "git git-log: PRETTY FORMATS (cont. 3)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-log
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-log: PRETTY FORMATS (cont. 3)."
relates_to:
  - by-subject/git/general/git-git-log.md
  - by-subject/git/general/git-git-log-14.md
  - by-subject/git/general/git-git-log-16.md
---

# git git-log

> Source: https://git-scm.com/docs/git-log · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-log: PRETTY FORMATS (cont. 3).

## PRETTY FORMATS (cont. 3)

similar to %>(<n>), %>|(<m>) respectively, except that if the next placeholder takes more spaces than given and there are spaces on its left, use those spaces  %><(<n>)  %><|(<m>)

similar to %<(<n>), %<|(<m>) respectively, but padding both sides (i.e. the text is centered)
-

Placeholders that expand to information extracted from the commit:

  %H

commit hash  %h

abbreviated commit hash  %T

tree hash  %t

abbreviated tree hash  %P

parent hashes  %p

abbreviated parent hashes  %an

author name  %aN

author name (respecting .mailmap, see [git-shortlog[1] ](/docs/git-shortlog) or [git-blame[1] ](/docs/git-blame))  %ae

author email  %aE

author email (respecting .mailmap, see [git-shortlog[1] ](/docs/git-shortlog) or [git-blame[1] ](/docs/git-blame))  %al

author email local-part (the part before the @ sign)  %aL

author local-part (see %al) respecting .mailmap, see [git-shortlog[1] ](/docs/git-shortlog) or [git-blame[1] ](/docs/git-blame))  %ad

author date (format respects --date= option)  %aD

author date, RFC2822 style  %ar

author date, relative  %at

author date, UNIX timestamp  %ai

author date, ISO 8601-like format  %aI

author date, strict ISO 8601 format  %as

author date, short format (YYYY-MM-DD)  %ah

author date, human style (like the --date=human option of [git-rev-list[1] ](/docs/git-rev-list))  %cn

committer name  %cN

committer name (respecting .mailmap, see [git-shortlog[1] ](/docs/git-shortlog) or [git-blame[1] ](/docs/git-blame))  %ce

committer email  %cE

committer email (respecting .mailmap, see [git-shortlog[1] ](/docs/git-shortlog) or [git-blame[1] ](/docs/git-blame))  %cl

committer email local-part (the part before the @ sign)  %cL

committer local-part (see %cl) respecting .mailmap, see [git-shortlog[1] ](/docs/git-shortlog) or [git-blame[1] ](/docs/git-blame))  %cd

committer date (format respects --date= option)  %cD

committer date, RFC2822 style  %cr

committer date, relative  %ct

committer date, UNIX timestamp  %ci

## PRETTY FORMATS (cont. 4)

committer date, ISO 8601-like format  %cI

committer date, strict ISO 8601 format  %cs

committer date, short format (YYYY-MM-DD)  %ch

committer date, human style (like the --date=human option of [git-rev-list[1] ](/docs/git-rev-list))  %d

ref names, like the --decorate option of [git-log[1] ](/docs/git-log)  %D

ref names without the " (", ")" wrapping.  %(count)

the number of a patch within a patch series. Used only in --commit-list-format in format-patch  %(total)

the total number of patches in a patch series. Used only in --commit-list-format in format-patch  %(decorate[:<option>,...])

ref names with custom decorations. The decorate string may be followed by a colon and zero or more comma-separated options. Option values may contain literal formatting codes. These must be used for commas (%x2C) and closing parentheses (%x29), due to their role in the option syntax.

  prefix=<value>

Shown before the list of ref names. Defaults to " (".  suffix=<value>

Shown after the list of ref names. Defaults to ")".  separator=<value>

Shown between ref names. Defaults to ", ".  pointer=<value>

Shown between HEAD and the branch it points to, if any. Defaults to " → ".  tag=<value>

Shown before tag names. Defaults to "tag: ".

For example, to produce decorations with no wrapping or tag annotations, and spaces as separators:

```
    %(decorate:prefix=,suffix=,tag=,separator= )
```

  %(describe[:<option>,...])

human-readable name, like [git-describe[1] ](/docs/git-describe); empty string for undescribable commits. The describe string may be followed by a colon and zero or more comma-separated options. Descriptions can be inconsistent when tags are added or removed at the same time.

  tags[=<bool-value>]

Instead of only considering annotated tags, consider lightweight tags as well.  abbrev=<number>
