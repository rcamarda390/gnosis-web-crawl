---
title: "Deploy Bifrost: Prepare configuration and secrets"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/overview.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Deploy Bifrost: Prepare configuration and secrets."
relates_to: ["bifrost-deployment-guides-overview"]
---

# Deploy Bifrost

> Source: https://docs.getbifrost.ai/deployment-guides/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Deploy Bifrost: Prepare configuration and secrets.

## Prepare configuration and secrets

Every deployment needs:

* A versioned Bifrost image.
* An application directory at `/app/data`; persist it only for an OSS deployment whose configuration store or log store uses SQLite.
* A stable encryption key when persisted credentials are encrypted.
* Credentials for the LLM providers and integrations you configure.
* Database connection values when using PostgreSQL.
* Network access to the database, model providers, MCP servers, and observability endpoints in your configuration.

Kubernetes users normally place these values in Helm values and Kubernetes Secrets. Hosted-container users normally supply them as environment variables and secret values. See [Bifrost Deployment Requirements](/deployment-guides/runtime-contract#configuration-and-secrets) for the exact names and defaults.

## Expose Bifrost

Bifrost listens for HTTP traffic on port `8080` by default and provides `GET /health` on the same port. You can place it behind any ingress, gateway, reverse proxy, or load balancer that:

* Routes traffic to the Bifrost HTTP port.
* Forwards streaming responses without buffering them.
* Allows long-lived requests.
* Supports WebSocket upgrades when you use the Realtime or WebSocket APIs.
* Preserves the host and forwarded-protocol headers when TLS terminates at the proxy.

The platform guides show one example for exposing the service. You can replace that example with another compatible implementation.

## Deploy and verify

The installation sequence is the same on every platform:

1. Create or select the container service or Kubernetes cluster.
2. Create the Bifrost encryption key and provider secrets.
3. For OSS with SQLite, prepare persistent `/app/data` storage. For PostgreSQL-only storage, including every Enterprise deployment, prepare the database connection instead.
4. Supply the image, configuration, secrets, and database connection to Bifrost.
5. Expose the Bifrost HTTP port to its intended clients.
6. Start the service and wait for `/health` to return `200`.
7. Send one non-streaming request and one streaming request through the same endpoint your applications will use.
8. Replace or restart the container and confirm that the selected storage preserves the configuration.

```bash theme={null}
curl --fail --show-error "https://<BIFROST_HOST>/health"
```

Before serving production traffic, complete the [deployment verification checklist](/deployment-guides/runtime-contract#verify-the-deployment). For Enterprise deployments with several replicas, continue with [Cluster Mode and HA](/deployment-guides/helm/cluster). For deployments spanning clusters or regions, see [Enterprise clustering](/enterprise/clustering).

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
