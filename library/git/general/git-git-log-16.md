---
title: "git git-log: PRETTY FORMATS (cont. 5)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-log
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-log: PRETTY FORMATS (cont. 5)."
relates_to:
  - by-subject/git/general/git-git-log.md
  - by-subject/git/general/git-git-log-15.md
  - by-subject/git/general/git-git-log-17.md
---

# git git-log

> Source: https://git-scm.com/docs/git-log · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-log: PRETTY FORMATS (cont. 5).

## PRETTY FORMATS (cont. 5)

Instead of using the default number of hexadecimal digits (which will vary according to the number of objects in the repository with a default of 7) of the abbreviated object name, use <number> digits, or as many digits as needed to form a unique object name.  match=<pattern>

Only consider tags matching the given glob(7) <pattern>, excluding the refs/tags/ prefix.  exclude=<pattern>

Do not consider tags matching the given glob(7) <pattern>, excluding the refs/tags/ prefix.     %S

ref name given on the command line by which the commit was reached (like git log --source), only works with git log  %e

encoding  %s

subject  %f

sanitized subject line, suitable for a filename  %b

body  %B

raw body (unwrapped subject and body)  %N

commit notes  %GG

raw verification message from GPG for a signed commit  %G?

show "G" for a good (valid) signature, "B" for a bad signature, "U" for a good signature with unknown validity, "X" for a good signature that has expired, "Y" for a good signature made by an expired key, "R" for a good signature made by a revoked key, "E" if the signature cannot be checked (e.g. missing key) and "N" for no signature  %GS

show the name of the signer for a signed commit  %GK

show the key used to sign a signed commit  %GF

show the fingerprint of the key used to sign a signed commit  %GP

show the fingerprint of the primary key whose subkey was used to sign a signed commit  %GT

show the trust level for the key used to sign a signed commit  %gD

reflog selector, e.g., refs/stash@{1} or refs/stash@{2 minutes ago}; the format follows the rules described for the -g option. The portion before the @ is the refname as given on the command line (so git log -g refs/heads/master would yield refs/heads/master@{0}).  %gd

shortened reflog selector; same as %gD, but the refname portion is shortened for human readability (so refs/heads/master becomes just master).  %gn

reflog identity name  %gN

## PRETTY FORMATS (cont. 6)

reflog identity name (respecting .mailmap, see [git-shortlog[1] ](/docs/git-shortlog) or [git-blame[1] ](/docs/git-blame))  %ge

reflog identity email  %gE

reflog identity email (respecting .mailmap, see [git-shortlog[1] ](/docs/git-shortlog) or [git-blame[1] ](/docs/git-blame))  %gs

reflog subject  %(trailers[:<option>,...])

display the trailers of the body as interpreted by [git-interpret-trailers[1] ](/docs/git-interpret-trailers). The trailers string may be followed by a colon and zero or more comma-separated options. If any option is provided multiple times, the last occurrence wins.

  key=<key>

only show trailers with specified <key>. Matching is done case-insensitively and trailing colon is optional. If option is given multiple times trailer lines matching any of the keys are shown. This option automatically enables the only option so that non-trailer lines in the trailer block are hidden. If that is not desired it can be disabled with only=false. E.g., %(trailers:key=Reviewed-by) shows trailer lines with key Reviewed-by.  only[=<bool>]

select whether non-trailer lines from the trailer block should be included.  separator=<sep>

specify the separator inserted between trailer lines. Defaults to a line feed character. The string <sep> may contain the literal formatting codes described above. To use comma as separator one must use %x2C as it would otherwise be parsed as next option. E.g., %(trailers:key=Ticket,separator=%x2C ) shows all trailer lines whose key is Ticket separated by a comma and a space.  unfold[=<bool>]

make it behave as if interpret-trailer’s --unfold option was given. E.g., %(trailers:only,unfold=true) unfolds and shows all trailer lines.  keyonly[=<bool>]

only show the key part of the trailer.  valueonly[=<bool>]

only show the value part of the trailer.  key_value_separator=<sep>
