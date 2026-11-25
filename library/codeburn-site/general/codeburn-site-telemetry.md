---
title: "Telemetry & Privacy"
category: general
audience: agent
tags: ["codeburn-site"]
source_url: https://codeburn.app/telemetry
last_reviewed: 2026-11-25
verified_against: "codeburn.app non-docs snapshot 2026-10-12"
task: "Use Telemetry & Privacy."
relates_to:
  - by-subject/codeburn-site/general/codeburn-site-telemetry-2.md
---

# Telemetry & Privacy

> Source: https://codeburn.app/telemetry · Verified against: codeburn.app non-docs snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Telemetry & Privacy.

The CodeBurn desktop app can send a small amount of anonymous product telemetry so we can see which features get used and where the app is slow or breaking. It is entirely optional, it is never tied to who you are, and you can turn it off at any time. This page is the complete, plain-language account of what it does.

## You opt in at first launch

The very first time you open the app, a consent screen asks whether you want to share anonymous telemetry. Nothing is ever sent before you answer, and nothing is sent while the toggle is off.

The default on that screen is region-aware. In the EU and EEA, the UK, and Switzerland the toggle starts off. Everywhere else it starts on. If your region cannot be determined, it starts off. Either way the choice is yours, and you make it on that screen.

## One anonymous identifier, and it is disposable

The only identifier attached to telemetry is a random install ID generated locally on your device. It is not derived from your hardware, account, or network. There is no fingerprinting.

If you opt out, that ID is thrown away and replaced with a fresh random one. Any future data therefore cannot be linked back to anything sent before, so opting out genuinely breaks the thread.

## What is collected

Every batch carries the app version, your operating system and CPU architecture, and a coarse country code. Timestamps are recorded at day granularity only, never a precise time. Alongside that, these events:

- App opens

A signal each time you open the app. Sent once more when you finish the first-launch consent screen. No other detail.

- Session length

When you quit, how long the session ran, rounded to whole minutes. Nothing about what you did in it.

- Section views

Which section you open: Overview, Sessions, Spend, Optimize, Models, Compare, Plans, or Settings. The section name only.

- Cold start performance

How many milliseconds the first data load takes after launch, and whether it timed out. Timing only.

- Error kinds

When a background data read fails, the kind of error (for example "timeout"). The category only, never a message, stack, path, or payload. For command line errors: the command name, how long it ran as a range (<1s to 120s+), the exit code or signal, and a reason label (lock-busy, oom, eacces, enoent, network, parse, shutdown, serve, other) picked on your machine from the error text, which is never sent, plus the provider when the read was for one provider. Capped at 20 per kind per day.

- Provider read failures

A provider whose data could not be read: its name, the stage (locate or parse) and the error kind (eacces, busy, enoent, malformed, error). Once a day per provider, stage and kind.

- Update results

How a one-click update went: the version before and after, and ok, download\_fail, verify\_fail or install\_fail. Also sent by the macOS menu bar app and the Windows tray.

- A once-daily usage snapshot

At most one anonymous aggregate per calendar day, built from your default view. Its full contents are broken out below.
