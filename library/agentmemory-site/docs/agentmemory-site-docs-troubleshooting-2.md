---
title: "Troubleshooting: Common failures (cont. 1)"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/troubleshooting.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Troubleshooting: Common failures (cont. 1)."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-troubleshooting.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-troubleshooting-3.md
---

# Troubleshooting

> Source: https://www.agent-memory.dev/docs/troubleshooting.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Troubleshooting: Common failures (cont. 1).

## Common failures (cont. 1)

> [accordion] 403 or 415 on a write request
>
> For writes carrying an Origin header, a 403 ({"error":"origin not allowed"}) means the Origin isn't a loopback origin for the configured REST or viewer port, the viewer's own origin, or listed in VIEWER_ALLOWED_ORIGINS; add it there (comma-separated). A 415 ({"error":"content-type must be application/json"}) means the request has a body without Content-Type: application/json (a charset parameter is fine). This content-type check also applies to curl and other clients without an Origin header.

> [accordion] Viewer answers 403 forbidden host
>
> The viewer checks the Host header of each request against a list and answers forbidden host when the header is not on it.
>
> * With the default loopback bind, the list has localhost:3113, 127.0.0.1:3113, and [::1]:3113 (with your viewer port), plus the host of each origin in VIEWER_ALLOWED_ORIGINS.
> * With AGENTMEMORY_VIEWER_HOST set to a non-loopback address such as 0.0.0.0, the list has only the entries of VIEWER_ALLOWED_HOSTS.
>
> Each entry in VIEWER_ALLOWED_HOSTS is a Host header value: the host name, and the port when the browser sends one. Do not add http:// or https://. The match is exact. Behind a reverse proxy that serves https://memory.example.com, the browser sends Host: memory.example.com, so the entry is memory.example.com. Separate several entries with commas.
>
> VIEWER_ALLOWED_ORIGINS is a different list. Its entries are origins with the scheme, for example https://memory.example.com. A page on that origin needs it to send writes. Restart agentmemory after you change either setting. See [Security](by-subject/agentmemory-site/docs/agentmemory-site-docs-security.md).

## Common failures (cont. 2)

> [accordion] Import or export path refused
>
> /compress-file, /replay/import-jsonl, /graph/import-graphify, the Obsidian export and /migrate resolve symlinks and only accept paths inside the data directory, ~/.agentmemory, or a directory listed in AGENTMEMORY_IMPORT_ROOT (separate several with :, or ; on Windows). /replay/import-jsonl also keeps its default ~/.claude/projects; the Obsidian export is confined to AGENTMEMORY_EXPORT_ROOT specifically, not the import root. The error names every root it checked, so add the missing directory to AGENTMEMORY_IMPORT_ROOT and restart rather than moving the file.

> [accordion] Dead letters on /status
>
> An observation that failed every retry (AGENTMEMORY_CAPTURE_MAX_ATTEMPTS, default 5) stays in the capture inbox as a dead letter. GET /agentmemory/status, the viewer's Health tab, and GET /agentmemory/capture all list them. Retry one with POST /agentmemory/capture/retry ({"eventId": "..."} or {"all": true}). If the server was unreachable instead, hooks already queued the observation in a local spool under the data directory; agentmemory capture shows it, agentmemory capture --drain (or POST /agentmemory/capture/drain) sends it now, and it is retried automatically at the next boot and by the next hook that reaches the server.

> [accordion] Export returns 413
>
> GET /agentmemory/export refuses to assemble a response over the engine's transport frame limit instead of truncating it silently. The body is {"oversized": true, "bytes": <n>, "limitBytes": <n>, "stoppedAt": "<collection>"}, naming the collection it was building when it hit the cap. Page through the store instead with ?maxSessions= and ?offset=.
