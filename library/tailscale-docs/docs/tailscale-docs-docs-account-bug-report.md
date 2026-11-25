---
title: "Generate a bug report"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/account/bug-report.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Generate a bug report."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-account-bug-report-2.md
---

# Generate a bug report

> Source: https://tailscale.com/docs/account/bug-report.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Generate a bug report.

Last validated Jan 5, 2026

The Tailscale support team can help troubleshoot certain issues based on diagnostic logs. If you are working
with the support team to troubleshoot an issue, you might be asked to create a bug report. A bug report
is a random indicator that marks a section of the diagnostic logs to give us better visibility into
what is occurring at a specific time, which can help make triage easier.

To generate a bug report, you must be directly using the device—a bug report cannot be generated remotely.

A bug report looks like this:

```shell
BUG-1b7641a16971a9cd75822c0ed8043fee70ae88cf05c52981dc220eb96a5c49a8-20210427151443Z-fbcd4fd3a4b7ad94
```

The bug report identifier shares no personally-identifiable information, and is
unused unless you share the bug report with our team.
You can generate a bug report by using the Tailscale client applications, or the [bugreport][docs-cli-bugreport]
command in the [Tailscale CLI][docs-cli].

After you generate a bug report, copy and paste the value that you can then share when you [contact support][co-contact-support-form].

## Generating a bug report by using the client application

#### macOS

There are two ways of sending us information to help resolve an issue.

You can copy a bug report identifier string that the Tailscale support team can use for diagnosing general connectivity issues. To generate a bug report identifier:

1. Select the Tailscale icon in the menu bar.
2. Select Settings, About, then Report an Issue.
3. Copy the bug report identifier string and paste it into your correspondence to the Tailscale support team.

The Tailscale support team might also ask you to generate a configuration report that contains more in-depth information. To generate and export a configuration report:

1. Select the Tailscale icon in the menu bar.
2. Select Settings, About, then Report an Issue.
3. Select the Export Configuration Report.
4. After the report generation is complete, the folder where it has been saved will open in the Finder. Copy and paste it into your correspondence to the Tailscale support team.

The configuration report is a tar.gz file that includes information gathered by various diagnostic tools on your Mac, such as netstat, ifconfig, lsappinfo, and systemextensionsctl. Sharing this report with the support team will speed up the troubleshooting process because it gives them a detailed look at what might be causing the issue.

> Note:
>
> Since many Tailscale issues stem from conflicts with other software installed on your Mac, the report also includes a list of installed third-party applications and system/kernel extensions. While the Tailscale support team strives to handle your personal information carefully, it's a good idea to check the configuration report yourself before sending it to ensure you're not accidentally disclosing any sensitive information.

#### Windows

1. Hold the CTRL key and right-click the Tailscale icon in the menu bar.
2. Select Debug and then select Bug report.
3. Select Copy report ID to copy the bug report and paste it into your correspondence to the Tailscale support team.

#### Android

## Generating a bug report by using the client application (cont. 1)

1. Select Bug report from the application menu.
2. Tap on the clipboard icon to copy the bug report ID and paste it into your correspondence to the Tailscale support team.

#### iOS

1. Tap on Bug Report in the Settings menu of the app.
2. Tap on the clipboard icon to copy the bug report ID and paste it into your correspondence to the Tailscale support team.

#### tvOS

1. Scroll down the home screen of the app, and select About Tailscale for tvOS.
2. Select Report an Issue.
3. Record the bug report identifier or scan the QR code using your phone and paste it into your correspondence to the Tailscale support team.
