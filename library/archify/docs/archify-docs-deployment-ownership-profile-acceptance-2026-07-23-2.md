---
title: "Deployment Ownership Profile Acceptance: Release gates"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/deployment-ownership-profile-acceptance-2026-07-23.md
last_reviewed: 2026-11-25
verified_against: "archify@73aaa06 (2026-10-05)"
task: "Use Deployment Ownership Profile Acceptance: Release gates."
relates_to:
  - by-subject/archify/docs/archify-docs-deployment-ownership-profile-acceptance-2026-07-23.md
---

# Deployment Ownership Profile Acceptance

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/deployment-ownership-profile-acceptance-2026-07-23.md · Verified against: archify@73aaa06 (2026-10-05) · Last reviewed: 2026-11-25 · Task: Use Deployment Ownership Profile Acceptance: Release gates.

## Release gates

- npm test: 472 passed, 0 failed
- npm run test:webm: Share/Route/Reach matrices and WebM readback passed; WebM contained 9/9 unique sampled frames
- Focused engineering/Gallery/README suite: 12 passed, 0 failed
- Zero-dependency installed package smoke: passed locally on macOS
- CI package smoke now runs the same Node harness on Ubuntu, macOS, and Windows
- ZIP integrity: passed; required standalone validator and engineering-profile module are present
- Generated Gallery and Guide freshness: passed through their reproducibility tests
- README / README_EN byte mirror: passed
- GitHub Actions YAML parse: passed
- git diff --check: passed

## Artifact fingerprints

- archify.zip: 0d129612c2dfd4145f03a5f9b67730a1001dfe043c23e3287cd050663227e3cc
- Deployment HTML: 3a8d12813da45b465f3f633a8c4341760e300d10961768274511c2203b331e0b
- README live proof GIF: 06526e75b813681bee1a8157774f2875603f6f75e1aa9497388aa810bff4e41e

## Next independent slice

Architecture Delta / PR Proof remains the strongest next growth candidate, but it must be designed separately around comparability, stable relationship IDs, removed-node geometry, and export semantics. It is intentionally not hidden inside this release.
