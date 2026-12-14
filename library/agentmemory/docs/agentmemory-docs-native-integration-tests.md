---
title: "Native integration tests"
category: docs
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/v0.9.36/docs/native-integration-tests.md
last_reviewed: 2026-12-14
verified_against: "agentmemory@d82d75d (2026-12-13)"
task: "Use Native integration tests."
relates_to:
  - by-subject/agentmemory/docs/agentmemory-docs-native-integration-tests-2.md
---

# Native integration tests

> Source: https://github.com/rohitg00/agentmemory/blob/v0.9.36/docs/native-integration-tests.md · Verified against: agentmemory@d82d75d (2026-12-13) · Last reviewed: 2026-12-14 · Task: Use Native integration tests.

Build and install the candidate from the repository root after [installing dependencies](https://github.com/rohitg00/agentmemory/blob/v0.9.36/CONTRIBUTING.md#before-you-open-a-pr). Use fresh output directories and isolated host installations. Keep personal daemons and profiles out of the fixtures. Only the optional live conversations require an external model account.

```bash
npm run build
npm run skills:check
npm run docs:check
npm test
candidate="$(mktemp -d)"
version="$(node -p 'require("./package.json").version')"
npm pack --pack-destination "$candidate"
npm pack ./packages/mcp --pack-destination "$candidate"
npm install --prefix "$candidate/runtime" --no-package-lock --legacy-peer-deps \
  "$candidate/agentmemory-agentmemory-$version.tgz" \
  "$candidate/agentmemory-mcp-$version.tgz"
packages="$candidate/runtime/node_modules/@agentmemory"
```

Keep this terminal open for the following commands. Replace the paths to external tools with your local paths. The root tarball includes integrations/hermes, integrations/openclaw and plugin/skills. npm pack prepares the bundled OpenClaw skills and supporting files. npm run plugin:pack:openclaw creates the standalone plugin archive for native installation. Check for stray Python cache files. Install both tarballs together so the MCP shim resolves the candidate package. The standard release gate can cache the pinned iii engine.

## Skills and HTTP/MCP contracts

Use an installed skills CLI supporting the hermes-agent and openclaw targets. The gate invokes its actual copy installer into separate homes, checks every skill's supporting files, executes the REST skill's quick start with an isolated port, and exercises the installed MCP shim.

```bash
npm run test:skills:packaged -- \
  --package-root "$packages/agentmemory" \
  --mcp-cli "$packages/mcp/bin.mjs" \
  --skills-cli /path/to/skills/bin/cli.mjs \
  --engine /path/to/iii \
  --out "$candidate/skills-gate"
```

The wire checks cover generated-secret authentication, advertised tool arguments, durable save/recall, agent and project filtering, actual deletion counts, and session pagination through REST, daemon MCP and stdio MCP. They compare returned IDs and cursor pages, not just successful exit codes.

Test the workspace connection separately using node --import tsx eval/runner/workspace-mcp.ts from a built checkout. It exercises authenticated HTTP and stdio tools with disposable credentials. A successful personal tool call does not verify team permissions.

## Hermes

Use a real Hermes checkout with its Python dependencies installed. Run once for each supported host version:

```bash
python3 test/hermes-native-e2e.py \
  --package "$packages/agentmemory" \
  --host /path/to/hermes-agent \
  --python /path/to/hermes-venv/bin/python \
  --engine /path/to/iii \
  --out "$candidate/hermes-gate"
```

The harness runs the packaged connect hermes command with dry-run and repeat-install checks, loads its installed provider through Hermes, invokes native memory tools and lifecycle dispatch, runs its actual CLI against a deterministic model, and verifies full recalled content in model requests and captured records in the daemon. It also checks skills and the optional --with-mcp connection, missing and incorrect credentials, rotation and endpoint changes, session switching, compression, replacement and restart. Gateway tests isolate two authors within one session and reject anonymous writes. Use --python-path if the host needs an additional isolated dependency directory.

Replacement requires the host's authoritative previous-content notification and the provider's owned ID. Older hosts without that notification must report the limitation and retain the old record. The gate measures this using the native memory tool's actual result rather than inventing metadata.
