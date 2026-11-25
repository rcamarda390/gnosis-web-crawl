---
title: "git git-tag"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-tag
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-tag."
relates_to:
  - by-subject/git/general/git-git-tag-2.md
---

# git git-tag

> Source: https://git-scm.com/docs/git-tag · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-tag.

## NAME

git-tag - Create, list, delete or verify tags

## SYNOPSIS

```
git tag [-a | -s | -u <key-id>] [-f] [-m <msg> | -F <file>] [-e]
	[(--trailer <token>[(=|:)<value>])…​]
	<tagname> [<commit> | <object>]
git tag -d <tagname>…​
git tag [-n[<num>]] -l [--contains <commit>] [--no-contains <commit>]
	[--points-at <object>] [--column[=<options>] | --no-column]
	[--create-reflog] [--sort=<key>] [--format=<format>]
	[--merged <commit>] [--no-merged <commit>] [<pattern>…​]
git tag -v [--format=<format>] <tagname>…​
```

## DESCRIPTION

Add a tag reference in refs/tags/, unless -d/-l/-v is given to delete, list or verify tags.

Unless -f is given, the named tag must not yet exist.

If one of -a, -s, or -u <key-id> is passed, the command creates a tag object, and requires a tag message. Unless -m <msg> or -F <file> is given, an editor is started for the user to type in the tag message.

If -m <msg> or -F <file> or --trailer <token>[=<value>] is given and -a, -s, and -u <key-id> are absent, -a is implied.

Otherwise, a tag reference that points directly at the given object (i.e., a lightweight tag) is created.

A cryptographically signed tag object will be created when -s or -u <key-id> is used. The signing backend (GPG, X.509, SSH, etc.) is controlled by the gpg.format configuration variable, defaulting to OpenPGP. When -u <key-id> is not used, the committer identity for the current user is used to find the key for signing. The configuration variable gpg.program is used to specify a custom signing binary.

Tag objects (created with -a, -s, or -u) are called "annotated" tags; they contain a creation date, the tagger name and e-mail, a tagging message, and an optional cryptographic signature. Whereas a "lightweight" tag is simply a name for an object (usually a commit object).

Annotated tags are meant for release while lightweight tags are meant for private or temporary object labels. For this reason, some git commands for naming objects (like git describe) will ignore lightweight tags by default.

## OPTIONS

  -a  --annotate

Make an unsigned, annotated tag object  -s  --sign

Make a cryptographically signed tag, using the default signing key. The signing backend used depends on the gpg.format configuration variable. The default key is determined by the backend. For GPG, it’s based on the committer’s email address, while for SSH it may be a specific key file or agent identity. See [git-config[1] ](/docs/git-config).  --no-sign

Override tag.gpgSign configuration variable that is set to force each and every tag to be signed.  -u <key-id>  --local-user=<key-id>

Make a cryptographically signed tag using the given key. The format of the <key-id> and the backend used depend on the gpg.format configuration variable. See [git-config[1] ](/docs/git-config).  -f  --force

Replace an existing tag with the given name (instead of failing)  -d  --delete

Delete existing tags with the given names.  -v  --verify

Verify the cryptographic signature of the given tags.  -n<num>

<num> specifies how many lines from the annotation, if any, are printed when using -l. Implies --list.

The default is not to print any annotation lines. If no number is given to -n, only the first line is printed. If the tag is not annotated, the commit message is displayed instead.   -l  --list

List tags. With optional <pattern>..., e.g. git tag --list v-*', list only the tags that match the pattern(s).

Running git tag without arguments also lists all tags. The pattern is a shell wildcard (i.e., matched using fnmatch(3)). Multiple patterns may be given; if any of them matches, the tag is shown.

This option is implicitly supplied if any other list-like option such as --contains is provided. See the documentation for each of those options for details.   --sort=<key>
