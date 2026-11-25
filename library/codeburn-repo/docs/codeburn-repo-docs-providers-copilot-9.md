---
title: "Copilot: Live quota (Copilot subscription) (cont. 1)"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/copilot.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Copilot: Live quota (Copilot subscription) (cont. 1)."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-copilot.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-copilot-8.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-copilot-10.md
---

# Copilot

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/copilot.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Copilot: Live quota (Copilot subscription) (cont. 1).

## Live quota (Copilot subscription) (cont. 1)

1. ~/.config/github-copilot/hosts.json (github.com preferred), then
   apps.json. Written only by the older editor plugins; modern VS Code keeps
   its GitHub login in encrypted secret storage, which CodeBurn deliberately
   does not touch.
2. ~/.copilot/config.json, then ~/.copilot/settings.json (the CLI moved
   settings there in 1.0.35). The key holding the token is not documented and
   has moved between releases, so instead of guessing key names the parser
   takes the first string value carrying a GitHub access-token prefix
   (gho_, ghu_, ghp_, ghs_, github_pat_). ghr_ refresh tokens are
   skipped: the usage endpoint rejects them.
3. COPILOT_GITHUB_TOKEN, then GH_TOKEN, then GITHUB_TOKEN, matching the
   Copilot CLI's own order, with GH_HOST read from the same environment as
   the host those tokens belong to. A GUI-launched app rarely inherits these.
4. gh auth token, which resolves keyring vs ~/.config/gh/hosts.yml itself.
   The binary is located the same way CodeburnCLI locates codeburn. The host
   is read from that same hosts.yml (GH_CONFIG_DIR, then
   XDG_CONFIG_HOME/gh, then ~/.config/gh) rather than by spawning
   gh auth status: gh writes the file for every login, keyring-backed ones
   included, so a file read answers without a second subprocess. The pick
   mirrors gh's own: GH_HOST, else the single configured host, else
   github.com.
5. A token the user pastes into Settings, stored in CodeBurn's own
   provider-scoped keychain item together with the host typed beside it. A
   fine-grained personal access token with the Plan: Read-only permission is
   enough. Settings refuses a host no endpoint can be derived from at the
   field, so an unaddressable host never reaches the keychain record.

## Live quota (Copilot subscription) (cont. 2)

The Copilot CLI's own keychain item (generic password service copilot-cli)
is deliberately not read. It is written by a Node keyring library, so
/usr/bin/security is not in its partition list and every read would raise the
macOS "allow access?" dialog; a user who clicks Deny would see it again on each
refresh. Rung 4 reaches the same users anyway, because the Copilot CLI itself
falls back to gh.

Rung 4 costs a process spawn, so its answer is cached for probeCacheTTL
(5 minutes) and dropped on disconnect and before the one 401 re-read.
hasCredential is the cheap eligibility answer and never spawns: it
approximates rung 4 with an installed gh binary.

Rungs 2 to 5 are the menubar's. The CLI (src/quota/copilot.ts) and the
Electron surface (app/electron/quota/copilot.ts) still implement only rung 1,
whose files already carry the host their token belongs to.
