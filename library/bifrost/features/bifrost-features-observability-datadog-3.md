---
title: "Datadog: Environment Variable Substitution"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/datadog.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Datadog: Environment Variable Substitution."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-datadog.md
  - by-subject/bifrost/features/bifrost-features-observability-datadog-2.md
  - by-subject/bifrost/features/bifrost-features-observability-datadog-4.md
---

# Datadog

> Source: https://docs.getbifrost.ai/features/observability/datadog.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Datadog: Environment Variable Substitution.

## Environment Variable Substitution

The service_name, ml_app, env, version, api_key, agent_addr, agent_host, agent_port, dogstatsd_addr, dogstatsd_host, dogstatsd_port, and custom_tags fields support environment variable substitution using the env. prefix:

```json theme={null}
{
  "service_name": "env.BIFROST_DD_SERVICE",
  "env": "env.BIFROST_DD_ENV",
  "version": "env.BIFROST_DD_VERSION",
  "api_key": "env.DD_API_KEY",
  "agent_addr": "env.DD_AGENT_ADDR",
  "dogstatsd_addr": "env.DD_DOGSTATSD_ADDR",
  "custom_tags": {
    "team": "env.TEAM_NAME",
    "cost_center": "env.COST_CENTER"
  }
}
```

> [!NOTE]
>
> Substitution is whole-value only — "env.DD_HOST:8125" does not work, because the entire field is treated as one variable reference. If your environment exposes the agent host and port as separate variables (common in Kubernetes, where the host is injected from the downward API status.hostIP and the port is fixed), use the separate agent_host / agent_port and dogstatsd_host / dogstatsd_port fields instead of agent_addr / dogstatsd_addr. When a *_host field is set it takes precedence over the combined *_addr, and the matching *_port defaults to 8126 (agent) / 8125 (DogStatsD).

#### Separate host and port (Kubernetes)

```json theme={null}
{
  "dogstatsd_host": "env.DD_AGENT_HOST",
  "agent_host": "env.DD_AGENT_HOST"
}
```

The ports are omitted here because they default to 8126 (agent) and 8125 (DogStatsD). Set agent_port / dogstatsd_port (literal or env. reference) only if your agent listens on non-standard ports.

With the Kubernetes downward API injecting the node IP:

```yaml theme={null}
env:
  - name: DD_AGENT_HOST
    valueFrom:
      fieldRef:
        fieldPath: status.hostIP
```

## Setup

> [tab] UI
>
> Datadog LLM Observability dashboard
>
> Configure the Datadog plugin through the Bifrost UI:
>
> 1. Navigate to Plugins
> 2. Enable the Datadog plugin
> 3. Configure the required fields based on your deployment mode

> [tab] Go SDK
>
> ```go theme={null}
> package main
>
> import (
>     "context"
>     bifrost "github.com/maximhq/bifrost/core"
>     "github.com/maximhq/bifrost/core/schemas"
>     "github.com/maximhq/bifrost/framework/modelcatalog"
>     datadog "github.com/maximhq/bifrost-enterprise/plugins/datadog"
> )
>
> func main() {
>     ctx := context.Background()
>     logger := schemas.NewLogger()
>
>     // Initialize model catalog (required for cost calculation)
>     modelCatalog := modelcatalog.NewModelCatalog(logger)
>
>     // Agent mode configuration
>     ddPlugin, err := datadog.Init(ctx, &datadog.Config{
>         ServiceName: "my-llm-service",
>         Env:         "production",
>         Version:     "1.0.0",
>         CustomTags: map[string]string{
>             "team": "platform",
>         },
>     }, logger, modelCatalog, "1.0.0")
>     if err != nil {
>         panic(err)
>     }
>
>     // Initialize Bifrost with the plugin
>     client, err := bifrost.Init(ctx, schemas.BifrostConfig{
>         Account: &yourAccount,
>         Plugins: []schemas.Plugin{ddPlugin},
>     })
>     if err != nil {
>         panic(err)
>     }
>     defer client.Shutdown()
>
>     // All requests are now traced to Datadog
> }
> ```
>
> For agentless mode:
>
> ```go theme={null}
> // Agentless mode configuration
> enableAgentless := true
> ddPlugin, err := datadog.Init(ctx, &datadog.Config{
>     ServiceName: "my-llm-service",
>     Env:         "production",
>     Agentless:   &enableAgentless,
>     APIKey:      &schemas.EnvVar{EnvVarName: "DD_API_KEY"},
>     Site:        "datadoghq.com",
> }, logger, modelCatalog, "1.0.0")
> ```
