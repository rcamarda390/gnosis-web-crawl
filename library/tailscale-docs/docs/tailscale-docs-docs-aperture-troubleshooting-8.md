---
title: "Troubleshooting Aperture: HTTP connector returns unexpected errors (cont. 1)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/troubleshooting.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Troubleshooting Aperture: HTTP connector returns unexpected errors (cont. 1)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-troubleshooting.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-troubleshooting-7.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-troubleshooting-9.md
---

# Troubleshooting Aperture

> Source: https://tailscale.com/docs/aperture/troubleshooting.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Troubleshooting Aperture: HTTP connector returns unexpected errors (cont. 1).

## HTTP connector returns unexpected errors (cont. 1)

| Response                            | Cause                                                                                                                                                                                                                                                                         |
| ----------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 502 Bad Gateway                     | Aperture could not complete the upstream request. The upstream is unreachable or timed out, or it responded with a redirect, which Aperture blocks. Aperture also returns this error if it cannot get credentials, such as for a per-user OAuth caller who has not connected. |
| 502 Bad Gateway (malformed request) | Aperture could not build the request to the upstream server. Check that the connector's url is a valid URL.                                                                                                                                                                 |
| 400 Bad Request                     | The request path contains a traversal sequence, such as ...                                                                                                                                                                                                                 |
| 405 Method Not Allowed              | Aperture does not accept the HTTP method. Aperture accepts only GET, HEAD, POST, PUT, PATCH, DELETE, and OPTIONS.                                                                                                                                               |

## HTTP connector returns unexpected errors (cont. 2)

| Response                            | Cause                                                                                                                                                                                                                                                                         |
| ----------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 404 Not Found                       | The connector ID in the path does not match a verified or custom connector, or the caller has no grant on the connector. Built-in connectors and the aperture system connector have no proxy path.                                                                          |

For a 502 error, check that the connector's url is correct and that the upstream server is running.

For security, Aperture removes the Authorization and Cookie headers from requests and the Set-Cookie header from responses. If the upstream server requires authentication, configure it in the connector's auth block. Do not send credentials in headers.

Aperture limits HTTP connector responses to 50 MB. It cuts off a larger response and does not return an error.
