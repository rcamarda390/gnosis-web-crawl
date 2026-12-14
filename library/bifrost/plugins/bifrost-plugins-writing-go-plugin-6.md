---
title: "Writing Go Plugins: Understanding Each Function"
category: plugins
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/plugins/writing-go-plugin.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Writing Go Plugins: Understanding Each Function."
relates_to:
  - by-subject/bifrost/plugins/bifrost-plugins-writing-go-plugin.md
  - by-subject/bifrost/plugins/bifrost-plugins-writing-go-plugin-5.md
  - by-subject/bifrost/plugins/bifrost-plugins-writing-go-plugin-7.md
---

# Writing Go Plugins

> Source: https://docs.getbifrost.ai/plugins/writing-go-plugin.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Writing Go Plugins: Understanding Each Function.

## Understanding Each Function

#### Init(config any) error

Called once when the plugin is loaded. Use this to:

* Parse plugin configuration
* Initialize database connections
* Set up API clients
* Validate required environment variables

```go theme={null}
func Init(config any) error {
	// Parse configuration
	cfg, ok := config.(map[string]interface{})
	if !ok {
		return fmt.Errorf("invalid config format")
	}

	apiKey := cfg["api_key"].(string)
	// Initialize your resources
	return nil
}
```

#### GetName() string

Returns a unique identifier for your plugin. This name appears in logs and status reports.

#### ctx.Log(level, msg) <sup>v1.5.x+</sup>

Emits a structured log entry scoped to the current plugin. Use this instead of fmt.Println for production logging - entries are collected per-request and can be retrieved programmatically.

```go theme={null}
ctx.Log(schemas.LogLevelInfo, "processing request")
ctx.Log(schemas.LogLevelWarn, "cache miss, falling back to provider")
ctx.Log(schemas.LogLevelError, "failed to parse response body")
```

Available log levels:

| Constant | Value |
| - | - |
| schemas.LogLevelDebug | "debug" |
| schemas.LogLevelInfo | "info" |
| schemas.LogLevelWarn | "warn" |
| schemas.LogLevelError | "error" |

Key points:

* Thread-safe - safe to call from concurrent goroutines
* Scoped - each entry is automatically tagged with your plugin's name
* Timestamped - entries include Unix millisecond timestamps
* No-op when unscoped - safe to call in any context; silently ignored outside plugin hooks
* Logs are retrievable via ctx.GetPluginLogs() (read copy) or ctx.DrainPluginLogs() (transfer ownership)

#### ctx.GetModelInfo(provider, model) <sup>v1.6.7+</sup>

Returns pricing and capability metadata for a model - the same information the /v1/models endpoint reports. Available from every hook, and from plugins built without a framework dependency.

## Understanding Each Function (cont. 1)

```go theme={null}
info := ctx.GetModelInfo(schemas.Anthropic, "claude-opus-5")
if info == nil {
	return // unknown model, or no catalog configured
}

if info.ContextLength != nil {
	ctx.Log(schemas.LogLevelInfo, fmt.Sprintf("context window: %d tokens", *info.ContextLength))
}
if info.IsDeprecated {
	ctx.Log(schemas.LogLevelWarn, "model is deprecated")
}
```

What comes back - a *schemas.Model:

| Field | Type | Description |
| - | - | - |
| ID | string | The model string you asked for |
| Pricing | *schemas.Pricing | Flat per-token rates as decimal strings - Prompt, Completion, Image, InputCacheRead, InputCacheWrite, WebSearch |
| ContextLength | *int | Total context window; falls back to max input tokens when the catalog has no separate value |
| MaxInputTokens | *int | Input token ceiling |
| MaxOutputTokens | *int | Output token ceiling |
| Architecture | *schemas.Architecture | Modality, tokenizer, input/output modalities |
| SupportedParameters | []string | Request parameters the model accepts |
| IsDeprecated | bool | Whether the model is retired |
| AdditionalAttributes | map[string]string | Editorial metadata (description, tags) |

Key points:

* Returns nil when the model is unknown to the catalog, and also when no catalog is configured - always nil-check
* Fresh copy - the returned *schemas.Model belongs to you; mutating it affects nothing else
* Provider is required - pass the concrete provider that serves the model. Read it from req.GetRequestFields() in a pre-hook, or from the response's RoutingInfo in a post-hook, rather than inferring it from the model string
* Every field is optional - the catalog is only as complete as the provider datasheet, so nil-check individual pointers too

#### ctx.CalculateCost(resp) <sup>v1.6.7+</sup>

Returns the dollar cost of a completed response.
