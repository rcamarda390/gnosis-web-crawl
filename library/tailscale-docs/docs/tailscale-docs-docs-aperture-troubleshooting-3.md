---
title: "Troubleshooting Aperture: Cannot connect to Aperture using hostname"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/troubleshooting.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Troubleshooting Aperture: Cannot connect to Aperture using hostname."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-troubleshooting.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-troubleshooting-2.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-troubleshooting-4.md
---

# Troubleshooting Aperture

> Source: https://tailscale.com/docs/aperture/troubleshooting.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Troubleshooting Aperture: Cannot connect to Aperture using hostname.

## Cannot connect to Aperture using hostname

If you cannot connect to Aperture using its short hostname (for example, http://<aperture-hostname>), [MagicDNS][docs-magicdns] might be disabled in your tailnet. Aperture relies on MagicDNS to resolve its hostname. When MagicDNS is off, the hostname does not resolve, and connection attempts fail.

Do not use tailscale ping to diagnose this issue. tailscale ping succeeds even when MagicDNS is disabled because it routes traffic through DERP relay using the Tailscale IP address directly. Instead, run tailscale dns status to verify that MagicDNS is active, or check the [DNS](https://console.tailscale.com/admin/dns) settings page of the Tailscale admin console.

You can also run nslookup <hostname>.<tailnet>.ts.net to test resolution directly. Replace <hostname> with your Aperture hostname. The default is ai, but you might use a custom name. If the generated client configurations show a placeholder URL such as http://your-aperture-host, MagicDNS is likely not enabled.

To resolve this issue, enable MagicDNS in the Tailscale admin console under [DNS](https://console.tailscale.com/admin/dns) settings. Refer to the [MagicDNS topic][docs-magicdns] for setup instructions. Alternatively, bypass hostname resolution by using the Tailscale IP address directly (for example, http://<tailscale-ip>/ instead of http://<aperture-hostname>/). You can find the Aperture device's IP address on the [Machines](https://console.tailscale.com/admin/machines) page of the admin console.

## HTTP 403 access denied error

If Aperture responds with HTTP 403 and access denied: no role granted, Aperture received the request but found no grant that assigns the caller a role. Two independent access layers control the request:

* Tailnet access control rule: A rule in the tailnet policy file permits a network connection to the Aperture device. Without this rule, the request does not reach Aperture and cannot cause this error.
* Aperture grant: A grant in the [Aperture configuration][docs-aperture-configuration] assigns the caller a role of user or admin. If network access works, a missing grant or a grant without a role can cause the 403 response.

If a user has a role but lacks access to the requested model, Aperture returns HTTP 404. For a [model alias][docs-model-aliases], check access to its destination, not the alias name.

To find which layer fails, do the following:

1. Use the [Preview rules](https://console.tailscale.com/admin/acls/preview) in the Tailscale admin console to confirm that the device can reach the Aperture gateway. If it cannot, fix tailnet access first.
2. If the request reaches Aperture and returns this 403, check that a grant with a matching src assigns the caller a role.

In the Aperture configuration, a grant's src can be a user login, a group, a single tag, or *. Grants in the tailnet policy file that use the tailscale.com/cap/aperture capability also apply. These grants can use any tailnet src selector.

A single-tag src, such as tag:api, matches every device with that tag, including a device with both tag:api and tag:prod. To match only a device with a specific set of tags, use the composite tag identity. This identity is the device's tags in alphabetical order, joined with commas, such as tag:api,tag:prod.

## HTTP 403 access denied error (cont. 1)

For more information, refer to [grant access to models][docs-grant-model-access], [set up admin access][docs-set-up-admin-access], and [tagged device identity][docs-aperture-tagged-identity]. For intermittent 403 errors while you use a VPN, refer to [intermittent failures with Mullvad exit nodes][ar-mullvad-collision]. If the 403 message is request blocked by guardrail or response blocked by guardrail, a guardrail blocked the request. Refer to [requests blocked or changed by a guardrail][ar-guardrail-blocks].
