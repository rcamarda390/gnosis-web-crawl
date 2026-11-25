---
title: "Logging overview"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/logging.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Logging overview."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-logging-2.md
---

# Logging overview

> Source: https://tailscale.com/docs/features/logging.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Logging overview.

Last validated Jan 5, 2026

Each Tailscale agent in your distributed network streams its logs to a central log server (at log.tailscale.com). This includes real-time events for open and close events for every inter-machine connection (TCP or UDP) on your network.

Because every connection requires two endpoints, and both endpoints log every connection, it's possible to detect lost or tampered logs by comparing the double entries of each endpoint. You could also use IDS (intrusion detection system) rules to automatically detect suspicious activity on your network.

## Client logs

Each client logs information about its own operation and its attempts to contact other nodes. The data collected and how it is used are described in our [privacy policy][co-privacy-policy].

You can access logs locally for nodes on some desktop platforms.

#### Windows

Logs are stored in C:\ProgramData\Tailscale (or, more generally $env:ALLUSERSPROFILE\Tailscale).

#### macOS

To stream log entries as they are logged, open the Console application, start streaming, and search for IPN.

To collect Tailscale logs retroactively from the system log, you can also extract a macOS sysdiagnose by running sudo sysdiagnose in the Terminal. Look for entries matching IPN in the system_logs.logarchive file within the sysdiagnose.

#### iOS / tvOS

To stream log entries as they are logged, connect your iOS or tvOS device to your Mac. Then open the Console application, select your iOS or tvOS device in the sidebar, start streaming, and search for IPN.

To collect Tailscale logs retroactively from the system log, you can also extract a [sysdiagnose][xt-apple-training-sysdiagnose] and look for entries matching IPN in the system_logs.logarchive file within the sysdiagnose.

#### Android

Use the logcat utility to search for log entries issued by the com.tailscale.ipn package.

#### Linux

Logs are available in the shell:

```shell
journalctl -u tailscaled
```

## Centralized log management

Some logs are centrally collected by Tailscale for debugging. This is done with a [custom-built, high-capacity, high-reliability, distributed logging system][xt-apenwarr-20190216].

Client operational logs are only accessible locally on each node, but you could stream your system- and container-level logs to the same centralized data store for further analysis. [Network flow logs][ar-network-flow-logs] are available from the admin console when enabled.
