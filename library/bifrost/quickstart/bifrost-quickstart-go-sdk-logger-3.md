---
title: "Logging: Best Practices"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/go-sdk/logger.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Logging: Best Practices."
relates_to:
  - by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-logger.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-logger-2.md
---

# Logging

> Source: https://docs.getbifrost.ai/quickstart/go-sdk/logger.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Logging: Best Practices.

## Best Practices

### Development vs Production

```go theme={null}
func createLogger(env string) schemas.Logger {
    logger := bifrost.NewDefaultLogger(schemas.LogLevelInfo)

    if env == "development" {
        logger.SetLevel(schemas.LogLevelDebug)
        logger.SetOutputType(schemas.LoggerOutputTypePretty)
    } else {
        logger.SetLevel(schemas.LogLevelInfo)
        logger.SetOutputType(schemas.LoggerOutputTypeJSON)
    }

    return logger
}
```

### Log Level Guidelines

* Debug: Use during development to trace request flow, inspect payloads, and diagnose issues
* Info: Use for normal operational events like successful requests, provider switches
* Warn: Use for recoverable issues like retries, fallback activations, deprecated usage
* Error: Use for failures that need attention but don't crash the application

## Next Steps

* [Context Keys](by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-context-keys.md) - Pass metadata through requests
* [Provider Configuration](by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-provider-configuration.md) - Configure multiple providers
* [Streaming Responses](by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-streaming.md) - Real-time response handling
* [Core Features](https://docs.getbifrost.ai/features/) - Advanced Bifrost capabilities
