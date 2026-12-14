---
title: "Create a relay: Network"
category: relays
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/relays/configuration.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Create a relay: Network."
relates_to:
  - by-subject/bifrost/relays/bifrost-relays-configuration.md
  - by-subject/bifrost/relays/bifrost-relays-configuration-3.md
  - by-subject/bifrost/relays/bifrost-relays-configuration-5.md
---

# Create a relay

> Source: https://docs.getbifrost.ai/relays/configuration.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Create a relay: Network.

## Network

The Network tab controls the connection from Bifrost to the API.

The Network tab with timeouts, connection limit and TLS settings

| Setting | Field | Default | What it does |
| - | - | - | - |
| Timeout (seconds) | network.timeout_seconds | 60 | How long a normal call may take from start to finish. For a [streamed](by-subject/bifrost/relays/bifrost-relays-routes.md) call, how long the API may take to start replying. |
| Stream Idle Timeout (seconds) | network.stream_idle_timeout_in_seconds | 60 | A stream is closed if no data arrives for this long. |
| Max Connections per Host | network.max_conns_per_host | 5000 | Most connections Bifrost keeps open to the API at once. |
| Insecure Skip Verify | network.insecure_skip_verify | off | Skip checking the API's TLS certificate. Use only for self-signed certificates in development. |
| CA Certificate (PEM) | network.ca_cert_pem | none | An extra certificate authority to trust, for APIs behind a private CA. |

In config.json, this gives a slow API 30 seconds per call, lets its streams stay quiet for 2 minutes, and caps it at 1,000 open connections:

```json theme={null}
{
  "network": {
    "timeout_seconds": 30,
    "stream_idle_timeout_in_seconds": 120,
    "max_conns_per_host": 1000
  }
}
```

A normal (not streamed) reply has no size limit of its own, as an LLM provider's reply has none, but Bifrost holds it whole while it reads it. For large replies such as files or audio, make the route [stream](by-subject/bifrost/relays/bifrost-relays-routes.md).

## Network (cont. 1)

A timeout error names the setting that fired and its value, for example *the upstream did not answer within 30 seconds; raise timeout\_seconds in relay "web-search"'s network settings*. A timeout well short of the relay's timeout comes from a fixed connection limit, such as the 10-second TLS handshake, which no setting raises: it reads *connecting to the upstream timed out after N seconds*, so check the network path to the API and its TLS. A Go SDK caller whose own context deadline runs out before the relay's timeout sees *the request's own deadline passed after N seconds*, and one that set its own stream idle timeout sees that value named as its own, with no relay setting to raise.

## Proxy

The Proxy tab sends this relay's traffic through a forward proxy.

The Proxy tab with an HTTP proxy configured

| Proxy Type | proxy_config.type | What it does |
| - | - | - |
| *(not set)* | omit proxy_config | Use the global proxy if one is set for inference, otherwise connect directly. |
| None (direct) | none | Always connect directly, even when a global proxy is set. |
| HTTP | http | Use the HTTP proxy at Proxy URL. |
| SOCKS5 | socks5 | Use the SOCKS5 proxy at Proxy URL. |
| Environment | environment | Use the HTTP_PROXY / HTTPS_PROXY variables of the Bifrost process. |

Username, Password and CA Certificate (PEM) are optional. The CA certificate is for proxies that inspect TLS traffic.

In config.json, this sends the relay's traffic through an HTTP proxy inside your network:

```json theme={null}
{
  "proxy_config": {
    "type": "http",
    "url": "http://egress-proxy.internal:3128"
  }
}
```

When the global proxy changes, every relay that inherits it picks up the change.
