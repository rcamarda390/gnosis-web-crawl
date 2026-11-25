---
title: "Changelog: Added (Windows)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Added (Windows)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-56.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-58.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Added (Windows).

## Added (Windows)

- CodeBurn finds the sessions you ran inside WSL. An agent running in a WSL distro writes its history to the distro's Linux home, which Windows exposes as \\wsl$\<distro>\... and never under your user profile - so a Windows-only scan reported zero for everyone working that way. On Windows, discovery now also walks each distro's home/* and root directories for Claude Code (~/.claude) and Codex (~/.codex) history and merges it with your Windows sessions; the roots are additive, so they sit alongside CLAUDE_CONFIG_DIRS/CODEX_HOME rather than replacing them, and codeburn doctor lists each one so an empty result names the missing path. Distros are read from %SystemRoot%\System32\wsl.exe (absolute, so nothing dropped next to the CLI can impersonate it) with a 3-second timeout and a 60-second, mode-aware discovery TTL; container-runtime distros are skipped. Only running distros are scanned by default, because reaching into \\wsl$ boots a stopped distro and CodeBurn will not do that behind your back - CODEBURN_WSL=all opts into every installed distro, while CODEBURN_WSL=off immediately disables discovery and UNC access but keeps historical cache rows reportable. It is a read policy, not a cache input: changing it never discards retained history. Session fingerprints drop dev/ino for \\wsl$ paths, since the 9P share synthesizes them per mount and keying on them would re-read every WSL session on every run; mtime and size still catch both edits and appends. Stopping a distro does not lose its numbers: offline rows keep counting without statting the unavailable share, including when WSL was the provider's only source. Once the owning home is reachable, an ordinary deleted transcript is evicted normally (including Codex's raw result cache) instead of being mistaken for an offline root; Claude rows carrying PR attribution retain their existing historical exception. Everything is read-only, and the tray app inherits it unchanged. (#1059)

## Added (Windows) (cont. 1)

- codeburn menubar installs and launches the tray app on Windows. The same command that installs the macOS menubar now does the Windows one, through the same pinned-release path: it resolves windows-v<cliVersion>, falls back to a scan of the newest windows-v* release carrying both assets when that tag has none, downloads the .msi with the same retry and backoff, and verifies its sha256 before anything executes it - a mismatch aborts without ever handing the file to the installer. It then runs msiexec out of %SystemRoot%\System32 (never a bare name, so nothing dropped next to the CLI can impersonate it) with /i <msi> /passive /norestart, treats exit 3010 as installed-pending-restart and 1602 as a cancelled install rather than failures, and launches the exe named by the product's Uninstall registry key. An already-installed matching version skips the download and just launches; --force reinstalls.
