---
title: "Generate a bug report: Generating a bug report by using the CLI"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/account/bug-report.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Generate a bug report: Generating a bug report by using the CLI."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-account-bug-report.md
---

# Generate a bug report

> Source: https://tailscale.com/docs/account/bug-report.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Generate a bug report: Generating a bug report by using the CLI.

## Generating a bug report by using the CLI

The [Tailscale CLI][docs-cli] is supported only for Linux (including Synology and QNAP), macOS, and Windows.

Run the [bugreport][docs-cli-bugreport] command:

```shell
tailscale bugreport
```

If you are using macOS and you haven't [set your system path][docs-cli-macos-using-the-cli] to include the Tailscale command executable,
you need to specify the path to tailscale. For example:

```shell
/Applications/Tailscale.app/Contents/MacOS/Tailscale bugreport
```

You can use the following flags with the bugreport command:

* --diagnose Prints additional verbose information about the system to the
  Tailscale logs after generating a bug report identifier, which can then be
  viewed by our support team. Defaults to false.
* --record Pause and then write another bug report. Use this flag to create an initial bug report identifier. During the pause,
  do the action that reproduces your issue. Then, press ENTER to create a second bug report identifier. Share
  both bug identifiers with our team. Defaults to false.

## What is shared in a bug report

The components of the bug report identifier are:

* BUG to signal that this is a bug report
* The public key for your device's logs, used by Tailscale support to locate
  the correct logs
* The time that the bug report was created
* A random number, used by Tailscale support to locate the correct location
  within the log

When a bug report is generated, the bug report identifier is written to the
[client logs][docs-log-mesh-traffic-client-logs], along with current health status, the current network
map supplied by the coordination server, and some additional OS-dependent
information that we have found useful to collect when responding to support
requests, such as:

* Windows registry settings relating to the Tailscale application
* Windows page file settings, DLL versions, a list of installed security
  applications, and network interface information
* Some additional details about internal state are also recorded if the bug
  report is generated using the CLI with the --diagnose option.

The bug report details are recorded in the [client logs][docs-log-mesh-traffic-client-logs]. You can
review exactly what was sent by reading those logs. You can also
[inspect the code][xt-gh-tailscale-opn-localapi] that generates the bug reports in GitHub,
search for serveBugReport.

If [client logging is disabled][docs-log-mesh-traffic-opt-out] then bug reports are not generated
even when using the tailscale bugreport command and nothing is sent to
Tailscale.

[co-contact-support-form]: /contact/support#support-form

[docs-cli-macos-using-the-cli]: /docs/reference/tailscale-cli?tab=macos#using-the-tailscale-cli

[docs-cli-bugreport]: /docs/reference/tailscale-cli#bugreport

[docs-cli]: /docs/reference/tailscale-cli

[docs-log-mesh-traffic-client-logs]: /docs/features/logging#client-logs

[docs-log-mesh-traffic-opt-out]: /docs/features/logging#opt-out-of-client-logging

[xt-gh-tailscale-opn-localapi]: https://github.com/tailscale/tailscale/blob/main/ipn/localapi/localapi.go
