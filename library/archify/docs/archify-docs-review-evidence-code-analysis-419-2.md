---
title: "Code Analysis PR 419 validation: Changes verified"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/review-evidence/code-analysis-419.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use Code Analysis PR 419 validation: Changes verified."
relates_to:
  - by-subject/archify/docs/archify-docs-review-evidence-code-analysis-419.md
  - by-subject/archify/docs/archify-docs-review-evidence-code-analysis-419-3.md
---

# Code Analysis PR 419 validation

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/review-evidence/code-analysis-419.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use Code Analysis PR 419 validation: Changes verified.

## Changes verified

- Concurrent starts for one repository use separate default output directories. Both sessions can analyze their own diagram, and the delivered HTML remains unchanged.
- Python launcher selection skips unavailable or incompatible interpreters. Errors from a compatible interpreter still report extract/python-failed.
- Runtime packages survive production-only installation. The server defers analysis imports until dependencies are available.
- Python fixture tests generate their own isolated output. Server cleanup uses socket tracking instead of requiring Node 18.2's cleanup API.
- README commands use supported entry points. Local validator workspaces are excluded from the self-analysis fixture.

## Automated commands

From the repository root, on Windows with Node 24.19.0 and Python 3.11:

```sh
node --test archify/test/start.test.mjs archify/modules/code-analysis/test/python-launcher.test.mjs archify/modules/code-analysis/test/extract-py.test.mjs archify/modules/code-analysis/test/interactive.test.mjs
node --test --test-name-pattern="PEP 420" archify/modules/code-analysis/test/extract-py.test.mjs
node --test archify/modules/code-analysis/test/extract-self.test.mjs
```

The focused checks passed. Browser and focused runtime checks used the same runtime source as the revision above; the clean Linux run below used that exact committed revision.

A clean staged module was also checked with:

```sh
npm ci --omit=dev --ignore-scripts --no-audit --no-fund
node -e "Promise.all([import('ajv/dist/2020.js'),import('typescript'),import('./lib/analysis.mjs')]).then(()=>console.log('Production imports passed'))"
```

Result: production imports passed. A fresh archive without node_modules also loaded code-analysis serve --help successfully.

## Package and complete suite

Environment: clean Ubuntu checkout, Node 22.23.2, npm 10.9.8, Python 3, and unzip installed. Commands from the repository root:

```sh
bash scripts/build-zip.sh /tmp/archify-final-fresh.zip
cmp archify.zip /tmp/archify-final-fresh.zip
cd archify
npm ci --no-audit --no-fund
npm test
```

ZIP comparison passed. SHA-256: 4e50d4229c52cd6db5b2efecc095cc9e5762cd1d97b3abca04e7158e28fdc5d4.

Result on e2700b0fe5528d8a1639ce7eaa2ac7d80dd7fe5f: npm test exited 0; 1,060 tests, 1,032 passed, 0 failed, 28 skipped. Brand-mark, validator, release-identity, and golden-render checks also passed.

An earlier Windows full-suite run had 12 failures, including Unix tooling/mode assumptions and two issues subsequently corrected here (README length and scratch-directory contamination). The first Linux run passed 1,028 tests and failed four archive checks because unzip was absent; the run above includes unzip. These earlier runs are not claimed as passing evidence.
