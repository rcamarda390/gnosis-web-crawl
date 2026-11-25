---
title: "Gnosis MCP -- MCP Documentation Server: Key Design Decisions (cont. 2)"
category: general
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/CLAUDE.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Gnosis MCP -- MCP Documentation Server: Key Design Decisions (cont. 2)."
relates_to:
  - by-subject/gnosis-mcp/general/gnosis-mcp-claude.md
  - by-subject/gnosis-mcp/general/gnosis-mcp-claude-3.md
  - by-subject/gnosis-mcp/general/gnosis-mcp-claude-5.md
---

# Gnosis MCP -- MCP Documentation Server

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/CLAUDE.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Gnosis MCP -- MCP Documentation Server: Key Design Decisions (cont. 2).

## Key Design Decisions (cont. 2)

- Client wiring is a registry, not a branch: clients.py holds one Client row per MCP client (config path, config key, entry shape, vendor mcp add command, always-loaded instruction file). setup and doctor read that table, so supporting a new client is a data change plus a test. Three strategies in order — the vendor's own CLI, then a marker-delimited managed block or a JSON merge, then a printed snippet — which is what makes the fallback universal rather than a list of clients someone remembered.
- instructions is not universal: an MCP server may return an instructions field and Claude Code surfaces it, but dsh-mcp-client registers the tools and discards it. Where a client drops it, setup writes the equivalent rule into that client's always-loaded instruction file. That is why Client.rules is None for exactly the clients that do forward instructions — a second copy would bill the user twice for one paragraph.
- Usage evidence, not intent: doctor reads search_access_log grouped by client (recorded from the session's initialize handshake). A config file proves someone meant to wire it up; a non-empty result proves an agent called it. Wired-but-never-called is a warning, and --strict turns it into an exit code for CI.
- A miss is a row, not an absence: a search_docs that matches nothing is logged with an empty file_path. The index saying "nothing here" is the most useful thing the log can record for whoever maintains the corpus, and it cannot be confused with a served document — usage ranks misses, get_top_accessed/get_context skip them. gnosis-mcp usage is the reader: calls, misses, top/never-served docs, by tool and client.

## Testing

```bash
pytest tests/               # Unit tests (862, no DB required)
gnosis-mcp check            # Integration check against live DB
```

## Versioning

Semantic versioning (pre-1.0). Patch numbers have no upper limit (0.7.99 is valid).

- Patch (0.7.x → 0.7.y): Bug fixes, small features, no new required deps
- Minor (0.7.x → 0.8.0): Breaking CLI/tool API changes, or significant architectural shift
- Major (→ 1.0.0): Stable tool/resource API, 300+ tests, all planned formats working

## Releases

Version lives in these files — all must match:

1. pyproject.toml → version = "X.Y.Z" (the publish workflow reads this one)
2. src/gnosis_mcp/__init__.py → __version__ = "X.Y.Z" (what serverInfo reports)
3. server.json → "version": "X.Y.Z" (2 places)
4. marketplace.json → "version": "X.Y.Z"
5. .claude-plugin/plugin.json → "version": "X.Y.Z"
6. docs/rest-api.md → the example /health payload
7. uv.lock → the project's own version (refresh with uv lock)

pkg/arch/PKGBUILD + .SRCINFO are the exception: bump-version.sh updates their
pkgver, but the sha256sums cover the published sdist, so they are refreshed in a
follow-up commit (scripts/update-arch-sums.sh) once PyPI has the artifact.

Every version commit MUST:

1. Bump every file above
2. Update CHANGELOG.md
3. Update relevant docs (README.md, llms.txt, llms-full.txt, CLAUDE.md) when adding features
4. All tests passing

Pipeline: push to main with changed pyproject.toml → publish.yml builds, publishes to PyPI + MCP Registry, then creates vX.Y.Z tag. Also triggers on manual v* tag pushes. No manual tagging needed.

Release notes: the GitHub Release body is the CHANGELOG.md section for
that version, extracted by scripts/release-notes.sh. --generate-notes only sees
merged pull requests — it published a twenty-fix release as a single embed fix and
credited github-actions[bot] as a new contributor — so it remains only as the
fallback for a version with no CHANGELOG section.

CRITICAL: PyPI renders README.md as the package page. Any change to README.md, images, or llms\*.txt MUST include a patch version bump — otherwise the changes never reach PyPI. When in doubt, bump the patch version.

Remotes: push to selify + codeberg + github (open-source project).
