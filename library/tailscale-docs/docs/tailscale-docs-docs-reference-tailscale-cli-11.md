---
title: "Tailscale CLI: status (cont. 1)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/tailscale-cli.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale CLI: status (cont. 1)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tailscale-cli.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tailscale-cli-10.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tailscale-cli-12.md
---

# Tailscale CLI

> Source: https://tailscale.com/docs/reference/tailscale-cli.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale CLI: status (cont. 1).

## status (cont. 1)

Unlike tailscale status, using this flag gives a detailed list of peers and users in your tailnet that makes it well-suited for automation tasks. It also includes additional metadata associated with your device.

Combine this with [jq][xt-githubio-stedolan-jq] to automate data collection about your network. For example, the following command counts and sorts the relay servers your Tailscale peers are connected to.

```shell
tailscale status --json | jq -r '.Peer[].Relay | select(.!="")' | sort | uniq -c | sort -nr
```

Available flags:

* --active Filter output to only peers with active sessions (not applicable to web mode).
* --browser Open a browser in web mode (default true).
* --header Show column headers in table format (default false).
* --json Output in JSON format (WARNING: format subject to change).
* --listen=<address> Listen address for web mode; use port 0 for automatic (default 127.0.0.1:8384).
* --peers Show status of peers (default true).
* --self Show status of local machine (default true).
* --web Run webserver with HTML showing status.

## switch

Switch to a different Tailscale account. For more information about switching accounts, refer to [fast-user-switching][docs-fast-user-switching].

```shell
tailscale switch <account> [flags]
```

Examples:

* To switch to the alice@example.com account:

  ```shell
  tailscale switch alice@example.com
  ```

* To switch to the account that has the [nickname][docs-fast-user-switching-set-nickname] "work":

  ```shell
  tailscale switch work
  ```

Available flags:

* --list Lists available accounts.

  * --json List available accounts in JSON format.

  ```shell
  tailscale switch --list --json
  ```

Subcommands:

* remove <id> removes a Tailscale account from the local machine. This does not delete the account itself, but it will no longer be available for switching to. You can add it back by logging in again. This command is currently in alpha and may change in the future.

## syspolicy

List system policies, reload system policies, or inspect errors related to the [system policies][docs-mdm-keys] configured in your tailnet.

```shell
tailscale syspolicy
```

Subcommands:

* list Shows system policies, reload system policies, or explore errors related to the [system policies][docs-mdm-keys] configured on the device.
* reload Forces the Tailscale client to reload and reapply system policy settings on the device.

Available flags:

* --json Return a machine-readable JSON response.

## systray

> Note:
>
> The systray command is available on the Linux client, is currently in [beta][docs-release-stages-beta], and is available in Tailscale v1.88 or later.

Run the [system tray (systray) application][docs-linux-systray] for Linux desktop clients to access some common actions like fast user switching and exit node selection.

```shell
tailscale systray
```

> Warning:
>
> Do not run tailscale systray as superuser (sudo tailscale systray), because systray is not designed to run as superuser and the command will fail.

Available flags:

* --theme=<color-option> Color theme for Tailscale icon: dark, dark:nobg, light, light:nobg.
