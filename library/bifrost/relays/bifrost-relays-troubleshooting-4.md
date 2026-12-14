---
title: "Troubleshooting: A relay from config.json or Helm is missing"
category: relays
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/relays/troubleshooting.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Troubleshooting: A relay from config.json or Helm is missing."
relates_to:
  - by-subject/bifrost/relays/bifrost-relays-troubleshooting.md
  - by-subject/bifrost/relays/bifrost-relays-troubleshooting-3.md
---

# Troubleshooting

> Source: https://docs.getbifrost.ai/relays/troubleshooting.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Troubleshooting: A relay from config.json or Helm is missing.

## A relay from config.json or Helm is missing

Look for one of these warnings in the server log at startup:

| Log message | Why | Fix |
| - | - | - |
| skipping relay "web-search" from config file: ... | The entry has an invalid setting. The rest of the message says which. | Fix the setting. The dashboard and POST /api/relays show the same validation errors, which can be easier to read. |
| skipping duplicate relay "web-search" from config file | Two entries share a name. | Rename or remove one. |
| config store is disabled: relays cannot be managed | The config store is turned off. | Turn on the [config store](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-storage.md). |

If a virtual key in the same file names a relay that does not exist, that one grant is skipped with a warning and the rest of the key is loaded. Fix the relay, and the grant is applied the next time the key's entry is synced.
