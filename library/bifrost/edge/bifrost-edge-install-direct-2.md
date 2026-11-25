---
title: "Install Edge directly: 4. Sign in and establish certificate trust"
category: edge
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/edge/install-direct.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Install Edge directly: 4. Sign in and establish certificate trust."
relates_to:
  - by-subject/bifrost/edge/bifrost-edge-install-direct.md
---

# Install Edge directly

> Source: https://docs.getbifrost.ai/edge/install-direct.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Install Edge directly: 4. Sign in and establish certificate trust.

## 4. Sign in and establish certificate trust

Open the Edge tray or menu-bar icon and select Sign in. Edge opens the Bifrost SSO flow in the default browser and returns the completed session to the local agent.

Certificate behavior differs by platform:

| Platform | Direct-install behavior |
| - | - |
| macOS | After the CA is received, the tray asks for consent and then opens the macOS administrator authorization prompt. Until approved, Edge passes traffic through without inspecting it. |
| Windows | The elevated agent installs the CA into the Windows Root certificate store. No separate user action is required. |
| Linux | The agent installs the CA into the system trust anchors. It also uses certutil for browser NSS databases; install libnss3-tools on Debian/Ubuntu or nss-tools on RHEL/Fedora if it is not present. |

> [!WARNING]
>
> After the active CA is installed and trusted, restart the computer before testing Edge. A full computer restart is required for the CA certificate change to take effect. Repeat this step whenever the active CA is replaced.

Continue to [Sign in and verify](by-subject/bifrost/edge/bifrost-edge-sign-in-and-verify.md).
