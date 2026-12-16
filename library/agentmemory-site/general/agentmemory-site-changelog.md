---
title: "Changelog"
category: general
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/changelog
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Changelog."
relates_to:
  - by-subject/agentmemory-site/general/agentmemory-site-changelog-2.md
---

# Changelog

> Source: https://www.agent-memory.dev/changelog · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Changelog.

Upgrade notes, fixes and new features from the latest 12 releases.

[Full changelog on GitHub](https://github.com/rohitg00/agentmemory/blob/main/CHANGELOG.md)

Jump to a release

- [v0.9.37Dec 15, 2026](by-subject/agentmemory-site/general/agentmemory-site-changelog.md)
- [v0.9.36Dec 13, 2026](by-subject/agentmemory-site/general/agentmemory-site-changelog.md)
- [v0.9.35Dec 6, 2026](by-subject/agentmemory-site/general/agentmemory-site-changelog.md)
- [v0.9.34Nov 28, 2026](by-subject/agentmemory-site/general/agentmemory-site-changelog.md)
- [v0.9.33Nov 9, 2026](by-subject/agentmemory-site/general/agentmemory-site-changelog.md)
- [v0.9.32Nov 4, 2026](by-subject/agentmemory-site/general/agentmemory-site-changelog.md)
- [v0.9.31Oct 25, 2026](by-subject/agentmemory-site/general/agentmemory-site-changelog.md)
- [v0.9.30Oct 6, 2026](by-subject/agentmemory-site/general/agentmemory-site-changelog.md)
- [v0.9.29Aug 16, 2026](by-subject/agentmemory-site/general/agentmemory-site-changelog.md)
- [v0.9.28Jul 19, 2026](by-subject/agentmemory-site/general/agentmemory-site-changelog.md)
- [v0.9.27Jun 7, 2026](by-subject/agentmemory-site/general/agentmemory-site-changelog.md)
- [v0.9.26Jun 3, 2026](by-subject/agentmemory-site/general/agentmemory-site-changelog.md)

## [v0.9.37](https://www.agent-memory.dev/changelog\#v0.9.37)

LatestDec 15, 2026

## Upgrade notes

- Upgrade the daemon and MCP bridge together to use session-qualified evidence references. The engine, SDK and helpers stay on iii 0.25.1.
- For file-backed workspaces, stop the daemon before a backup and include state_store.db/.workspace-recovery/ with its matching store. Use one writer per data directory. Recovery covers a process crash with the disk intact. See [state storage](https://github.com/rohitg00/agentmemory/blob/main/docs/reliability/state-storage.md).

## Added

- Recall can return verbatim passages with source references and UTF-16 offsets under a caller-supplied budget. Set AGENTMEMORY_EVIDENCE_TOKENIZER_DIR to count tokens locally. The default limit counts UTF-8 bytes. See [recall](https://github.com/rohitg00/agentmemory/blob/main/docs/recall.md) (#1983, #1984, #1986).
- File-backed workspaces sync records, job leases and checkpoints before acknowledgment. Workers polling for jobs skip repeated scans of idle workspaces and verify each due job before leasing it (#1985, #1986).
- Evaluation reports track recall, multi-hop evidence and changes from the previous release. The comparison charts distinguish archived results from fresh runs (#1981, #1983, #1984, #1986).

## Fixed

- Git snapshots now commit only state.json. Previously staged files stay staged. Earlier commits are unchanged.
- The worker retries failed deletion of encrypted vector receipts and preserves completed receipts during shutdown. Custom OpenAI-compatible endpoints skip receipt reuse because model weights can change under the same name. A restart may require another embedding call. See [vector recovery](https://github.com/rohitg00/agentmemory/blob/main/docs/reliability/source-and-vector-recovery.md).
- Evidence packets omit claims cut off after an abbreviation. MCP advertises both ID lists and structured observation references. Docker forwards the tokenizer directory and a failed tokenizer load can be retried without restarting.
- The crash benchmark checks the worker's explicit vector checkpoint status before falling back to bucket counts on older workers.

## [v0.9.36](https://www.agent-memory.dev/changelog\#v0.9.36)

Dec 13, 2026

## Security

- Agent integrations, the CLI and the filesystem watcher now require HTTPS for remote memory servers, even without a token. Clients refuse redirects so conversation data cannot be forwarded to another endpoint. Replace remote HTTP URLs with HTTPS or use a loopback SSH tunnel. The previous AGENTMEMORY_REQUIRE_HTTPS setting is no longer needed.
