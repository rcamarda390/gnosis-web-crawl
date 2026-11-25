---
title: "Sync"
category: general
audience: agent
tags: ["codeburn"]
source_url: https://codeburn.app/docs/sync
last_reviewed: 2026-11-25
verified_against: "codeburn.app/docs snapshot 2026-10-12"
task: "Use Sync."
relates_to:
---

# Sync

> Source: https://codeburn.app/docs/sync · Verified against: codeburn.app/docs snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Sync.

Opt-in telemetry export to an OTLP endpoint you control.

## Nothing Leaves Your Machine By Default

Every other CodeBurn command reads local files and writes local output. syncis the only command that sends anything anywhere, and it does nothing until you runsync setupagainst an endpoint and complete a browser login. It sends token counts, costs, models, and projects — never prompts or code. This feature is in preview and the protocol may change between releases.

## Setup

```
codeburn sync setup https://otel.example.com
```

Setup fetches a discovery document from the endpoint to learn its OIDC issuer, client ID, and traces path, then runs an authorization-code login with PKCE in your browser against that issuer. The refresh token is stored in the OS keychain where one is available (macOS Keychain, secret-tool, Windows DPAPI), falling back to a0600 file. Non-secret configuration is written to~/.config/codeburn/sync.json.

## Pushing

```
codeburn sync push                       # last 7 days
codeburn sync push --since 30d           # a larger window
codeburn sync push --dry-run             # show what would be sent
codeburn sync push --attribution         # also send git attribution spans
```

| Flag | Description |
| --- | --- |
| --since <period> | today, 7d, 30d, month, or all (default 7d; all is capped at 6 months) |
| --dry-run | Report what would be sent without sending it |
| --attribution | Also push session→commit correlation and PR links, which means normalized repo remotes and commit SHAs reach the endpoint |

Calls are converted to OTLP spans and posted in batches to the traces path from the discovery document. A local sent-ledger means a repeated push only sends what has not already been accepted, and a push that is rate limited or interrupted resumes on the next run. An incomplete push exits non-zero so cron jobs can detect it.

## Automatic Sync

```
codeburn sync auto enable --cadence daily            # prints the disclosure, stores nothing
codeburn sync auto enable --cadence daily --accept  # consent, then schedule it
codeburn sync auto status                           # cadence, acceptance, recent attempts
codeburn sync auto disable                          # kill switch
```

sync auto is opt-in and consent-once. enable first prints the full disclosure: every outbound field with a written meaning, the destination, the cadence, the 7-day scan scope, and whether work matching is included. Without--accept it stores nothing and sends nothing. Acceptance is recorded as a fingerprint over exactly those terms, so if any of them change later the scheduled run writes a receipt asking you to accept again instead of sending under terms you never saw.

--cadence takes daily or hourly, and--attribution includes work-matching data, when and only when it was accepted. The scheduled sync auto run pushes through the same path as a manual sync push. Every automatic attempt, sent or skipped, is written to an append-only receipt file beside the sync config. macOS installs a LaunchAgent; other platforms print a crontab line for you to add. sync auto disable removes the schedule and stops all automatic sending at once, leaving manualsync push untouched.

## Status and Teardown

```
codeburn sync status             # endpoint, issuer, auth state, last sync
codeburn sync logout             # revoke the token and remove credentials
codeburn sync reset --confirm    # clear the sent-ledger
```

logout revokes the token at the identity provider when it advertises a revocation endpoint, then deletes the stored credential and the sync config.reset clears the sent-ledger, so the next push re-sends everything in the window; --confirm is required.
