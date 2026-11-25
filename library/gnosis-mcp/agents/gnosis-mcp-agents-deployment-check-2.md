---
title: "Deployment Check: 5. The SessionStart hook agrees with reality"
category: agents
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/agents/deployment-check.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Deployment Check: 5. The SessionStart hook agrees with reality."
relates_to:
  - by-subject/gnosis-mcp/agents/gnosis-mcp-agents-deployment-check.md
---

# Deployment Check

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/agents/deployment-check.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Deployment Check: 5. The SessionStart hook agrees with reality.

## 5. The SessionStart hook agrees with reality

hooks/hooks.json runs
gnosis-mcp check 2>/dev/null || echo '…GNOSIS_MCP_DATABASE_URL…'.

- Run gnosis-mcp check and capture its exit code — 0 means backend
  and schema are good, 1 means unreachable or uninitialized.
- Run it in the environment the *client* has, not the container's. A hook
  inherits the editor's shell, so a healthy server plus a client with no
  GNOSIS_MCP_DATABASE_URL (or DATABASE_URL) is a real, reportable
  failure.
- Confirm gnosis-mcp resolves on that PATH, and that the remediation
  string names variables the server really reads — GNOSIS_MCP_DATABASE_URL
  with a DATABASE_URL fallback.
- If the hook is absent but the deployment expects startup checks, report
  the gap rather than assuming it was removed on purpose.

## 6. Where the docs and the service disagree

Verify rather than trust. Known examples worth confirming on the target
version: docs/rest-api.md documents GNOSIS_MCP_PUBLIC_PATHS, but only
/health is treated as public unless the service proves otherwise — probe
without a token instead of believing either side; and the /health payload
carries a search_stats object the doc's sample omits. Report each
mismatch as doc says X, service does Y, evidence: <command + output>.

## Done, and what to return when you can't check something

Done when every check above is reported as pass, fail, or
skipped, each with the exact command and the observed output that
justifies it. A check is never "pass" without an observed response.

- Service unreachable at all — report the probe command, the connection
  error, and stop. Do not infer health from a config file.
- A tool is missing (curl, docker, systemctl, the gnosis-mcp
  binary) — mark those checks skipped, name the missing tool, and never
  report them as passing.
- Needs a restart or an env change to settle — the fix is the finding:
  report it as fail with the one-line remediation for the user.
- Unverifiable from here (private network, no credentials) — say so and
  name what access would be needed.

## Rules

- Read-only. No config edits, no restarts, no docker compose up, no
  setting env vars. Report the fix and let the user apply it.
- Never print the API key. Reference it as $GNOSIS_MCP_API_KEY.
- Don't run a crawl, ingest, or embed backfill to "verify" the
  deployment — that's corpus-sync's lane and it changes state.
- Quote raw evidence — status codes and response bodies, not
  paraphrases.
