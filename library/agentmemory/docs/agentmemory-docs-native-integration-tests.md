---
title: "Native integration tests"
category: docs
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/HEAD/docs/native-integration-tests.md
last_reviewed: 2026-11-25
verified_against: "agentmemory@5c9e2e6 (2026-11-18)"
task: "Use Native integration tests."
relates_to:
  - by-subject/agentmemory/docs/agentmemory-docs-native-integration-tests-2.md
---

# Native integration tests

> Source: https://github.com/rohitg00/agentmemory/blob/HEAD/docs/native-integration-tests.md · Verified against: agentmemory@5c9e2e6 (2026-11-18) · Last reviewed: 2026-11-25 · Task: Use Native integration tests.

Build and install the candidate before testing. Use fresh output directories and isolated host installations; do not run the fixtures against a personal daemon or host profile. The gates use synthetic content and local deterministic model responses. They do not need an external model key.

```bash
npm run build
npm run skills:gen
npm run docs:sync
npm run skills:check
npm test
npm pack --pack-destination /path/to/artifacts
npm pack ./packages/mcp --pack-destination /path/to/artifacts
npm install --prefix /path/to/isolated-runtime --no-package-lock \
  /path/to/artifacts/agentmemory-agentmemory-<version>.tgz \
  /path/to/artifacts/agentmemory-mcp-<version>.tgz
```

The root tarball must include integrations/hermes, integrations/openclaw and plugin/skills; the OpenClaw directory also contains its own 17 skills and supporting files. npm pack prepares those resources automatically. npm run plugin:pack:openclaw creates the standalone plugin archive for native installation. Python cache files must not be included. Install both tarballs together so the MCP shim resolves the candidate package rather than an older registry release. The pinned iii engine can be cached by the standard release gate.

## Skills and HTTP/MCP contracts

Use an installed skills CLI supporting the hermes-agent and openclaw targets. The gate invokes its actual copy installer into separate homes, checks every skill's supporting files, executes the REST skill's quick start with an isolated port, and exercises the installed MCP shim.

```bash
npm run test:skills:packaged -- \
  --package-root /path/to/isolated-runtime/node_modules/@agentmemory/agentmemory \
  --mcp-cli /path/to/isolated-runtime/node_modules/@agentmemory/mcp/bin.mjs \
  --skills-cli /path/to/skills/bin/cli.mjs \
  --engine /path/to/iii \
  --out /tmp/agentmemory-skills-gate
```

The wire checks cover generated-secret authentication, advertised tool arguments, durable save/recall, agent and project filtering, actual deletion counts, and session pagination through REST, daemon MCP and stdio MCP. They compare returned IDs and cursor pages, not just successful exit codes.

## Hermes

Use a real Hermes checkout with its Python dependencies installed. Run once for each supported host version:

```bash
python3 test/hermes-native-e2e.py \
  --package /path/to/isolated-runtime/node_modules/@agentmemory/agentmemory \
  --host /path/to/hermes-agent \
  --python /path/to/hermes-venv/bin/python \
  --engine /path/to/iii \
  --out /tmp/agentmemory-hermes-gate
```

The harness runs the packaged connect hermes command with dry-run and repeat-install checks, loads its installed provider through Hermes, invokes native memory tools and lifecycle dispatch, runs its actual CLI against a deterministic model, and verifies full recalled content in model requests and captured records in the daemon. It also checks skills and the optional --with-mcp connection, missing and incorrect credentials, rotation and endpoint changes, session switching, compression, replacement and restart. Gateway tests isolate two authors within one session and reject anonymous writes. Use --python-path if the host needs an additional isolated dependency directory.

Replacement requires the host's authoritative previous-content notification and the provider's owned ID. Older hosts without that notification must report the limitation and retain the old record. The gate measures this using the native memory tool's actual result rather than inventing metadata.
