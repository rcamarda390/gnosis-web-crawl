---
title: "Troubleshoot Edge setup: Certificates and TLS"
category: edge
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/edge/troubleshooting.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Troubleshoot Edge setup: Certificates and TLS."
relates_to:
  - by-subject/bifrost/edge/bifrost-edge-troubleshooting.md
---

# Troubleshoot Edge setup

> Source: https://docs.getbifrost.ai/edge/troubleshooting.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Troubleshoot Edge setup: Certificates and TLS.

## Certificates and TLS

> [accordion] The certificate exists but traffic is passing through
>
> In Diagnostics, distinguish between these states:
>
> * Not added to the trust store: use Approve certificate when offered, or correct the MDM certificate deployment.
> * Installed but not trusted: on macOS, approve the administrator prompt or deploy the active CA as a device-scoped com.apple.security.root profile.
> * Trusted but remote signing is unavailable: confirm the signed-in device can reach the Bifrost management server, then refresh certificate status.
>
> Verify that the certificate fingerprint on the device or MDM profile matches the active SHA-256 fingerprint in Edge Settings. After correcting certificate trust, restart the computer before testing traffic.

> [accordion] An application reports TLS errors after the CA is trusted
>
> Confirm that the computer was restarted after the active CA was first trusted or last replaced. A full computer restart is required for CA certificate changes to take effect. After the restart, open the application and test again.

> [accordion] A macOS MDM deployment keeps requesting certificate approval
>
> Confirm that the certificate was deployed as a device-scoped trusted-root payload with type com.apple.security.root. A user-scoped profile or a generic PKCS#1/PEM payload installs the certificate without the machine-wide root trust Edge requires.
>
> Also compare the deployed fingerprint with the active Edge CA. Replacing the CA requires an updated profile. After the active certificate is trusted, restart the computer before testing traffic.

## Traffic capture and policy

> [accordion] The tray is connected but no traffic is captured
>
> Check Diagnostics for the first failing condition:
>
> * Interception is switched off globally, locally, or by a scoped policy.
> * No domains were received in configuration.
> * The configured domains do not resolve on the device.
> * The domains resolve but Edge could not install network routes.
> * The active certificate is not ready.
> * The test application or hostname is not in the supported/configured coverage.
>
> For DNS failures, restore network name resolution and let Edge retry. If routes remain at zero, restart the Edge service and collect the support logs if the failure continues.

> [accordion] An app or MCP server is blocked before review
>
> Check Allow pending apps and MCP servers in Edge Settings. When it is disabled, pending items are blocked until an administrator approves them. Also check for a global, user, or team-scoped denied decision.

> [accordion] A policy change has not taken effect
>
> Wait for the next agent poll and confirm the configuration check in Diagnostics has a recent fetch time. User-scoped decisions override team and global decisions; inspect the applicable scoped overrides when the result differs from the global setting.

## Gateway and service

> [accordion] The Bifrost gateway is unreachable
>
> Confirm the device can reach the configured HTTPS origin through the company firewall or proxy. Diagnostics shows the exact gateway URL and the most recent probe error.

> [accordion] The background service is not responding
>
> Reinstall Edge if Diagnostics reports that the service is not running with system privileges. Those privileges are required to create the network device and manage the system trust store.
>
> Diagnostics remains available when the background service is down and can still export the local logs for support.

## What to include in a support request

Include:

* Operating system, architecture, and Edge version
* The failing Diagnostics check and its detail
* The approximate time of the test request
* Whether installation was direct or MDM-managed
* The support log archive downloaded from Diagnostics

The Diagnostics snapshot excludes access tokens, refresh tokens, virtual-key values, and CA private keys.
