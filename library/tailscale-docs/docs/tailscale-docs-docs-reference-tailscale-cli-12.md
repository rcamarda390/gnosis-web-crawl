---
title: "Tailscale CLI: update"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/tailscale-cli.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale CLI: update."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tailscale-cli.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tailscale-cli-11.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tailscale-cli-13.md
---

# Tailscale CLI

> Source: https://tailscale.com/docs/reference/tailscale-cli.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale CLI: update.

## update

> Note:
>
> The update command is available in Tailscale v1.36 or later for Windows and Ubuntu/Debian Linux, in v1.48.0 or later for the Mac Apple Store version and Synology, and in v1.54.0 or later for QNAP and the [Standalone variant of the macOS application][docs-macos-standalone]. If the command isn't available and you are running one of these operating systems, consider [updating your Tailscale client][docs-update].

Update the Tailscale client version to the latest version, or to a different version.

```shell
tailscale update [flags]
```

Available flags:

* --dry-run Show what update would do, without performing the update and without prompting to start the update.
* --track The track to check for updates, either "stable", "release-candidate", or unstable. If not specified, the update uses the track currently in effect for the client. For more information, refer to [Tailscale client versions and release tracks][docs-release-tracks].
* --version An explicit version to use for the update or downgrade. You cannot specify both --track and --version. This flag is not available on the macOS client.
* --yes Perform the update without interactive prompts. Defaults to false.

If you downgrade to a version that does not have the tailscale update functionality, you won't be able to run tailscale update to return to the prior version. You would need to [perform an update][docs-update] without using the Tailscale CLI.

To determine the current version on a client, run [tailscale version][ar-version].

Examples:

Update to the latest version within your current track (stable or unstable, depending on what you're running):

```shell
tailscale update
```

Update to the latest version within your current track without using interactive prompts:

```shell
tailscale update --yes
```

Update to Tailscale v1.34:

```shell
tailscale update --version=1.34.0
```

Update to the latest unstable version:

```shell
tailscale update --track=unstable
```

## version

Print the version of Tailscale.

```shell
tailscale version [flags]
```

Available flags:

* --daemon Also print local node's daemon version. Defaults to false.
* --json Return a machine-readable JSON response.
* --upstream Print the latest upstream release version from pkgs.tailscale.com. Defaults to false.
* --track, --track=[stable|unstable|release-candidate] Check a specified track for updates. Empty value is the current track. For more information, refer to [Tailscale client versions and release tracks][docs-release-tracks].

> Tip:
>
> Running tailscale version also prints other information, including the Go version. Here's an example of the output:
>
> ```shell
> tailscale version
> 1.72.0
>   tailscale commit: 9a0f00ea8ed08d1a94b357fb232ac9d44a512664
>   other commit: 387e0b40ad87031fb4444372ee80a97156e8deb9
>   go version: go1.22.5
> ```

## wait

Wait for Tailscale resources to become available for binding within a specified timeout or indefinitely.

The command returns exit code 0 on success. It returns a non-zero exit code on failure or timeout.

> Note:
>
> As of Tailscale version 1.96, the only resource available to wait for is the Tailscale interface and its IPs. A future version of this command may support waiting for other types of resources.
>
> If running in userspace-networking mode, this command only waits for tailscaled and the Running state, as no physical network interface exists.

```shell
tailscale wait [flags]
```

Available flags:

* --timeout=<duration> Set a timeout duration in seconds. Setting the duration to 0 will set the timeout to indefinite.

Examples:

To wait on a specific type of IP address, use tailscale ip in combination with the tailscale wait command. For example, to wait for an IPv4 address:

```shell
tailscale wait && tailscale ip --assert=<specific-ip-address>
```

Linux systemd users can wait for the tailscale-online.target target, which runs this command.

A service that wants to bind to (listen on) a Tailscale interface or IP address, can use the following pattern to ensure Tailscale is ready before the program starts:

```shell
tailscale wait && /path/to/service [...]
```
