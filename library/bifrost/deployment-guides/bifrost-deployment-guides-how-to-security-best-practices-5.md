---
title: "Security best practices: Related guides"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/how-to/security-best-practices.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Security best practices: Related guides."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-how-to-security-best-practices.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-how-to-security-best-practices-4.md
---

# Security best practices

> Source: https://docs.getbifrost.ai/deployment-guides/how-to/security-best-practices.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Security best practices: Related guides.

## Related guides

* [Nginx reverse proxy](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-how-to-nginx-reverse-proxy.md)
* [Enterprise security hardening](by-subject/bifrost/enterprise/bifrost-enterprise-moving-from-oss-security-hardening.md)
* [Virtual keys](by-subject/bifrost/features/bifrost-features-governance-virtual-keys.md)
* [Budgets and limits](by-subject/bifrost/features/bifrost-features-governance-budget-and-limits.md)
* [Security at Bifrost](by-subject/bifrost/general/bifrost-security.md): how Bifrost itself is built and scanned

## Provider endpoint URLs

Provider create and update requests accept a base URL consisting of an origin and optional path. Credentials, query parameters (including an empty ?), and fragments are rejected before saving or model discovery. Configure authentication through provider keys and extra headers. Changes that widen where a provider can dial (setting or changing a non-empty base URL, or turning on allow_private_network) require a genuinely authenticated request (with RBAC, the provider create or update permission); requests let through only because dashboard authentication is disabled or unconfigured are rejected. Clearing the base URL or turning the flag off is allowed either way. Without allow_private_network, private ranges (RFC 1918, IPv6 unique-local) are rejected; loopback stays allowed, and link-local addresses are always blocked.

The same rule covers the fields of a provider key that decide where its credential is sent: the server URL of an Ollama, SGL or vLLM key, an Azure endpoint (on the key or on an alias), a Databricks workspace URL, a GitHub Copilot domain, Bedrock endpoint overrides, and a Vertex auth_credentials JSON, since the Google client takes its token, impersonation and credential-source URLs from that document. Setting, changing or removing any of them needs a genuinely authenticated request; a key update that keeps the stored values and edits other fields (weight, models) goes through either way.
