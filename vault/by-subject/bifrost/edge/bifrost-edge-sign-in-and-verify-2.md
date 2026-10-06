---
title: "Sign in and verify: 5. Confirm the device in Bifrost"
category: edge
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/edge/sign-in-and-verify.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Sign in and verify: 5. Confirm the device in Bifrost."
relates_to: ["bifrost-edge-sign-in-and-verify"]
---

# Sign in and verify

> Source: https://docs.getbifrost.ai/edge/sign-in-and-verify.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Sign in and verify: 5. Confirm the device in Bifrost.

## 5. Confirm the device in Bifrost

Go to **Edge Control → Devices**. Find the pilot device and confirm:

* The owner matches the signed-in user.
* The hostname, platform, architecture, and agent version are correct.
* The device is online.
* The expected installed AI applications and MCP servers appear after inventory sync.

<Frame>
  <img src="https://mintcdn.com/bifrost/60LFLR_6YbjQbw-C/media/edge/edge-devices-view.png?fit=max&auto=format&n=60LFLR_6YbjQbw-C&q=85&s=a1b30819ece77e422aaca7554b7eb8a5" alt="Edge Devices page showing enrolled devices" width="3758" height="2640" data-path="media/edge/edge-devices-view.png" />
</Frame>

## 6. Send a test request

1. After the computer restarts, open the test AI application.
2. Use an application listed in [Supported applications](/edge/supported-applications).
3. Send a small test request.
4. Confirm the request is visible in Bifrost logs with the intended user or virtual key.
5. Confirm the request receives the access-profile, budget, rate-limit, and guardrail behavior expected for that identity.

<Note>
  Only configured and supported AI domains are intercepted. Unrelated device traffic is not routed through Edge.
</Note>

## 7. Verify an approval change

If the test application or one of its MCP servers appears under **Edge Control → Approvals**, set the intended approval status. Wait for the next agent poll, then confirm the device enforces the new state.

Pending behavior depends on **Allow pending apps and MCP servers** in Edge Settings. A pending item works when that setting is enabled and is blocked when it is disabled.

## Edge verification

Verification is complete when the computer has restarted after the CA trust change, Diagnostics is healthy, the device is online, a supported request appears in Bifrost, and the intended policy is applied. If any checkpoint fails, use [Troubleshooting Edge setup](/edge/troubleshooting).

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
