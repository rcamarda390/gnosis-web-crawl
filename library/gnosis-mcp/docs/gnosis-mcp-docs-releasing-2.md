---
title: "Releasing gnosis-mcp: 5. What the tag push automates"
category: docs
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/releasing.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Releasing gnosis-mcp: 5. What the tag push automates."
relates_to:
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-releasing.md
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-releasing-3.md
---

# Releasing gnosis-mcp

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/releasing.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Releasing gnosis-mcp: 5. What the tag push automates.

## 5. What the tag push automates

.github/workflows/publish.yml fires on any v* tag:

1. Tag-version parity check (REF_TAG == pyproject version)
2. uv sync --extra dev --extra embeddings --extra postgres --extra web
3. ruff check .
4. uv run pytest -x
5. scripts/check-versions.sh
6. uv build — wheel + sdist
7. uv publish — PyPI
8. mcp-publisher publish — MCP Registry

.github/workflows/docker.yml fires on the same tag:

1. Multi-arch build (linux/amd64 + linux/arm64)
2. Push to ghcr.io/nicholasglazer/gnosis-mcp:{version,major.minor,latest}

Both run in parallel, typically complete in 10–15 minutes.

## 6. Post-release — confirm the registries resolved

| Channel | URL | How to confirm |
|---|---|---|
| PyPI | https://pypi.org/project/gnosis-mcp/ | pip install gnosis-mcp==X.Y.Z works |
| GHCR | https://github.com/nicholasglazer/gnosis-mcp/pkgs/container/gnosis-mcp | docker pull ghcr.io/nicholasglazer/gnosis-mcp:X.Y.Z works |
| MCP Registry | https://registry.modelcontextprotocol.io/v0/servers?search=gnosis | gnosis-mcp entry shows X.Y.Z |
| GitHub Release | https://github.com/nicholasglazer/gnosis-mcp/releases | Tag appears with CHANGELOG-derived release notes |

If any is missing after 30 min:
- GitHub Actions logs under the tag's run
- For PyPI 2-factor: the API token may have expired; rotate via
  PyPI → Account → API tokens

## 7. Update the website (separate repo)

gnosismcp.com is a different repo with a different deploy pipeline.
Always do this after the library tag has been pushed so the registry
badges on the site link to a resolvable version.

```bash
cd /home/ng/prod/gnosismcp.com
scripts/bump-version.sh 0.11.0          # edits hero + JSON-LD + llms.txt
pnpm graph-data                          # rebuild the graph snapshot
pnpm build                               # rebuild site
wrangler pages deploy .svelte-kit/cloudflare --project-name gnosismcp-com
```

### What the website bump touches

- src/app.html — JSON-LD softwareVersion (for SEO/schema.org)
- src/routes/+page.svelte — hero line v0.11.0 · MIT · Python 3.11+
- static/llms.txt — ## Measured numbers (v0.11.0, laptop CPU) header

Commit the diff and push — the site is a CF Pages project, so the
deploy itself happens via wrangler, not via git integration.

## 8. Arch Linux / AUR (two-phase)

pkg/arch/PKGBUILD is in-repo so Arch users can makepkg locally even
before the AUR publish. Bumping is two phases because sha256sums can
only be computed after PyPI has the new sdist online.

## Phase A — at bump time (automatic)

scripts/bump-version.sh already:

- bumps pkgver, resets pkgrel=1
- regenerates pkg/arch/.SRCINFO (via makepkg --printsrcinfo if
  available, else a sed fallback)
- leaves sha256sums pointing at the OLD hash on purpose — if we blew
  it away here, makepkg would silently accept any tampered tarball

## Phase B — after publish.yml finishes uploading to PyPI

```bash
# Wait for https://pypi.org/project/gnosis-mcp/#files to show X.Y.Z
scripts/update-arch-sums.sh 0.11.0     # or omit — reads pkgver from PKGBUILD
```

This downloads the sdist from the predictable PyPI source URL, computes
the sha256, rewrites PKGBUILD + regenerates .SRCINFO, and prints the
AUR-repo git push instructions.

Then commit the Phase B changes back to gnosis-mcp itself:

```bash
git add pkg/arch/PKGBUILD pkg/arch/.SRCINFO
git commit -m "pkg(arch): sha256 for 0.11.0"
git push selify main && git push codeberg main && git push github main
```

## First-time AUR publish (one-off)

If this is the first time shipping to AUR (gnosis-mcp not registered
yet — gnosis-mcp is a CLI tool, so we drop the python- prefix that
libraries use):

```bash
ssh aur@aur.archlinux.org submit gnosis-mcp      # reserves the name
git clone ssh://aur@aur.archlinux.org/gnosis-mcp.git ~/aur-gnosis-mcp
cp pkg/arch/PKGBUILD pkg/arch/.SRCINFO ~/aur-gnosis-mcp/
cd ~/aur-gnosis-mcp && git add . && git commit -m "initial import 0.11.2" && git push
```

Then verify the package is visible at
https://aur.archlinux.org/packages/gnosis-mcp.
