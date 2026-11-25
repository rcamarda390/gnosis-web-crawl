---
title: "Tailscale SSH: Ensure Tailscale SSH is permitted in access control policies"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tailscale-ssh.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale SSH: Ensure Tailscale SSH is permitted in access control policies."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-ssh.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-ssh-3.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-ssh-5.md
---

# Tailscale SSH

> Source: https://tailscale.com/docs/features/tailscale-ssh.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale SSH: Ensure Tailscale SSH is permitted in access control policies.

## Ensure Tailscale SSH is permitted in access control policies

Before you can use Tailscale SSH, you have to tell Tailscale which users are allowed to SSH to which devices. Since Tailscale automatically manages the authorization and authentication for you, you need to explicitly define these connections.

SSH access rules are defined in the tailnet policy file, which you can edit through the [Access controls](https://console.tailscale.com/admin/acls) page of the admin console, or through the Tailscale [API][docs-api].

For a connection to be permitted, the tailnet policy file must contain rules permitting both network access and SSH access:

1. An allowed connection from the source to the destination. This is used to allow any connections in Tailscale (including SSH connections), to distribute keys for WireGuard.
2. An allowed SSH connection from the source to the destination and the given SSH users. This is used for Tailscale SSH, to distribute keys for authenticating SSH connections.

Each SSH access rule looks like this:

```json
{
  "action": "check", // "accept" or "check"
  "src": [list-of-sources],
  "dst": [list-of-destinations],
  "users": [list-of-ssh-users],
  "checkPeriod": "20h", // optional, only for check actions. default 12h
  "acceptEnv": [ "GIT_EDITOR", "GIT_COMMITTER_*", "CUSTOM_VAR_V?" ] // optional, allowlists environment variables that can be forwarded from clients to the host
},
```

\[Missing snippet: visual\_policy\_editor.mdx]

#### action

Specifies whether to accept the connection or to perform additional checks on it.

* accept accepts connections from users already authenticated in the tailnet.
* check requires users to periodically reauthenticate according to the checkPeriod.

#### src

The source where a connection originates from. This can be a user, group, tag, user:*@<domain>, or [autogroup][docs-policy-syntax-autogroups].

This cannot be a bare wildcard *.

## Ensure Tailscale SSH is permitted in access control policies (cont. 1)

> Warning:
>
> Granting access to autogroup:member also grants access to [external invited users][docs-invite-any-user] if the destination node is [shared][docs-sharing] with them, even if they have no nodes in your tailnet.

#### dst

The destination where the connection goes. This can be a user, tag, or autogroup.

Unlike ACLs, a port cannot be specified. Only port 22 is allowed, and does not need to be specified as it is used by default.

This cannot be a bare wildcard *.

#### users

The set of allowed usernames on the host. Like other SSH clients, Tailscale will only use user accounts that already exist on the host, not create new accounts.

* Specify autogroup:nonroot to allow any user that is not root.
* Specify localpart:*@<domain> to allow the user on the host whose name matches the [local-part][xt-rfc-2822-3.4.1] of the user's login, if and only if the user's login email is in <domain>. Tailscale does not do any special processing on the local-part. For example, if the login is dave+sshuser@example.com, Tailscale will map this to the SSH user dave+sshuser.

#### checkPeriod

When action is check, checkPeriod specifies the time period for which to allow a connection before requiring a check. This can be specified in minutes or hours, with a minimum of one minute and a maximum of 168 hours (one week).

* If not specified, the default is 12 hours.
* You may also specify always to require check mode on every connection. Choosing to always require check mode may cause unexpected behavior with automation tools that open many SSH connections in a short time span, like [Ansible][xt-ansible].

#### acceptEnv

> Note:
>
> The host must be running Tailscale v1.76.0 or later to use acceptEnv.

Specifies the set of allowlisted environment variable names that clients can send to the host using [SendEnv][xt-ssh-send-env] or [SetEnv][xt-ssh-set-env].

Values can contain * and ? wildcard characters. * matches zero or more characters and ? matches a single character.
