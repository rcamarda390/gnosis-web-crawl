---
title: "git git-config: Variables (cont. 114)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-config
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-11-25"
task: "Use git git-config: Variables (cont. 114)."
relates_to:
  - by-subject/git/general/git-git-config.md
  - by-subject/git/general/git-git-config-68.md
  - by-subject/git/general/git-git-config-70.md
---

# git git-config

> Source: https://git-scm.com/docs/git-config · Verified against: git-scm.com docs Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use git git-config: Variables (cont. 114).

## Variables (cont. 114)

A comma or space separated list of additional remote related field names. A server sends these field names and the associated field values from its configuration when advertising its promisor remotes using the "promisor-remote" capability, see [gitprotocol-v2[5] ](/docs/gitprotocol-v2). Currently, only the "partialCloneFilter" and "token" field names are supported.  partialCloneFilter

contains the partial clone filter used for the remote.  token

contains an authentication token for the remote.

When a field name is part of this list and a corresponding "remote.foo.<field-name>" config variable is set on the server to a non-empty value, then the field name and value are sent when advertising the promisor remote "foo".

This list has no effect unless the "promisor.advertise" config variable is set to "true", and the "name" and "url" fields are always advertised regardless of this setting.   promisor.acceptFromServer

Controls which promisor remotes advertised by a server (using the "promisor-remote" protocol capability) a client will accept. By accepting a promisor remote, the client agrees that the server might omit objects that are lazily fetchable from this promisor remote from its responses to "fetch" and "clone" requests.

Note that this option does not cause new remotes to be automatically created in the client’s configuration. It only allows remotes which are somehow already configured to be trusted for the current operation, or their fields to be updated (if promisor.storeFields is set and the remote already exists locally). To allow Git to automatically create and persist new remotes from server advertisements, use promisor.acceptFromServerUrl.

The available options are:

-

none (default): No promisor remote advertised by a server will be accepted.
-

## Variables (cont. 115)

knownUrl: The client will accept promisor remotes that are already configured on the client and have both the same name and the same URL as advertised by the server. This is more secure than all or knownName, and should be used if possible instead of those options.
-

knownName: The client will accept promisor remotes that are already configured on the client and have the same name as those advertised by the server. This is not very secure, but could be used in a corporate setup where servers and clients are trusted to not switch names and URLs.
-

all: The client will accept all the promisor remotes a server might advertise. This is the least secure option and should only be used in fully trusted environments.

Name and URL comparisons are case-sensitive. See [gitprotocol-v2[5] ](/docs/gitprotocol-v2) for protocol details.      promisor.acceptFromServerUrl

A glob pattern to specify which server-advertised URLs a client is allowed to act on. When a URL matches, the client will accept the advertised remote as a promisor remote, may automatically create a new remote configuration for it and may automatically accept field updates (such as authentication tokens) from the server, even if promisor.acceptFromServer is set to none (the default).

This option can appear multiple times in config files. An advertised URL will be accepted if it matches ANY glob pattern specified by this option in ANY config file read by Git.

When both promisor.acceptFromServer and promisor.acceptFromServerUrl are set, promisor.acceptFromServerUrl is consulted first and takes precedence: if a matching pattern leads to acceptance (either by auto-configuring an unknown remote or by accepting field updates for a known remote whose URL matches both the local configuration and the allowlist), the advertised remote is accepted regardless of the promisor.acceptFromServer setting. If no pattern in promisor.acceptFromServerUrl triggers acceptance, the decision is left to promisor.acceptFromServer.
