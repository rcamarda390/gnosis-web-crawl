---
title: "Deploy Edge with MDM: Linux with fleet-management tooling"
category: edge
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/edge/install-mdm.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Deploy Edge with MDM: Linux with fleet-management tooling."
relates_to:
  - by-subject/bifrost/edge/bifrost-edge-install-mdm.md
---

# Deploy Edge with MDM

> Source: https://docs.getbifrost.ai/edge/install-mdm.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Deploy Edge with MDM: Linux with fleet-management tooling.

## Linux with fleet-management tooling

Deploy the .deb package to Debian/Ubuntu devices or the .rpm package to RHEL/Fedora devices, using the package that matches the device architecture. In the same policy or play, write config.json to /etc/bifrost-edge/config.json with mode 0644.

No separate CA profile is required on Linux. The agent installs the CA into the system trust store. For browser interception, ensure certutil is available through libnss3-tools on Debian/Ubuntu or nss-tools on RHEL/Fedora.

## Restart computers after CA trust

After the active CA is delivered and trusted, restart each computer before testing Edge traffic. A full computer restart is required for the CA certificate change to take effect. Repeat the restart whenever the active CA is replaced.

On macOS, restart after the trusted-root profile and Edge package are installed. On Windows and Linux, restart after the agent has received and installed the active CA.

## Rollout order

The package and managed config.json can arrive in either order; the agent watches for the file. On macOS, deploy the trusted-root profile before testing interception so users are not left with an authorization request they cannot approve.

Start with a small pilot group. Continue to [Sign in and verify](by-subject/bifrost/edge/bifrost-edge-sign-in-and-verify.md) before expanding the assignment.
