---
title: "What happens when a browser opens an HTTPS site for the first time? {#first-visit}: What changes on the next visit? {#re"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/cases/explainer/tls-first-visit.archify.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use What happens when a browser opens an HTTPS site for the first time? {#first-visit}: What changes on the next visit? {#re."
relates_to:
  - by-subject/archify/docs/archify-docs-cases-explainer-tls-first-visit-archify.md
---

# What happens when a browser opens an HTTPS site for the first time? {#first-visit}

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/cases/explainer/tls-first-visit.archify.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use What happens when a browser opens an HTTPS site for the first time? {#first-visit}: What changes on the next visit? {#re.

## What changes on the next visit? {#revisit}

| Aspect | First visit | Resumed visit |
| --- | --- | --- |
| Server proof | Full certificate chain and live signature check | Pre-shared key from an earlier NewSessionTicket |
| Round trips before HTTP | DNS + 1 RTT TCP + 1 RTT TLS | 1 RTT TCP, then request can ride inside ClientHello {good:0-RTT} |
| Replay risk | None; request waits until Finished | 0-RTT early data can be replayed, so servers restrict it to safe reads {caution:Replayable} |
