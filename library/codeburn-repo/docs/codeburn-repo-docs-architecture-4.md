---
title: "CodeBurn Architecture: WSL roots (Windows)"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/architecture.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use CodeBurn Architecture: WSL roots (Windows)."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-architecture.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-architecture-3.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-architecture-5.md
---

# CodeBurn Architecture

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/architecture.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use CodeBurn Architecture: WSL roots (Windows).

## WSL roots (Windows)

src/wsl.ts is inert off Windows: wslHomes() returns [] and nothing is spawned. On Windows it runs %SystemRoot%\System32\wsl.exe --list --quiet --running (3 s timeout, absolute path so nothing dropped next to the CLI can impersonate it), decodes its UTF-16LE output, keeps only lines shaped like a distro name (single token, no path-banned characters, no trailing period — which discards the "no installed distributions" prose wholesale), drops container-runtime distros, and enumerates \\wsl$\<distro>\home\* plus \\wsl$\<distro>\root. \\wsl$\ is probed before \\wsl.localhost\: the older spelling works on every build, while probing wsl.localhost on a build that lacks it stalls through MUP, SMB and DNS. Results have a 60-second, mode-aware TTL; changing running, all, or off takes effect immediately, and an orphan reconciliation re-probes before deciding whether a missing source is offline or deleted.

claude (via getClaudeConfigDirs) and codex (via createCodexProvider) append <wslHome>/.claude and <wslHome>/.codex to their root lists, so the existing multi-root discovery, probeRoots() and codeburn doctor cover them with no other changes. Roots are additive — they do not replace CLAUDE_CONFIG_DIRS/CODEX_HOME.

Two knock-on rules:

## WSL roots (Windows) (cont. 1)

- Running distros only by default. Touching \\wsl$\<distro> boots a stopped distro, which is intrusive and slow. CODEBURN_WSL=all opts into every installed distro; CODEBURN_WSL=off disables both discovery and UNC access while retained historical cache rows remain reportable. It is a read policy, never part of a cache fingerprint (see PROVIDER_ENV_VARS in src/session-cache.ts).
- Fingerprints drop dev/ino for \\wsl$ paths (fingerprintFile in src/session-cache.ts and src/codex-cache.ts). The 9P share synthesizes them per mount, so keying on them would re-parse every WSL session on every run; mtime+size alone still detects both a modification and an append.
- Offline and deleted are reconciled separately. A stopped distro drops its whole root out of discovery, so cached WSL rows remain reportable without statting the unavailable UNC share. When the owning home is still reachable, an undiscovered transcript is a real deletion and is evicted like a native source, including from Codex's separate raw-result cache. Claude rows carrying PR links retain the pre-existing historical-attribution exception. This also works when WSL was the provider's only source; the generic orphan pass still runs for cached WSL rows even with zero newly discovered files.

Session cwd values recorded inside WSL are Linux paths (/home/me/proj) that name nothing on the Windows filesystem. resolveCanonicalProjectPath (src/parser.ts) already refuses to walk a path that is not absolute *on the current platform*, so those are attributed to the recorded cwd verbatim instead of being walked or canonicalized.

src/providers/vscode-cline-parser.ts is a shared helper consumed by cline, ibm-bob, and kilo-code. It is not registered as a provider on its own.

For the per-provider data location, storage format, parser quirks, and test coverage, see docs/providers/.
