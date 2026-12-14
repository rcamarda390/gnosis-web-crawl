---
title: "Gateway settings and transports: Permit private agent destinations (cont. 1)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/agent-gateway/configuration.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Gateway settings and transports: Permit private agent destinations (cont. 1)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-agent-gateway-configuration.md
  - by-subject/bifrost/features/bifrost-features-agent-gateway-configuration-2.md
  - by-subject/bifrost/features/bifrost-features-agent-gateway-configuration-4.md
---

# Gateway settings and transports

> Source: https://docs.getbifrost.ai/features/agent-gateway/configuration.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Gateway settings and transports: Permit private agent destinations (cont. 1).

## Permit private agent destinations (cont. 1)

> [tab] API
>
> Read the current configuration, change the allowlist, and send it back in an authenticated management request. This preserves unrelated client and framework settings. An empty array removes all private permissions.
>
> ```bash theme={null}
> curl -fsS http://localhost:8080/api/config \
>   -H "Authorization: Bearer $BIFROST_SESSION_TOKEN" \
>   | jq '{
>       client_config: (.client_config | .a2a_private_allowlist = ["research.internal", "auth.internal"]),
>       framework_config: .framework_config
>     }' \
>   | curl -fsS -X PUT http://localhost:8080/api/config \
>       -H "Content-Type: application/json" \
>       -H "Authorization: Bearer $BIFROST_SESSION_TOKEN" \
>       --data-binary @-
> ```
>
> Use a signed-in dashboard session token or the management authentication configured for your deployment.

> [tab] config.json
>
> ```json theme={null}
> {
>   "client": {
>     "a2a_private_allowlist": ["research.internal", "auth.internal"]
>   }
> }
> ```

> [tab] Helm
>
> ```yaml theme={null}
> bifrost:
>   client:
>     a2aPrivateAllowlist:
>       - research.internal
>       - auth.internal
> ```

| Field | Type | Required | Description |
| - | - | - | - |
| client.a2a_private_allowlist | array of strings | No | Internal hosts, IP addresses, or CIDR ranges permitted for Agent Gateway outbound connections. Empty by default. |

This setting grants network access. If an agent card advertises a runtime endpoint on another origin, separately permit that origin for runtime requests in the agent's [Additional agent endpoints](by-subject/bifrost/features/bifrost-features-agent-gateway-authentication.md).

## Enable gRPC

Enable the shared gRPC listener when clients need to call agents through Bifrost using the A2A gRPC transport.

HTTP requests identify the agent in the URL path. A2A gRPC clients call the same service methods for every agent, so the method path cannot identify which registration to use. Bifrost solves this by giving each agent its own hostname on a shared listener. The client's HTTP/2 :authority contains the hostname it dialed, and Bifrost uses that hostname to select the agent. No custom routing metadata is required.

Configure the base domain and public port in config.json or Helm. These settings create the listener and determine the gRPC endpoints advertised in agent cards. Bifrost reads them at startup, so they are not editable in Agent Settings and changes require a restart. Helm writes the same server settings into the generated config.json.

> [tab] config.json
>
> ```json theme={null}
> {
>   "server": {
>     "read_buffer_size": 65536,
>     "a2a_grpc_base_domain": "a2a.example.com",
>     "a2a_grpc_port": 443
>   }
> }
> ```

> [tab] Helm
>
> ```yaml theme={null}
> bifrost:
>   server:
>     a2aGrpcBaseDomain: a2a.example.com
>     a2aGrpcPort: 443
> extraEnv:
>   BIFROST_A2A_GRPC_LISTEN_PORT: "9095"
> ```
>
> These values configure the listener and advertised endpoint. The chart's default Service does not expose the A2A gRPC port. Add a Service and ingress or load-balancer mapping for the listener, using HTTP/2 support.

Both domain and advertised port are required. Configure wildcard DNS for *.a2a.example.com to point at the gateway's gRPC entry point. The hostname's first label identifies the registration, for example library-research.

With the configuration above, the served agent cards advertise these endpoints:

| Registration | gRPC endpoint |
| - | - |
| library-research | library-research.a2a.example.com:443 |
| travel-planner | travel-planner.a2a.example.com:443 |
