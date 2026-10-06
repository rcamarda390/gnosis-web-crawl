---
title: "Install Edge directly: 4. Sign in and establish certificate trust"
category: edge
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/edge/install-direct.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Install Edge directly: 4. Sign in and establish certificate trust."
relates_to: ["bifrost-edge-install-direct"]
---

# Install Edge directly

> Source: https://docs.getbifrost.ai/edge/install-direct.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Install Edge directly: 4. Sign in and establish certificate trust.

## 4. Sign in and establish certificate trust

Open the Edge tray or menu-bar icon and select **Sign in**.

* With an IdP, Edge opens the Bifrost sign-in flow in the default browser and returns the completed session to the local agent.
* Without an IdP, the tray can offer **Use Virtual Key** when virtual-key sign-in is enabled in Edge Settings.

Certificate behavior differs by platform:

| Platform | Direct-install behavior |
| - | - |
| macOS | After the CA is received, the tray asks for consent and then opens the macOS administrator authorization prompt. Until approved, Edge passes traffic through without inspecting it. |
| Windows | The elevated agent installs the CA into the Windows Root certificate store. No separate user action is required. |
| Linux | The agent installs the CA into the system trust anchors. It also uses `certutil` for browser NSS databases; install `libnss3-tools` on Debian/Ubuntu or `nss-tools` on RHEL/Fedora if it is not present. |

<Warning>
  After the active CA is installed and trusted, restart the computer before testing Edge. A full computer restart is required for the CA certificate change to take effect. Repeat this step whenever the active CA is replaced.
</Warning>

Continue to [Sign in and verify](/edge/sign-in-and-verify).

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
