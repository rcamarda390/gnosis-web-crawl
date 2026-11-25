---
title: "Tailscale PAM session logs: Review session events"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/privileged-access-management/session-logs.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale PAM session logs: Review session events."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-privileged-access-management-session-logs.md
---

# Tailscale PAM session logs

> Source: https://tailscale.com/docs/privileged-access-management/session-logs.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale PAM session logs: Review session events.

## Review session events

Sessions also include an Events tab with additional information about activity during the connection.

The information available depends on the service and protocol. Events can include details such as:

* Authorization events.
* Client information and version.
* Protocol-specific events.
* Connection and session metadata.

The Events tab can be especially useful when troubleshooting a denied connection or investigating specific activity within a session.

## Session recordings

Session recordings provide additional visibility into what occurred after a user connected to a PAM service.

The type of recording depends on the service. For example, an SSH session can provide a replay and text transcript, while a database session provides a structured log of the queries that were executed.

Recording availability also depends on the service type and whether session recording is enabled for that service.

[docs-tailscale-identity]: /docs/concepts/tailscale-identity
