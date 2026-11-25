---
title: "Releasing gnosis-mcp: Lower-maintenance alternative: -git flavor only"
category: docs
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/releasing.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Releasing gnosis-mcp: Lower-maintenance alternative: -git flavor only."
relates_to:
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-releasing.md
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-releasing-2.md
---

# Releasing gnosis-mcp

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/releasing.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Releasing gnosis-mcp: Lower-maintenance alternative: -git flavor only.

## Lower-maintenance alternative: -git flavor only

pkg/arch/PKGBUILD-git tracks main and doesn't need per-release
bumps. If full AUR maintenance sounds like a chore, publish only
gnosis-mcp-git and users get rolling releases from source.

## 9. Other post-release tasks (manual)

- [ ] Announce: HN / r/selfhosted / r/LocalLLaMA / X (if relevant)
- [ ] Refresh README badges if any changed (test count etc.)
- [ ] Open a [Unreleased] stub PR for the next version's upcoming
  changes (helps contributors know where to log entries)

## 9. Hotfix flow (for urgent patches)

If a critical bug needs a same-day fix:

```bash
git checkout main
# apply the fix
git commit -m "fix: <short description>"
scripts/release.sh 0.11.1             # patch bump
git push github main --tags
# wait ~10 min for Actions, then:
cd /home/ng/prod/gnosismcp.com
scripts/bump-version.sh 0.11.1
pnpm build && wrangler pages deploy .svelte-kit/cloudflare --project-name gnosismcp-com
```

Hotfix versions skip the full pre-release checklist (§1). The trade-off:
accept that a hotfix may reveal additional regressions that need a
follow-up patch.

## 10. Yanking a release

If a release turns out to be broken:

```bash
# 1. Yank from PyPI (marks it "please don't install this" — doesn't delete)
python -m pip index versions gnosis-mcp              # confirm version exists
# Use PyPI web UI → project → manage → releases → Yank
# (no CLI for yanking; it's a deliberate speed bump)

# 2. Delete the GHCR image tag
gh api -X DELETE "user/packages/container/gnosis-mcp/versions/<version-id>"
#   (find version-id from `gh api user/packages/container/gnosis-mcp/versions`)

# 3. Unpublish from MCP Registry (contact @modelcontextprotocol admins
#    if no CLI — they have a moderation queue)

# 4. Delete the GitHub tag + release
gh release delete v0.11.0 --yes
git push github :refs/tags/v0.11.0
git push codeberg :refs/tags/v0.11.0

# 5. Immediately publish the fixed version as 0.11.1 (never re-use a
#    version number — it breaks any pinned installs)
```
