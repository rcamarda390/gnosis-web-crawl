---
title: "State storage: Moving between backends"
category: docs
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/v0.9.36/docs/reliability/state-storage.md
last_reviewed: 2026-12-14
verified_against: "agentmemory@d82d75d (2026-12-13)"
task: "Use State storage: Moving between backends."
relates_to:
  - by-subject/agentmemory/docs/agentmemory-docs-reliability-state-storage.md
---

# State storage

> Source: https://github.com/rohitg00/agentmemory/blob/v0.9.36/docs/reliability/state-storage.md · Verified against: agentmemory@d82d75d (2026-12-13) · Last reviewed: 2026-12-14 · Task: Use State storage: Moving between backends.

## Moving between backends

Changing AGENTMEMORY_STATE_BACKEND selects the target backend's existing data. It does not copy or delete the old backend. A new target starts empty.

Pause capture and other writes during migration. Keep a backup of the original backend until you have checked the destination. Export/import transfers the supported memory and session collections; it is not a replacement for a full backup of credentials and operational state.

Run the following commands in a new private directory. They require curl and jq and work in bash or zsh. They use the local daemon on port 3111 and read its generated secret from ~/.agentmemory/secret. If you configured an explicit secret, set AGENTMEMORY_SECRET in the shell to the same value. Do not enable shell tracing while running them.

While the old backend is still running, export and validate the backup:

```sh
(
  set -eu
  umask 077
  agentmemory_secret=${AGENTMEMORY_SECRET:-$(cat "$HOME/.agentmemory/secret")}
  test -n "$agentmemory_secret"
  curl -fsS -H "Authorization: Bearer $agentmemory_secret" \
    http://127.0.0.1:3111/agentmemory/export > backup.json
  jq -e '
    (.version | type == "string") and
    (.exportedAt | type == "string") and
    (.sessions | type == "array") and
    (.memories | type == "array") and
    (.summaries | type == "array") and
    (.observations | type == "object") and
    (.pagination == null) and (.collectionPagination == null)
  ' backup.json > /dev/null
)
```

Continue only after that block exits successfully. Stop AgentMemory, update the backend settings, and start it again. Import into the new backend:

## Moving between backends (cont. 1)

```sh
(
  set -eu
  umask 077
  agentmemory_secret=${AGENTMEMORY_SECRET:-$(cat "$HOME/.agentmemory/secret")}
  test -n "$agentmemory_secret"
  jq -n --slurpfile data backup.json \
    '{exportData: $data[0], strategy: "merge"}' > import.json
  curl -fsS -H "Authorization: Bearer $agentmemory_secret" \
    -H 'Content-Type: application/json' \
    --data-binary @import.json \
    http://127.0.0.1:3111/agentmemory/import > import-result.json
  jq -e '.success == true' import-result.json > /dev/null
)
```

Check import-result.json, confirm representative old memories are recalled, and allow the configured persistence window before testing a restart. Keep the export private: it contains memory contents. Once verified, resume capture and writes.

For larger stores, /agentmemory/export accepts maxSessions and offset for sessions; collectionLimit and collectionOffset for other collections; and collections for a named subset. Collect every page before switching backends and import each with merge. The single-export validation above deliberately rejects paginated or selected exports. Import also supports skip and replace; replace requires a complete export and deletes destination records.

Access logs follow each exported memory, lesson or observation. Selecting accessLogs alone returns no rows. For large backups, page collections=memories,lessons,accessLogs with collectionLimit and collectionOffset, then page collections=sessions,accessLogs with maxSessions and offset to include observation logs. Export other collections separately. The accessLogs total counts all stored logs. Continue until the target collections report no more pages. With skip, existing targets keep their local access history. If an import saves a target but fails to save its log, retry the same backup page with skip. The importer can finish the interrupted pair without rewriting the target or replacing any local history recorded since the failure.
