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

> For writes carrying an Origin header, a 403 ({"error":"origin not allowed"}) means the Origin isn't a loopback origin for the configured REST or viewer port, the viewer's own origin, or listed in VIEWER\_ALLOWED\_ORIGINS; add it there (comma-separated). A 415 ({"error":"content-type must be application/json"}) means the request has a body without Content-Type: application/json (a charset parameter is fine). This content-type check also applies to curl and other clients without an Origin header.
> [accordion] Viewer answers 403 forbidden host
>
> The viewer checks the Host header of each request against a list and answers forbidden host when the header is not on it.
>
> \* With the default loopback bind, the list has localhost:3113, 127.0.0.1:3113, and [::1]:3113 (with your viewer port), plus the host of each origin in VIEWER\_ALLOWED\_ORIGINS.
> \* With AGENTMEMORY\_VIEWER\_HOST set to a non-loopback address such as 0.0.0.0, the list has only the entries of VIEWER\_ALLOWED\_HOSTS.
>
> Each entry in VIEWER\_ALLOWED\_HOSTS is a Host header value: the host name, and the port when the browser sends one. Do not add http:// or https://. The match is exact. Behind a reverse proxy that serves https://memory.example.com, the browser sends Host: memory.example.com, so the entry is memory.example.com. Separate several entries with commas.
>
> VIEWER\_ALLOWED\_ORIGINS is a different list. Its entries are origins with the scheme, for example https://memory.example.com. A page on that origin needs it to send writes. Restart agentmemory after you change either setting. See [Security](by-subject/agentmemory-site/docs/agentmemory-site-docs-security.md).
> [accordion] Import or export path refused
>

## Common failures (cont. 2)

> /compress-file, /replay/import-jsonl, /graph/import-graphify, the Obsidian export and /migrate resolve symlinks and only accept paths inside the data directory, ~/.agentmemory, or a directory listed in AGENTMEMORY\_IMPORT\_ROOT (separate several with :, or ; on Windows). /replay/import-jsonl also keeps its default ~/.claude/projects; the Obsidian export is confined to AGENTMEMORY\_EXPORT\_ROOT specifically, not the import root. The error names every root it checked, so add the missing directory to AGENTMEMORY\_IMPORT\_ROOT and restart rather than moving the file.
> [accordion] Dead letters on /status
>
> An observation that failed every retry (AGENTMEMORY\_CAPTURE\_MAX\_ATTEMPTS, default 5) stays in the capture inbox as a dead letter. GET /agentmemory/status, the viewer's Health tab, and GET /agentmemory/capture all list them. Retry one with POST /agentmemory/capture/retry ({"eventId": "..."} or {"all": true}). If the server was unreachable instead, hooks already queued the observation in a local spool under the data directory; agentmemory capture shows it, agentmemory capture --drain (or POST /agentmemory/capture/drain) sends it now, and it is retried automatically at the next boot and by the next hook that reaches the server.
> [accordion] Export returns 413
>
> GET /agentmemory/export refuses to assemble a response over the engine's transport frame limit instead of truncating it silently. The body is {"oversized": true, "bytes": , "limitBytes": , "stoppedAt": ""}, naming the collection it was building when it hit the cap. Page through the store instead with ?maxSessions= and ?offset=.
> [accordion] Hybrid search stops returning known records
>
