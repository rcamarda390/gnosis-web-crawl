---
title: "Troubleshooting Aperture"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/troubleshooting.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Troubleshooting Aperture."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-troubleshooting-2.md
---

# Troubleshooting Aperture

> Source: https://tailscale.com/docs/aperture/troubleshooting.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Troubleshooting Aperture.

Last validated Nov 10, 2026

Use the following sections to diagnose and resolve common issues with [Aperture by Tailscale][docs-aperture].

## Troubleshooting Aperture (continued 1)

| Symptom                                                                                  | Likely cause                                                               |
| ---------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| [Cannot connect using hostname][ar-cannot-connect-hostname]                              | MagicDNS disabled, wrong URL                                               |
| [HTTP 403 error][ar-http-403]                                                            | Aperture role grant missing after network access succeeds                  |
| [Requests blocked or changed by a guardrail][ar-guardrail-blocks]                        | A guardrail blocked or edited a request or response                        |
| [Device becomes unreachable][ar-device-unreachable]                                      | Key expiry                                                                 |
| [HTTP 429 errors][ar-http-429]                                                           | Quota misconfiguration                                                     |
| [Mullvad exit nodes][ar-mullvad-collision]                                               | Mullvad IP collision                                                       |
| [All sessions from same user][ar-same-user-sessions]                                     | Tag-based identity                                                         |
| [HTTPS connection issues][ar-https-issues]                                               | URL scheme or hostname does not match client requirements                  |
| [Client connection issues][ar-client-connection]                                         | Wrong base URL or missing auth                                             |

## Troubleshooting Aperture (continued 2)

| Symptom                                                                                  | Likely cause                                                               |
| ---------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| [HTTP 405 error][ar-http-405]                                                            | Double /v1 in base URL                                                   |
| [HTTP 404 on /v1/responses or /v1/messages][ar-http-404-compat]                      | Missing compatibility flag                                                 |
| [Web portal access issues][ar-portal-access]                                             | Portal access disabled or no chat-compatible model                         |
| [Connector validation errors][ar-connector-validation]                                   | Invalid connector ID, missing protocol, or authentication misconfiguration |
| [OAuth 2.0 authorization fails][ar-oauth-auth-fails]                                     | Expired flow, identity mismatch, or incorrect provider setup               |
| [HTTP connector returns unexpected errors][ar-http-connector-errors]                     | 502 for an unreachable upstream, or 405 for an unsupported method          |
| [HTTP connector returns 403 Forbidden][ar-http-connector-403]                            | Missing connectors grant for proxy access                                |
| [Tools from per-user OAuth connector do not appear][ar-oauth-tools-missing]              | Authorization or capability discovery incomplete                           |
| [Missing MCP tools or resources due to connector ID naming][ar-missing-mcp-connector-id] | Legacy connector ID contains _ or -                                    |
