---
title: "Troubleshooting Aperture: Troubleshooting Aperture (continued 3)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/troubleshooting.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Troubleshooting Aperture: Troubleshooting Aperture (continued 3)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-troubleshooting.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-troubleshooting-3.md
---

# Troubleshooting Aperture

> Source: https://tailscale.com/docs/aperture/troubleshooting.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Troubleshooting Aperture: Troubleshooting Aperture (continued 3).

## Troubleshooting Aperture (continued 3)

| Symptom                                                                                  | Likely cause                                                               |
| ---------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| [Refresh token failure][ar-refresh-token-failure]                                        | Authorization renewal needed or transient provider failure                 |

## Client connection issues

If your client cannot connect or you cannot find its requests in Aperture:

* Confirm the base URL in your client configuration matches your Aperture hostname. For most tools, the URL is http://<aperture-hostname> or http://<aperture-hostname>/v1.
* Confirm your client has a valid authentication entry. Most tools require a placeholder API key (such as -) even though Aperture injects the real credentials.
* Verify your device can reach Aperture by opening its hostname in a browser. If portal access is disabled for your account, ask an administrator to verify connectivity.
* If you [connect from outside your tailnet][docs-connect-outside-tailnet], confirm the Aperture CLI bridge or ts-unplug proxy is running and use http://localhost:<port-number> instead of http://<aperture-hostname>.

Retry the request and look for it on your [Sessions page][docs-chat-sessions]. Admins can also check the [Logs page][docs-admin-logs]. If the request appears, the connection works.

For client-specific settings, refer to [Set up LLM clients][docs-use-your-tools]. The [Aperture CLI][docs-cli] handles base URLs and authentication automatically.

## All sessions appear to come from the same user

If you use tag-based identities to authenticate user devices, all LLM sessions from those devices appear to come from the same user. Tailscale tags do not provide per-user identity. They are intended for service account or server device authentication, not individual user authentication. For example, you might use a tag identity for a fleet of PostgreSQL database servers. Refer to the [tags topic][docs-tags] for more information.

To resolve this issue, make sure that users connect to Aperture from devices associated with their individual Tailscale accounts. After switching to individual accounts, verify that new sessions on the admin dashboard's Logs page display distinct user names. For details on how Aperture resolves identity for tagged nodes, refer to the [tagged device identity topic][docs-aperture-tagged-identity].

## HTTPS connection issues

Use the URL scheme required by your client. Most Aperture clients use http://<aperture-hostname> over Tailscale's encrypted network. Claude Desktop requires the gateway's https:// URL and rejects HTTP. Check the client-specific setup instructions rather than changing every client to HTTP. The [Aperture CLI][docs-cli] configures the appropriate URL for supported clients.

If the hostname does not resolve, MagicDNS might be disabled. Refer to [cannot connect to Aperture using hostname][ar-cannot-connect-hostname].
