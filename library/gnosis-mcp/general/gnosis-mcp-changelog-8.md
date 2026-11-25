---
title: "Changelog: Fixed"
category: general
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Changelog: Fixed."
relates_to:
  - by-subject/gnosis-mcp/general/gnosis-mcp-changelog.md
  - by-subject/gnosis-mcp/general/gnosis-mcp-changelog-7.md
  - by-subject/gnosis-mcp/general/gnosis-mcp-changelog-9.md
---

# Changelog

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/CHANGELOG.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Fixed.

## Fixed

- Version parity completed for the v0.14.0 bump — the v0.14.0 release
  commit updated only four of the version-bearing files; .claude-plugin/plugin.json,
  pkg/arch/PKGBUILD, pkg/arch/.SRCINFO, and docs/rest-api.md stayed at
  0.13.3, so check-versions.sh failed the publish check job in 8 seconds
  and v0.14.0 never reached PyPI, never got a tag, and never produced a GitHub
  Release (a quieter cousin of the v0.11.4–v0.13.2 pipeline skip). This
  release realigns every file via scripts/bump-version.sh.
- ruff format drift in src/gnosis_mcp/rest.py (introduced with the
  /v1/embed work) that failed CI on main and would have failed the publish
  test job even past the parity gate.

## Security

- Warn on unauthenticated public REST bind (previously committed as
  ea154de but never released): when --rest is enabled on a non-loopback
  host with no GNOSIS_MCP_API_KEY — the Docker default binds 0.0.0.0 —
  the server now logs a loud SECURITY warning, since the read API and
  /v1/embed would otherwise be open to anyone who can reach the port.
  Warning rather than fail-closed, to avoid breaking running deployments.
- sdist scoped (same commit): [tool.hatch.build.targets.sdist] now
  excludes docs/, scripts/, tests/, .github/, .claude/, and
  *.db, so internal files with absolute machine paths no longer ship in
  the public PyPI source tarball.

## [0.14.0] - 2026-05-26

### Added

- POST /v1/embed — first-class embeddings endpoint. OpenAI-compatible
  shape ({texts, model?} → {model, dim, vectors, usage}), so any client that
  already speaks OpenAI's embeddings API can point at gnosis-mcp and get a
  drop-in self-hosted alternative. Embeddings were already used internally for
  the /api/search auto-embed path, but external services couldn't call them
  directly; this exposes that work as a stable public endpoint.

  Per-request model override is supported, locked to the configured provider
  (GNOSIS_MCP_EMBED_PROVIDER). Reuses the existing ApiKeyMiddleware Bearer
  auth, so deploying gnosis-mcp as a shared team embeddings service works the
  same way as locking down the existing REST API.

  Limits: max 256 texts per request, max 50 KB per text. Returns 400 on shape
  errors, 503 when the [embeddings] extra is missing or the provider raises.

### Changed

- CORS preflight now advertises GET, POST, OPTIONS (was GET, OPTIONS) so
  browser clients can call POST /v1/embed without a CORS rejection.

## [0.13.3] - 2026-04-19

### Fixed

- Publish pipeline unblock — every release since v0.11.3 had its test job fail on ruff format --check (I was running ruff check locally but not ruff format). Because test gates every downstream job in publish.yml, PyPI, MCP Registry, tag creation, GitHub Release, Codeberg mirror, and the Arch-sums auto-PR were all skipped for ten consecutive releases. Net effect: the main branch had code up to v0.13.2 while PyPI was stuck at 0.11.3 and gnosismcp.com rendered v0.11.2. Applied ruff format to the 9 files it flagged (no logic change, whitespace + line-break normalisation only) and cut this dead-simple patch so the pipeline gets another push to react to. No functional code change versus v0.13.2.

### Security
