---
title: "Changelog: Added (cont. 1)"
category: general
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Changelog: Added (cont. 1)."
relates_to:
  - by-subject/gnosis-mcp/general/gnosis-mcp-changelog.md
  - by-subject/gnosis-mcp/general/gnosis-mcp-changelog-2.md
  - by-subject/gnosis-mcp/general/gnosis-mcp-changelog-4.md
---

# Changelog

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/CHANGELOG.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Added (cont. 1).

## Added (cont. 1)

- setup writes the rule that makes the agent use it. An MCP server can
  return an instructions field and Claude Code surfaces it — dsh-mcp-client
  registers the tools and discards it. Mounting without that preamble produces
  tools the agent has no reason to prefer, which is the most common way a
  correct install goes unused. Where a client drops instructions, setup
  installs a short rule into that client's always-loaded instruction file
  ($DSH_HOME/AGENTS.md, ~/.codex/AGENTS.md, ~/.gemini/GEMINI.md,
  .cursor/rules/gnosis.mdc). The rule is written only after the server entry
  exists: telling an agent to prefer tools its client has never heard of is
  worse than saying nothing.

- gnosis-mcp doctor — is it installed, and is it actually being used? A
  superset of check: database health, then which clients are wired and where,
  then the clients the access log says have really called this server. That last
  section is the only non-speculative answer to "will anyone use it", because it
  is evidence rather than intent. Exit 1 on an unhealthy database, an
  uninitialized schema, no wired client, or a composition the harness rejects.
  Wired-but-never-called is a warning — a machine that installed gnosis five
  minutes ago is in exactly that state — and --strict promotes it to an exit
  code for CI. On a DeepSeek Harness machine it also runs dsh --dump-config,
  which composes every layer and refuses to print a tree it cannot load: the only
  check that catches a row the loader rejects rather than one that merely looks
  wrong.

- DocBackend.client_usage() — per-client call counts and last-seen
  timestamps from search_access_log, on both backends. Returns an empty list
  rather than raising on a schema that predates the client column.

## Changed

- The DeepSeek Harness row belongs in the profile patch layer, not an agent
  preset. A preset is chosen per session and sessions on a shipped preset
  cannot be edited at all, so anything less than the profile layer means "gnosis
  is available in some sessions" — which is not a property an agent can rely on.
  The layer reloads live, so setup --write needs no restart.
- check and doctor share one health probe, so the shutdown path is
  identical on both and the failure messages cannot drift apart.

## Fixed

- setup refuses to duplicate a hand-written wiring row. Anyone who
  followed an earlier README has a - id: mcp-gnosis entry with no markers
  around it; appending a managed block would leave two rows carrying one id in a
  single patch array. It now stops and names the row to delete. (Found on the
  machine this was written on — the first real install hit it.)
- setup no longer rewrites a config file it cannot parse, and no longer
  half-writes one: every write goes through a sibling temp file plus
  os.replace, because a truncated client config takes every _other_ MCP server
  in that file down with it.
- A v* tag push now creates the GitHub Release and the Codeberg mirror.
  Both jobs declared needs: [check, tag], and tag is skipped on a tag push —
  the tag already exists, that is what triggered the run. A skipped dependency
  skips its dependents, so the documented tag path published to PyPI and the MCP
  Registry and then created no release notes and no mirror, silently. Found by
  needing exactly that path: this release's own commit failed CI on a format
  check, and the retry had no pyproject.toml change left to trigger on.
- ruff format --check is part of the release gate, not just the linter.
  The first CI run of this release failed on it after ruff check and all 844
  tests passed locally — a fine way to learn that they are two different
  commands, a poor way to find out mid-release.

## [0.16.2] - 2026-09-10

A documentation release, plus the first contribution to land since 0.16.0.
Nothing in the package changed; what changed is whether you can find out how to
use it.
