---
title: "Agents in sandboxes: Boat"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/guides/sandboxes.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Agents in sandboxes: Boat."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-guides-sandboxes.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-guides-sandboxes-3.md
---

# Agents in sandboxes

> Source: https://www.agent-memory.dev/docs/guides/sandboxes.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Agents in sandboxes: Boat.

## Boat

\* \*\*Node.js.\*\* Machines run Ubuntu with Node.js 24 as the default. See [Tools](https://docs.boat.dev/machines/tools).
\* \*\*Network.\*\* Outbound traffic is open by default. Allow only your memory server with boat network set  allow --allow memory.example.com. See [Outbound network policy](https://docs.boat.dev/network-policy/outbound).
\* \*\*Environment.\*\* Pass the variables with boat new --env KEY=value, or store them on an environment with boat env set-var. See [Secrets](https://docs.boat.dev/environments/secrets).
\* \*\*Persistence.\*\* A sandbox stops one hour after it is created or resumed, by default. A stop keeps the disk for at least 14 days, and saved snapshots have no scheduled expiry. See [boat docs](https://docs.boat.dev/llms.txt).

## InstaBox

\* \*\*Node.js.\*\* Node.js 22 is installed in every template except ci. See [Templates](https://instabox.sh/docs/machines/templates).
\* \*\*Network.\*\* Without a policy, a machine can reach any public address. Restrict it with --allow-domain or --block-outbound. See [Network policy](https://instabox.sh/docs/security/network-policy).
\* \*\*Environment.\*\* Pass the variables with instabox create --env KEY=value or --env-file. See [Environment](https://instabox.sh/docs/machines/environment).
\* \*\*Persistence.\*\* A machine pauses after 30 minutes idle and keeps its memory and processes. A machine and its snapshots stay until you delete them. See [Auto-pause](https://instabox.sh/docs/machines/auto-pause) and [Storage](https://instabox.sh/docs/machines/storage).
