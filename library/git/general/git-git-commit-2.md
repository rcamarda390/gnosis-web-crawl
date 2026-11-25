---
title: "git git-commit: OPTIONS (cont. 1)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-commit
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-commit: OPTIONS (cont. 1)."
relates_to:
  - by-subject/git/general/git-git-commit.md
  - by-subject/git/general/git-git-commit-3.md
---

# git git-commit

> Source: https://git-scm.com/docs/git-commit · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-commit: OPTIONS (cont. 1).

## OPTIONS (cont. 1)

The commit created by plain --fixup=<commit> has a title composed of "fixup!" followed by the title of <commit>, and is recognized specially by git rebase --autosquash. The -m option may be used to supplement the log message of the created commit, but the additional commentary will be thrown away once the "fixup!" commit is squashed into <commit> by git rebase --autosquash.

The commit created by --fixup=amend:<commit> is similar but its title is instead prefixed with "amend!". The log message of <commit> is copied into the log message of the "amend!" commit and opened in an editor so it can be refined. When git rebase --autosquash squashes the "amend!" commit into <commit>, the log message of <commit> is replaced by the refined log message from the "amend!" commit. It is an error for the "amend!" commit’s log message to be empty unless --allow-empty-message is specified.

--fixup=reword:<commit> is shorthand for --fixup=amend:<commit> --only. It creates an "amend!" commit with only a log message (ignoring any changes staged in the index). When squashed by git rebase --autosquash, it replaces the log message of <commit> without making any other changes.

Neither "fixup!" nor "amend!" commits change authorship of <commit> when applied by git rebase --autosquash. See [git-rebase[1] ](/docs/git-rebase) for details.   --squash=<commit>

Construct a commit message for use with git rebase --autosquash. The commit message title is taken from the specified commit with a prefix of "squash! ". Can be used with additional commit message options (-m/-c/-C/-F). See [git-rebase[1] ](/docs/git-rebase) for details.  --reset-author

When used with -C/-c/--amend options, or when committing after a conflicting cherry-pick, declare that the authorship of the resulting commit now belongs to the committer. This also renews the author timestamp.  --short

## OPTIONS (cont. 2)

When doing a dry-run, give the output in the short-format. See [git-status[1] ](/docs/git-status) for details. Implies --dry-run.  --branch

Show the branch and tracking info even in short-format. See [git-status[1] ](/docs/git-status) for details.  --porcelain

When doing a dry-run, give the output in a porcelain-ready format. See [git-status[1] ](/docs/git-status) for details. Implies --dry-run.  --long

When doing a dry-run, give the output in the long-format. This is the default output of [git-status[1] ](/docs/git-status). Implies --dry-run.  -z  --null

When showing short or porcelain [git-status[1] ](/docs/git-status) output, print the filename verbatim and terminate the entries with NUL, instead of LF. If no format is given, implies the --porcelain output format. Without the -z option, filenames with "unusual" characters are quoted as explained for the configuration variable core.quotePath (see [git-config[1] ](/docs/git-config)).  -F <file>  --file=<file>

Take the commit message from <file>. Use - to read the message from the standard input.  --author=<author>

Override the commit author. Specify an explicit author using the standard A U Thor <author@example.com> format. Otherwise <author> is assumed to be a pattern and is used to search for an existing commit by that author (i.e. git rev-list --all -i --author=<author>); the commit author is then copied from the first such commit found.  --date=<date>

Override the author date used in the commit.  -m <msg>  --message=<msg>

Use <msg> as the commit message. If multiple -m options are given, their values are concatenated as separate paragraphs.

The -m option is mutually exclusive with -c, -C, and -F.   -t <file>  --template=<file>
