---
title: "git git-config: Variables (cont. 118)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-config
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-11-25"
task: "Use git git-config: Variables (cont. 118)."
relates_to:
  - by-subject/git/general/git-git-config.md
  - by-subject/git/general/git-git-config-70.md
  - by-subject/git/general/git-git-config-72.md
---

# git git-config

> Source: https://git-scm.com/docs/git-config · Verified against: git-scm.com docs Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use git git-config: Variables (cont. 118).

## Variables (cont. 118)

A comma or space separated list of additional remote related field names. A client checks if the values of these fields transmitted by a server correspond to the values of these fields in its own configuration before accepting a promisor remote. Currently, "partialCloneFilter" and "token" are the only supported field names.

If one of these field names (e.g., "token") is being checked for an advertised promisor remote (e.g., "foo"), three conditions must be met for the check of this specific field to pass:

1.

The corresponding local configuration (e.g., remote.foo.token) must be set.
1.

The server must advertise the "token" field for remote "foo".
1.

The value of the locally configured remote.foo.token must exactly match the value advertised by the server for the "token" field.

If any of these conditions is not met for any field name listed in promisor.checkFields, the advertised remote "foo" is rejected.

For the "partialCloneFilter" field, this allows the client to ensure that the server’s filter matches what it expects locally, preventing inconsistencies in filtering behavior. For the "token" field, this can be used to verify that authentication credentials match expected values.

Field values are compared case-sensitively.

The "name" and "url" fields are always checked according to the promisor.acceptFromServer policy, independently of this setting.

The field names and values should be passed by the server through the "promisor-remote" capability by using the promisor.sendFields config variable. The fields are checked only if the promisor.acceptFromServer config variable is not set to "None". If set to "None", this config variable has no effect. See [gitprotocol-v2[5] ](/docs/gitprotocol-v2).   promisor.storeFields

## Variables (cont. 119)

A comma or space separated list of additional remote related field names. If a client accepts an advertised remote, the client will store the values associated with these field names taken from the remote advertisement into its configuration, and then reload its remote configuration. Currently, "partialCloneFilter" and "token" are the only supported field names.

For example if a server advertises "partialCloneFilter=blob:limit=20k" for remote "foo", and that remote is accepted, then "blob:limit=20k" will be stored for the "remote.foo.partialCloneFilter" configuration variable.

If the new field value from an advertised remote is the same as the existing field value for that remote on the client side, then no change is made to the client configuration though.

When a new value is stored, a message is printed to standard error to let users know about this.

Note that for security reasons, if the remote is not already configured on the client side, nothing will be stored for that remote. In any case, no new remote will be created and no URL will be stored.

Before storing a partial clone filter, it’s parsed to check it’s valid. If it’s not, a warning is emitted and it’s not stored.

Before storing a token, a check is performed to ensure it contains no control character. If the check fails, a warning is emitted and it’s not stored.   protocol.allow

If set, provide a user defined default policy for all protocols which don’t explicitly have a policy (protocol.<name>.allow). By default, if unset, known-safe protocols (http, https, git, ssh) have a default policy of always, known-dangerous protocols (ext) have a default policy of never, and all other protocols (including file) have a default policy of user. Supported policies:

-

always - protocol is always able to be used.
-

never - protocol is never able to be used.
-
