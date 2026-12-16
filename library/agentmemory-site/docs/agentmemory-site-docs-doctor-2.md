---
title: "Doctor checks: engine-version-mismatch"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/doctor.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Doctor checks: engine-version-mismatch."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-doctor.md
---

# Doctor checks

> Source: https://www.agent-memory.dev/docs/doctor.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Doctor checks: engine-version-mismatch.

## engine-version-mismatch

No iii binary matches the version that agentmemory pins (0.25.1). The check passes when the private install at ~/.agentmemory/bin/iii has the pinned version, even if a different iii is on PATH. A mismatched engine shows up as EPIPE reconnect loops and empty search results.

Fix: runs the installer for the pinned engine, stops agentmemory, and starts it again. When an engine that agentmemory does not manage is running, the fix is manual: check that engine's version, or stop it before you start agentmemory.

## state-store-not-persistent

For a managed local engine, the state store is not writing to disk, so memories will be lost on restart. This triggers when the Worker Compose state adapter is not file-based (and not Redis), when its file_path is relative, or when no store file appeared on disk after the worker ran past the flush window. agentmemory status prints State store: <path> and exits 1 for the same condition.

This check has no automatic fix. Before restarting, export what the engine holds with GET /agentmemory/export, verify the backup, make the data directory writable, run agentmemory stop and start again, then restore with POST /agentmemory/import (strategy: "merge").

## viewer-unreachable

The viewer port (REST port + 2, default 3113) does not answer. The usual cause is another process on that port.

Fix: stops agentmemory and starts it again.

## stale-pidfile

The pidfile records a process that no longer exists. This happens after a hard kill, an out-of-memory kill, or a host reboot.

Fix: clears the pidfile and engine state, then starts agentmemory.

## env-placeholder-keys

.env has a provider key with a placeholder value, for example ANTHROPIC_API_KEY=sk-ant-... or =your-key-here. agentmemory treats these as missing.

Fix: opens .env in $EDITOR. Paste a real key or comment out the line.

## iii-on-path-not-local-bin

An iii binary is on your PATH, and the private install at ~/.agentmemory/bin/iii is missing or has a different version than the pin. agentmemory keeps its own engine in ~/.agentmemory/bin so that an iii you installed yourself (Homebrew, cargo, or by hand) stays as it is. The check passes when the PATH binary is the private install, or when the private install has the pinned version.

This check has no automatic fix. The suggested action is to install the pinned version into ~/.agentmemory/bin. When engine-version-mismatch also fails, accept its fix: it runs the same installer. The installer does not change your PATH. agentmemory uses the private install when the iii on PATH does not have the pinned version.
