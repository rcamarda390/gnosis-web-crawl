---
title: "Gateway settings and transports: Enable gRPC (cont. 1)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/agent-gateway/configuration.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Gateway settings and transports: Enable gRPC (cont. 1)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-agent-gateway-configuration.md
  - by-subject/bifrost/features/bifrost-features-agent-gateway-configuration-3.md
---

# Gateway settings and transports

> Source: https://docs.getbifrost.ai/features/agent-gateway/configuration.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Gateway settings and transports: Enable gRPC (cont. 1).

## Enable gRPC (cont. 1)

Both hostnames reach the same gateway listener. Have your A2A client use the selected agent's advertised gRPC endpoint. Bifrost routes the call to that registration and forwards it using the agent's configured upstream transport. Dialing only a2a.example.com:443 does not identify an agent.

The shared listener uses plaintext gRPC. Terminate TLS at your ingress or load balancer for public deployments and forward to the listener over your protected network. Preserve the agent-specific authority when proxying. Sending every request with a generic authority loses the registration name.

When the public port differs from the local bind port, set BIFROST_A2A_GRPC_LISTEN_PORT. The example advertises port 443 but binds locally on 9095. Restart Bifrost after changing deployment settings.

> [accordion] Minimal Kubernetes Service for the gRPC listener
>
> Use your deployment's actual pod selector. This example assumes a release named bifrost.
>
> ```yaml theme={null}
> apiVersion: v1
> kind: Service
> metadata:
>   name: bifrost-a2a-grpc
> spec:
>   selector:
>     app.kubernetes.io/name: bifrost
>     app.kubernetes.io/instance: bifrost
>     app.kubernetes.io/component: server
>   ports:
>     - name: a2a-grpc
>       port: 9095
>       targetPort: 9095
>       protocol: TCP
> ```
>
> Route the wildcard public hostname to this Service through a gRPC-capable ingress or load balancer. This Service alone does not configure TLS or public exposure.

## Capture raw HTTP payloads

Raw capture is off by default. Enable Capture Raw Request and Response in Agents → Agent Settings, or set:

```json theme={null}
{
  "client": {
    "a2a_store_raw_request_response": true
  }
}
```

Capture applies to new operations. Existing logs cannot gain payloads retroactively. gRPC raw capture is unavailable because it uses binary protobuf; its structured log details remain available.

The chart currently has no dedicated value that renders this field. For Helm deployments, use Agent Settings or provide the config.json field through your deployment's configuration mounting workflow. bifrost.client.a2aStoreRawRequestResponse is not a supported chart value.

See [raw capture and timing](by-subject/bifrost/features/bifrost-features-agent-gateway-observability.md) for how to read captured payloads.

## Keep deployment and dashboard changes consistent

Registrations can be declared in [config.json or Helm](by-subject/bifrost/features/bifrost-features-agent-gateway-registration.md). Authentication, credential forwarding, and explicit virtual-key IDs are registration fields. Extension declarations are discovered from the upstream agent card.

The [source of truth](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-source-of-truth.md) determines whether file declarations merge with stored configuration or replace it. Choose it deliberately before editing the same agent in both places.

Next, read [Transport selection and recovery](by-subject/bifrost/features/bifrost-features-agent-gateway-transports-and-recovery.md) to understand upstream choice and failure handling.
