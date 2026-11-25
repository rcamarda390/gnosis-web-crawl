---
title: "Sign in and verify: 7. Verify an approval change"
category: edge
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/edge/sign-in-and-verify.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Sign in and verify: 7. Verify an approval change."
relates_to:
  - by-subject/bifrost/edge/bifrost-edge-sign-in-and-verify.md
---

# Sign in and verify

> Source: https://docs.getbifrost.ai/edge/sign-in-and-verify.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Sign in and verify: 7. Verify an approval change.

## 7. Verify an approval change

If the test application or one of its MCP servers appears under Edge Control → Approvals, set the intended approval status. Wait for the next agent poll, then confirm the device enforces the new state.

Pending behavior depends on Allow pending apps and MCP servers in Edge Settings. A pending item works when that setting is enabled and is blocked when it is disabled.

## Edge verification

Verification is complete when the computer has restarted after the CA trust change, Diagnostics is healthy, the device is online, a supported request appears in Bifrost, and the intended policy is applied. If any checkpoint fails, use [Troubleshooting Edge setup](by-subject/bifrost/edge/bifrost-edge-troubleshooting.md).
