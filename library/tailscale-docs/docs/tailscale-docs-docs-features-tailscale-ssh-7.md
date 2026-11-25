---
title: "Tailscale SSH: Block other devices from connecting to your device over SSH"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tailscale-ssh.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale SSH: Block other devices from connecting to your device over SSH."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-ssh.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-ssh-6.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-ssh-8.md
---

# Tailscale SSH

> Source: https://tailscale.com/docs/features/tailscale-ssh.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale SSH: Block other devices from connecting to your device over SSH.

## Block other devices from connecting to your device over SSH

To disable Tailscale SSH on your device, reconfigure the device with --ssh=false:

```shell
tailscale set --ssh=false
```

To [block incoming connections][docs-client-preferences-allow-incoming-connections] from the tailnet to your device, including Tailscale SSH connections:

```shell
tailscale set --shields-up
```

## Revoke a user's ability to SSH

To remove a user's ability to SSH to a device, modify the [access rule][docs-policy-syntax-acls] specifying the user's ability to SSH to the device. An update to access control policies will be pushed to the device, and remove the user's access, almost instantaneously. You can still allow the user to connect to the device, but not use Tailscale SSH, if that is desired.

This will stop existing SSH connections the user has established. The user will receive a message, "Access revoked".

If a user has another way of accessing the device outside of Tailscale, such as their SSH key, this also needs to be removed or revoked.

## Disable Tailscale SSH from your tailnet

To completely remove Tailscale SSH functionality from your tailnet:

* Opt out every host from Tailscale SSH (tailscale set --ssh=false)
* Remove SSH access rules for Tailscale SSH from the access control policies

You do not need to remove or modify other [access rules][docs-policy-syntax-acls] if you still want users to be able to access the specified devices, but not using Tailscale SSH.

## Misconfigurations

Tailscale SSH requires access control policies in the tailnet policy file that allow and specify both the SSH source and destination. Additionally, Tailscale SSH must be enabled on the destination device.

If the access control policy is missing, this can be changed in the tailnet policy file in the [Access controls](https://console.tailscale.com/admin/acls) page of the admin console. You need to be an [Admin or Network admin](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) to modify the tailnet policy file.

If SSH is not advertised on the device, connect to the device over Tailscale, then run tailscale set --ssh.

## Configure Tailscale SSH with check mode

SSH check mode lets you require SSH connections to be further verified before establishing the connection. Check mode requires re-authentication on the device initiating the connection. The SSH initialization provides a URL for signing in. The sign-in attempt may also trigger any identity provider [multifactor authentication][docs-multifactor-auth] (MFA) or other risk-based challenges.

Use check mode to require a user to re-authenticate before being able to establish a Tailscale SSH connection.

Example of check mode requiring a user to re-authenticate their session in a browser.

Once re-authenticated to a destination, the user can access the device and any other device in the tailnet without re-verification for the next 12 hours. If a different check period is specified for the connection, then the user can access *specifically* this device without re-verification for the duration of the check period. For example, if a check period of 10 minutes is specified, if the user has not re-authenticated within the last 10 minutes, they will be asked to re-authenticate even if they have re-authenticated within the last 12 hours.

* Check mode is optional and not enabled by default.
* Check mode is only available for Tailscale SSH connections.

Check mode is controlled through SSH policy settings. The ssh rule must contain the action field, set to check:

```json
"ssh": [
  {
    "action": "check", // instead of "accept"
    "src": ["autogroup:member"],
    "dst": ["autogroup:self"],
    "users": ["autogroup:nonroot"],
    "checkPeriod": "5m", // optional, define in minutes, hours, or "always"
  }
]
```

\[Missing snippet: visual\_policy\_editor.mdx]

You can specify a custom check period in minutes or hours. The default check period is 12 hours. You may also specify "always" to require check mode on every connection.
