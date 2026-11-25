---
title: "tailscaled daemon"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/tailscaled.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use tailscaled daemon."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tailscaled-2.md
---

# tailscaled daemon

> Source: https://tailscale.com/docs/reference/tailscaled.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use tailscaled daemon.

Last validated Jan 5, 2026

The Tailscale software that runs on your devices is split across
several binaries and processes.

## Platform differences

On most platforms, the [CLI][docs-cli] is a binary named
tailscale (or tailscale.exe) and the more privileged daemon that
does all the network handling is called tailscaled (or
tailscaled.exe). Note the final d for "daemon". Most of the
CLI commands accessible by using the tailscale command require that the daemon
be running on the machine.

There are [three ways to run Tailscale on macOS][docs-macos-variants].
Only the third non-GUI way contains the typical tailscale vs
tailscaled split. The two GUI variants bundle all components into
one binary that macOS loads in different contexts: the GUI, the daemon
(named either IPNExtension for the App Store variant or
io.tailscale.ipn.macsys.network-extension for the zip file
download), and the CLI (which is the same binary as the GUI, but goes
into CLI mode when run from a terminal). The daemons for the two macOS
GUI variants, despite having different names, are virtually
identical. But they're not technically tailscaled, the subject of this topic, despite sharing most of the same code. Notably,
any tailscaled behavior that involves changing flags to tailscaled
is not always available on the macOS GUI variants.

## Where does tailscaled run?

On Linux and other Unix-like platforms, tailscaled typically runs as a
systemd service, or whatever your distro or OS's init system is.

On macOS, tailscaled (when not using a GUI build, as mentioned
above) runs as a launchd service.

On Windows, tailscaled runs as a Windows service named "Tailscale".

## Stopping and starting tailscaled

You should not normally need to manually stop and start the
tailscaled process. It should go into an idle state when you use the
CLI command tailscale down. If you're debugging something or
changing flags, though, the instructions vary by platform.

On systemd, you can run sudo systemctl $VERB tailscaled, where the verb is one of stop, start, restart, or the like.

On Windows, you can run net stop Tailscale or net start Tailscale,
or use the Windows Service Manager.

## Getting logs from tailscaled

A portable way to attach to the daemon and stream its logs is to use
the CLI and run tailscale debug daemon-logs. That does not currently support
getting any retroactive logs, however.

On systemd, you can use journalctl -u tailscaled --since="1 hour ago".

On Windows, refer to C:\ProgramData\Tailscale\Logs.

On macOS, for the GUI builds, use Console.app and search for
Tailscale or IPNExtension.
