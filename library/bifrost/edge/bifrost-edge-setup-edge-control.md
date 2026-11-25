---
title: "Configure Edge"
category: edge
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/edge/setup-edge-control.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Configure Edge."
relates_to:
---

# Configure Edge

> Source: https://docs.getbifrost.ai/edge/setup-edge-control.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configure Edge.

> Create the Edge certificate and review the fleet settings before installing the agent.

Configure the fleet before installing the first device. Complete [Prepare identity and access](by-subject/bifrost/edge/bifrost-edge-setup-bifrost.md) first, then in the Bifrost dashboard go to Edge Control → Edge Settings.

Bifrost Edge Settings page

## 1. Set up the certificate authority

Edge needs an organization certificate authority (CA) that each device trusts so it can route AI traffic from supported applications through Bifrost.

> [tab] Generate a CA
>
> 1. In Certificate Authority, select Generate CA.
> 2. Generate the certificate.
> 3. Store the displayed private key securely. It is shown only in the generation result.

> [tab] Upload a CA
>
> 1. In Certificate Authority, select Upload CA.
> 2. Paste the PEM-encoded certificate and its matching PEM-encoded private key.
> 3. Save the CA.

Confirm that the CA shows Active and record its SHA-256 fingerprint. Use the fingerprint to confirm that a device or MDM profile contains the active certificate.

> [!WARNING]
>
> Replacing the CA changes the certificate every device must trust. macOS MDM deployments need an updated trusted-root profile, and every affected computer must be restarted after it trusts the replacement.

## 2. Review first-rollout settings

| Setting | What to decide before rollout |
| - | - |
| Agent sync poll interval | How frequently agents check for configuration changes. The default is 60 seconds and the minimum is 5 seconds. |
| Allow pending apps and MCP servers | When enabled, newly discovered pending items continue to work. When disabled, they are blocked until approved. |
| App routing modes | Whether supported apps use managed gateway routing or, where offered, subscription passthrough. |
| Edge traffic interception | Confirm that the global state is Interception Active before testing. Scoped user or team decisions can still override the global state. |

Save any changes before continuing.

## 3. Download the CA for MDM

If you are deploying to macOS with MDM, select Download .crt from the active certificate view. You will use that exact certificate in the device-scoped trusted-root profile.

Direct installations do not require a separate download. The agent receives the certificate from Bifrost after sign-in.

## Choose the installation path

* [Install Edge directly](by-subject/bifrost/edge/bifrost-edge-install-direct.md)
* [Deploy Edge with MDM](by-subject/bifrost/edge/bifrost-edge-install-mdm.md)
