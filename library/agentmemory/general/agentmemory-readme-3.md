---
title: "agentmemory README: agentmemory README (continued 4)"
category: general
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md
last_reviewed: 2026-12-14
verified_against: "agentmemory@d82d75d (2026-12-13)"
task: "Use agentmemory README: agentmemory README (continued 4)."
relates_to:
  - by-subject/agentmemory/general/agentmemory-readme.md
  - by-subject/agentmemory/general/agentmemory-readme-2.md
  - by-subject/agentmemory/general/agentmemory-readme-4.md
---

# agentmemory README

> Source: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md · Verified against: agentmemory@d82d75d (2026-12-13) · Last reviewed: 2026-12-14 · Task: Use agentmemory README: agentmemory README (continued 4).

## agentmemory README (continued 4)

[Build memory workers in Python, Go or Rust](https://github.com/rohitg00/agentmemory/blob/v0.9.36/examples/workers/). A Python agent can save a decision, a Go service can find it after a restart, and a Rust tool can open the full note. Any language with an HTTP client can use the REST API.

- Capture: native hooks and plugins record supported session events, with secret scrubbing and offline replay.
- Recall: keyword search works without an API key; local or remote embeddings add semantic search.
- Continue: retrieve project history, lessons and session handoffs from another agent.
- Inspect: browse, edit, export and forget memories in the live viewer.

## Install

Requirements:

- Node.js 20 or newer with npm and npx (node -v, npm -v, and npx -v).
- macOS/Linux also need curl, a POSIX sh, and tar for automatic runtime setup.
- Windows users can use WSL2 or follow the native Windows setup.

Start setup:

```bash
npx -y @agentmemory/agentmemory@latest
```

Choose your agents and either a provider or keyless mode. Setup writes the configuration, starts the memory server, and offers a global install for the agentmemory command. -y accepts the npm package prompt; @latest selects the current release. LLM-written observation compression is opt-in with a provider and AGENTMEMORY_AUTO_COMPRESS=true.

Without an embedding provider, memory_recall and memory_smart_search use BM25 and can also use matches from an existing graph index. For free on-device semantic recall, set EMBEDDING_PROVIDER=local in ~/.agentmemory/.env and restart. The first embedding request downloads Xenova/all-MiniLM-L6-v2; inference runs locally after that initial model download.

The API is at http://localhost:3111 and the live viewer at http://localhost:3113. Both bind to loopback by default. Configuration lives in ~/.agentmemory/.env; see data storage for memory locations and separate instances.

Run the demo against a test store if you want sample history. For a host without bundled skills, the second command lets you choose which to install.

```bash
npx -y @agentmemory/agentmemory@latest demo  # seed sample sessions + exercise recall
npx skills add rohitg00/agentmemory
```

The keyword searches should hit in default keyless mode through BM25. The demo's database performance optimization query is intentionally semantic and can return zero until an embedding provider is configured.

Prefer to let a coding agent do the whole thing? Hand it one instruction:

> Retrieve and follow the instructions at: https://raw.githubusercontent.com/rohitg00/agentmemory/main/INSTALL_FOR_AGENTS.md

## Install (cont. 1)

Use agentmemory connect <agent> --dry-run to preview changes for your host. Run it again without --dry-run to apply them. If you skipped the global install, replace agentmemory with npx -y @agentmemory/agentmemory@latest in everyday commands.

For a cloud agent, scheduled job or teammate with separate permissions, use workspace credentials. A cloud process cannot reach your laptop through its own localhost.

<details>
<summary><strong>Global install / EACCES</strong></summary>

```bash
npm install -g @agentmemory/agentmemory@latest
```

The npx command above remains the canonical fresh-install path and avoids global-prefix permission issues.

</details>

<details>
<summary><strong>npx serves an old version</strong></summary>

Compare npx -y @agentmemory/agentmemory@latest --version with agentmemory --version. They may refer to different installations. To try features on main before an npm release, build from source.

</details>
