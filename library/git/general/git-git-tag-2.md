---
title: "git git-tag: OPTIONS (cont. 1)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-tag
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-tag: OPTIONS (cont. 1)."
relates_to:
  - by-subject/git/general/git-git-tag.md
  - by-subject/git/general/git-git-tag-3.md
---

# git git-tag

> Source: https://git-scm.com/docs/git-tag · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-tag: OPTIONS (cont. 1).

## OPTIONS (cont. 1)

Sort based on the key given. Prefix - to sort in descending order of the value. You may use the --sort=<key> option multiple times, in which case the last <key> becomes the primary key. Also supports "version:refname" or "v:refname" (tag names are treated as versions). The "version:refname" sort order can also be affected by the "versionsort.suffix" configuration variable. The keys supported are the same as those in git for-each-ref. Sort order defaults to the value configured for the tag.sort variable if it exists, or lexicographic order otherwise. See [git-config[1] ](/docs/git-config).  --color[=<when>]

Respect any colors specified in the --format option. The <when> field must be one of always, never, or auto (if <when> is absent, behave as if always was given).  -i  --ignore-case

Sorting and filtering tags are case insensitive.  --omit-empty

Do not print a newline after formatted refs where the format expands to the empty string.  --column[=<options>]  --no-column

Display tag listing in columns. See configuration variable column.tag for option syntax. --column and --no-column without options are equivalent to always and never respectively.

This option is only applicable when listing tags without annotation lines.   --contains [<commit>]

Only list tags which contain <commit> (HEAD if not specified). Implies --list.  --no-contains [<commit>]

Only list tags which don’t contain <commit> (HEAD if not specified). Implies --list.  --merged [<commit>]

Only list tags whose commits are reachable from <commit> (HEAD if not specified).  --no-merged [<commit>]

Only list tags whose commits are not reachable from <commit> (HEAD if not specified).  --points-at [<object>]

Only list tags of <object> (HEAD if not specified). Implies --list.  -m <msg>  --message=<msg>

Use <msg> (instead of prompting). If multiple -m options are given, their values are concatenated as separate paragraphs. Implies -a if none of -a, -s, or -u <key-id> is given.  -F <file>  --file=<file>

## OPTIONS (cont. 2)

Take the tag message from <file>. Use - to read the message from the standard input. Implies -a if none of -a, -s, or -u <key-id> is given.  --trailer <token>[(=|:)<value>]

Specify a (<token>, <value>) pair that should be applied as a trailer. (e.g. git tag --trailer "Custom-Key: value" will add a "Custom-Key" trailer to the tag message.) The trailer.* configuration variables ([git-interpret-trailers[1] ](/docs/git-interpret-trailers)) can be used to define if a duplicated trailer is omitted, where in the run of trailers each trailer would appear, and other details. The trailers can be extracted in git tag --list, using --format="%(trailers)" placeholder.  -e  --edit

Let further edit the message taken from file with -F and command line with -m.  --cleanup=<mode>

Set how the tag message is cleaned up. The <mode> can be one of verbatim, whitespace and strip. The strip mode is default. The verbatim mode does not change message at all, whitespace removes just leading/trailing whitespace lines and strip removes both whitespace and commentary.  --create-reflog

Create a reflog for the tag. To globally enable reflogs for tags, see core.logAllRefUpdates in [git-config[1] ](/docs/git-config). The negated form --no-create-reflog only overrides an earlier --create-reflog, but currently does not negate the setting of core.logAllRefUpdates.  --format=<format>

A string that interpolates %(fieldname) from a tag ref being shown and the object it points at. The format is the same as that of [git-for-each-ref[1] ](/docs/git-for-each-ref). When unspecified, defaults to %(refname:strip=2).  <tagname>

The name of the tag to create, delete, or describe. The new tag name must pass all checks defined by [git-check-ref-format[1] ](/docs/git-check-ref-format). Some of these checks may restrict the characters allowed in a tag name.  <commit>  <object>

The object that the new tag will refer to, usually a commit. Defaults to HEAD.
