---
title: "Security Model"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/security-model.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Security Model."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-security-model-2.md
---

# Security Model

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/security-model.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Security Model.

Headroom is a local MITM proxy. It sits between your coding agents and your LLM
providers, and it inspects, rewrites, caches, and re-forwards the traffic that passes
through it. That is the product, and it has direct consequences for where your data
goes and what it is protected by.

This page documents those consequences: what is written to disk, with what permissions
and retention, what leaves the host, and what the local control surfaces do and do not
allow. It is intended to be sufficient for a security review without reading the source.

For reporting a vulnerability, see [SECURITY.md](https://github.com/headroomlabs-ai/headroom/blob/main/SECURITY.md).

## Trust model in one paragraph

Headroom runs as a local process under your own user account, and it trusts that
account. It sees your full agent traffic in plaintext, and it holds whatever provider
credentials you give it. Its local HTTP surfaces are restricted to loopback, which
protects you from remote and cross-origin attackers but not from other processes
running as you on the same machine. Headroom is not designed for multi-tenant hosts,
and it should not be treated as an isolation boundary between users.

## Data in flight

The proxy terminates the connection from your agent, decompresses and parses the
request body, applies its transforms, and re-issues the request upstream using your
credentials. There is no mode in which it forwards traffic it cannot read — inspection
is what makes compression possible.

In practice this means the proxy process sees, in plaintext: system prompts, full
conversation history, source code sent as context, tool call arguments and results,
retrieved chunks, and anything else your agent transmits.

Transport to the provider remains TLS. See
Governed knobs for the one setting that relaxes certificate
validation. The trust store itself is configurable: SSL_CERT_FILE and
REQUESTS_CA_BUNDLE have replacement semantics — set either and only those CAs are
trusted — while NODE_EXTRA_CA_CERTS is additive, loading extra roots on top of the
system store, matching Node.js. First match wins in that order.

## The upstream is partly client-selectable

"Upstream" is not purely operator-configured. The OpenAI-compatible handlers accept an
x-headroom-base-url request header, so a client on the proxy port can choose the
destination of a single request. That is deliberate — it is how BYOK gateways (LiteLLM,
Azure, self-hosted vLLM) reach the dedicated handlers instead of generic passthrough —
and two separate guards bound it.

Where it may point. A client-supplied base URL is resolved and rejected if it lands
on a private, loopback, link-local, or otherwise non-public address: the confused-deputy
case where the proxy is used to reach cloud metadata (169.254.169.254) or RFC1918
hosts the caller cannot reach directly. NAT64-embedded IPv4 is unwrapped before the
check, so it cannot be smuggled through an IPv6 literal. Every route that reads the
header rejects such a request with HTTP 400 (Rejected unsafe upstream base URL)
and logs a warning, before contacting any upstream: the OpenAI Chat Completions and
Responses handlers (with their unprefixed and Codex/ChatGPT-backend aliases), Anthropic
Messages and token counting, the native Gemini routes, model listing, embeddings,
moderations, audio, and the generic passthrough. The request is never sent to the
configured upstream instead, since it carries a prompt and an Authorization meant for
the gateway the client named. HEADROOM_ALLOWED_BASE_URLS (comma-separated hosts or URLs)
re-permits specific internal endpoints as an explicit operator choice: a bare host
permits every safe scheme and port on that host, a full URL permits only its exact
normalized origin. DNS resolution is bounded by HEADROOM_UPSTREAM_RESOLVE_TIMEOUT_S
(3 seconds by default).
