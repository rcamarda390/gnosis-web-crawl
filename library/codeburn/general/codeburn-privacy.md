---
title: "Privacy & Telemetry"
category: general
audience: agent
tags: ["codeburn"]
source_url: https://codeburn.app/docs/privacy
last_reviewed: 2026-11-25
verified_against: "codeburn.app/docs snapshot 2026-10-12"
task: "Use Privacy & Telemetry."
relates_to:
---

# Privacy & Telemetry

> Source: https://codeburn.app/docs/privacy · Verified against: codeburn.app/docs snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Privacy & Telemetry.

Your sessions are read and priced on your machine. Telemetry is optional and anonymous.

## What stays local

CodeBurn reads session files already on your disk and computes every figure locally. Your prompts, code, file names and project names are never sent to CodeBurn. Transcript text shown in [Why did this session cost this](by-subject/codeburn/general/codeburn-sessions.md) is read on demand and never cached or sent.

## Which apps send telemetry

| App | Telemetry |
| --- | --- |
| CLI (codeburn) | None |
| VS Code extension | None |
| GNOME extension | None |
| Desktop app | Optional, asked on the consent screen at first launch |
| macOS menu bar app | Optional |
| Windows tray | Optional |

When the desktop app is installed, the menu bar app and the Windows tray follow its choice, so one decision covers them.

## Consent

- The desktop app asks on its first launch, on the "Help improve CodeBurn" screen. Nothing is sent before you answer, and nothing is sent while the switch is off.
- The default is off in the EU, the EEA, the UK and Switzerland, and when the region is unknown. Elsewhere it starts on. You decide either way.
- Change it any time in Settings, under Anonymous usage statistics.
- Development builds never send.

## What is sent

- A random id made on your machine, never tied to who you are. In the menu bar app and the Windows tray, switching telemetry off makes a new id, so past and future data cannot be linked.
- Dates by day only, never the time.
- Fixed values only: names of sections, error kinds, update results and the like. Every field passes a filter that keeps only short strings, numbers and true or false values.
- Once a day, a usage summary: the names of the models, tools, skills and MCP servers you use, with counts and spend in coarse ranges, never exact amounts.

Never sent: prompts, code, diffs, file paths, folder or project names, exact dollar amounts, API keys or credentials. The full list of events is on the [Telemetry & Privacy](by-subject/codeburn-site/general/codeburn-site-telemetry.md) page.

## Other network requests

The CLI, and the apps that run it, make a few requests that are not telemetry: model prices, exchange rates for a non-USD currency, update checks, plan quotas from each provider with the login already on your machine (see [Quotas](by-subject/codeburn/general/codeburn-quotas.md)), and your own Cursor usage export if you use Cursor (see [Cursor Sync and Import](by-subject/codeburn/general/codeburn-cursor-sync.md)).
