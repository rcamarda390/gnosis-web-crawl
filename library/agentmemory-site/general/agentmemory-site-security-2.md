---
title: "The security model, in plain language: Supply chain"
category: general
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/security
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use The security model, in plain language: Supply chain."
relates_to:
  - by-subject/agentmemory-site/general/agentmemory-site-security.md
---

# The security model, in plain language

> Source: https://www.agent-memory.dev/security · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use The security model, in plain language: Supply chain.

## [Supply chain](https://www.agent-memory.dev/security\#supply-chain)

- The iii engine is pinned to one version (0.25.1) and runs workers under Worker Compose; registry workers state@0.22.22 and http@0.22.8 provide state and REST. The installer checks the downloaded archive against a SHA-256 recorded in the package before it extracts it.
- The engine starts with update checks off and its anonymous usage telemetry off (III_TELEMETRY_ENABLED=false), unless you set that variable yourself.
- Every pull request and push to main runs the [release gate](https://github.com/rohitg00/agentmemory/blob/main/scripts/release-gate/run.mjs) on Ubuntu and macOS ( [workflow](https://github.com/rohitg00/agentmemory/blob/main/.github/workflows/release-gate.yml)): CI packs the npm tarball, installs it into an empty directory and checks capture, MCP, crash recovery and export round trips against the installed artifact.

## [What is not done](https://www.agent-memory.dev/security\#what-is-not-done)

- Stored memory is not encrypted at rest. File permissions on your account are what protect it.
- iii 0.25 retires the bundled engine console. AgentMemory serves its viewer on port 3113; it does not start a console on port 3114.
- Binding to anything other than 127.0.0.1 makes the API reachable from your network. Auth stays on, but only do it on networks you trust.

## [Report a vulnerability](https://www.agent-memory.dev/security\#report-a-vulnerability)

Please report privately through [GitHub security advisories](https://github.com/rohitg00/agentmemory/security/advisories/new) rather than a public issue.
