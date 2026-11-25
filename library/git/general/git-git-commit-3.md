---
title: "git git-commit: OPTIONS (cont. 3)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-commit
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-commit: OPTIONS (cont. 3)."
relates_to:
  - by-subject/git/general/git-git-commit.md
  - by-subject/git/general/git-git-commit-2.md
  - by-subject/git/general/git-git-commit-4.md
---

# git git-commit

> Source: https://git-scm.com/docs/git-commit · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-commit: OPTIONS (cont. 3).

## OPTIONS (cont. 3)

When editing the commit message, start the editor with the contents in <file>. The commit.template configuration variable is often used to give this option implicitly to the command. This mechanism can be used by projects that want to guide participants with some hints on what to write in the message in what order. If the user exits the editor without editing the message, the commit is aborted. This has no effect when a message is given by other means, e.g. with the -m or -F options.  -s  --signoff  --no-signoff

Add a Signed-off-by trailer by the committer at the end of the commit log message. The meaning of a signoff depends on the project to which you’re committing. For example, it may certify that the committer has the rights to submit the work under the project’s license or agrees to some contributor representation, such as a Developer Certificate of Origin. (See [https://developercertificate.org](https://developercertificate.org) for the one used by the Linux kernel and Git projects.) Consult the documentation or leadership of the project to which you’re contributing to understand how the signoffs are used in that project.

The --no-signoff option can be used to countermand an earlier --signoff option on the command line.

Git does not (and will not) have a configuration variable to enable the --signoff command line option by default; see the commit.signoff entry in [gitfaq[7] ](/docs/gitfaq) for more details.   --trailer <token>[(=|:)<value>]

## OPTIONS (cont. 4)

Specify a (<token>, <value>) pair that should be applied as a trailer. (e.g. git commit --trailer "Signed-off-by:C O Mitter \  <committer@example.com>" --trailer "Helped-by:C O Mitter \  <committer@example.com>" will add the Signed-off-by trailer and the Helped-by trailer to the commit message.) The trailer.* configuration variables ([git-interpret-trailers[1] ](/docs/git-interpret-trailers)) can be used to define if a duplicated trailer is omitted, where in the run of trailers each trailer would appear, and other details.  -n  --verify  --no-verify

Bypass the pre-commit and commit-msg hooks. See also [githooks[5] ](/docs/githooks).  --allow-empty

Usually recording a commit that has the exact same tree as its sole parent commit is a mistake, and the command prevents you from making such a commit. This option bypasses the safety, and is primarily for use by foreign SCM interface scripts.  --allow-empty-message

Create a commit with an empty commit message without using plumbing commands like [git-commit-tree[1] ](/docs/git-commit-tree). Like --allow-empty, this command is primarily for use by foreign SCM interface scripts.  --cleanup=<mode>

Determine how the supplied commit message should be cleaned up before committing. The <mode> can be strip, whitespace, verbatim, scissors or default.

  strip

Strip leading and trailing empty lines, trailing whitespace, commentary and collapse consecutive empty lines.  whitespace

Same as strip except #commentary is not removed.  verbatim

Do not change the message at all.  scissors

Same as whitespace except that everything from (and including) the line found below is truncated, if the message is to be edited. "#" can be customized with core.commentChar.

```
# ------------------------ >8 ------------------------
```

    default

Same as strip if the message is to be edited. Otherwise whitespace.

The default can be changed by the commit.cleanup configuration variable (see [git-config[1] ](/docs/git-config)).   -e  --edit
