---
title: "Security Model: Memory store paths"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/security-model.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Security Model: Memory store paths."
relates_to: ["headroom-docs-content-docs-security-model", "headroom-docs-content-docs-security-model-3", "headroom-docs-content-docs-security-model-5"]
---

# Security Model

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/security-model.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Security Model: Memory store paths.

## Memory store paths

Memory is the one store that does **not** default into the global workspace. With
`--memory` enabled and `--memory-db-path` unset, the proxy creates
`{cwd}/.headroom/memory.db` — relative to the working directory the proxy was launched
from, so a fleet running agents in many repos produces many databases.

Partitioning is then governed by `--memory-storage`, which defaults to `project`:

| Mode | Where memories land |
|---|---|
| `project` (default) | One DB per resolved workspace, under `<db_path_dir>/memories/projects/<basename>-<hash>/memory.db` |
| `user` | One DB per resolved identity — see the note on `x-headroom-user-id` below |
| `global` | A single shared DB — the `--memory-db-path` file itself |

`--memory-db-path` (env `HEADROOM_MEMORY_DB_PATH`) sets the `global`-mode file and seeds
the storage root for `project` mode. Scoping can also be steered per-request with the
`x-headroom-project-id` and `x-headroom-cwd` headers.

`x-headroom-user-id` is treated differently, and the distinction matters for anyone
reasoning about who can read whose memories. It is a partition **hint, not an
authenticated identity**, and `resolve_memory_identity` honors it only for loopback
callers — the single-user local model. Any other caller is bound to a hash of
`HEADROOM_PROXY_TOKEN`, or failing that the server's OS user, so a network client cannot
select another user's partition by asserting a header. The check fails closed: a request
whose peer metadata is missing is not treated as loopback, so unusual ASGI transports
cannot opt into header trust. Multi-tenant deployments replace the default resolver
through `set_identity_resolver`; the OSS proxy ships only the single-user default.

For an inventory or a data-deletion procedure, enumerate project-local
`.headroom/` directories as well as the workspace — memories are the store most likely
to sit outside it.

## The CCR cache deserves specific attention

CCR ("Compress-Cache-Retrieve") makes compression reversible by keeping the original
content so the model can retrieve it on demand. That original is written to disk.

By default — `HEADROOM_CCR_BACKEND` unset or `sqlite` — entries land in
`~/.headroom/ccr_store.db` as one JSON row per entry, with the original in an
`original_content` field, in plaintext. The store is restart-safe by design, because the
30-minute TTL assumes it can be shared across worker processes.

Concretely: if a tool result contained a credential, an internal hostname, or a customer
record, that value is on disk in a readable SQLite database for at least the TTL window.

Two behaviors worth knowing:

- **Expiry is lazy, not scheduled.** Expired rows are removed by a sweep that runs on
  lookup, not by a background timer. On an idle proxy, content past its TTL remains on
  disk until the next access. The TTL bounds *retrievability*, not *residency*.
- **The backend can fall back silently.** If the SQLite backend fails to initialize,
  Headroom logs a warning and continues with an in-memory store. Retrieval still works;
  it simply stops surviving restarts.

To avoid disk persistence entirely:

```bash
HEADROOM_CCR_BACKEND=memory headroom proxy --port 8787
```

This trades restart-safety and multi-worker sharing for keeping originals in process
memory only.
