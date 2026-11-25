---
title: "Changelog: Added"
category: general
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Changelog: Added."
relates_to:
  - by-subject/gnosis-mcp/general/gnosis-mcp-changelog.md
  - by-subject/gnosis-mcp/general/gnosis-mcp-changelog-14.md
  - by-subject/gnosis-mcp/general/gnosis-mcp-changelog-16.md
---

# Changelog

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/CHANGELOG.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Added.

## Added

- Release pipeline (scripts/bump-version.sh, scripts/release.sh, scripts/update-arch-sums.sh, scripts/render-llms.py, docs/releasing.md). Single-command version bump across 13 files — pyproject, __init__.py, server.json, marketplace.json, SECURITY.md, CHANGELOG.md, pkg/arch/PKGBUILD, pkg/arch/.SRCINFO, docs/rest-api.md, docs/show-hn.md, demo/hero.tape, skills/setup/SKILL.md, uv.lock. Extended scripts/check-versions.sh now gates all seven version-bearing files in CI and on every parity check. scripts/release.sh verify <X.Y.Z> polls PyPI / GHCR / MCP Registry / GitHub / AUR after a tag push and reports which are live.
- Post-release Arch-sums PR workflow. A new job in .github/workflows/publish.yml polls PyPI until the new sdist resolves, computes the tarball sha256, and opens a PR with the PKGBUILD + .SRCINFO update. First-time AUR publish walkthrough in docs/releasing.md §8.
- Template-rendered llms.txt / llms-full.txt. Source lives in llms.txt.tmpl and llms-full.txt.tmpl with {{VERSION}} / {{TEST_COUNT}} / {{MCP_MEAN_MS}} / {{MCP_P95_MS}} tokens; CI gates the rendered output for drift.
- Agents + skills refresh. agents/corpus-sync.md (bulk ingest / prune / wipe / crawl / git-history lifecycle with playbooks), updated agents/doc-keeper.md (single-file CRUD lane), and rewritten skills: skills/search/, skills/ingest/, skills/tune/, skills/manage/. Users can drop these straight into ~/.claude/agents/ and ~/.claude/skills/.
- Benchmark experiments log (docs/bench-experiments-2026-04-18.md): full chunk-size sweep (1000 → 4000 chars), reranker comparison table (keyword, MiniLM, BGE-v2-m3, mxbai-large), hybrid-vs-keyword on vocabulary-matched corpora, with raw numbers and methodology.
- tests/bench/bench_real_corpus.py --embed-model / --embed-dim flags — swap the embedder for A/B retrieval-quality shoot-outs against any model that ships an ONNX artefact on HuggingFace.

## Added (cont. 1)

- GNOSIS_MCP_ALLOW_PRIVATE_CRAWL=true env override for the crawl SSRF guard — useful for local dev, CI, and Docker-internal testing. Mirrors the existing GNOSIS_MCP_WEBHOOK_ALLOW_PRIVATE pattern. Off by default.
- ONNX filename fallback in local_embed.py — tries onnx/model_quantized.onnx first, then onnx/model.onnx. Lets the embedder load any HF repo that ships either variant.
- /eval short-answer tooling exposed through the gnosis-mcp eval CLI and the tune skill — measures Hit@K / MRR / Precision@K on a user's own corpus in under a second.
- Docker image published to GHCR (ghcr.io/nicholasglazer/gnosis-mcp), multi-arch (linux/amd64, linux/arm64), built by .github/workflows/docker.yml on every tag push.
- Landing site refresh at [gnosismcp.com](https://gnosismcp.com): honest feature copy, fact-checked benchmark card, graph visualization driven by live documentation_links data, llms.txt + llms-full.txt served at the root for AI-assistant ingestion.
- Rewritten demo GIFs. demo/demo-hero.gif (440 KB) and demo/demo-crawl.gif (584 KB). Real commands only — no fake version echoes, no pip install during recording, no backgrounded-server noise. Source (VHS tape + staging scripts) lives in .internal/demo-source/.

## Fixed

- llms.txt and llms-full.txt now reflect the actual test count (632) and the current SDK version.
- CHANGELOG ordering: [Unreleased] stays at the top; All notable changes… preamble moved out of the release block so it doesn't get rolled into a version section on the next bump.
