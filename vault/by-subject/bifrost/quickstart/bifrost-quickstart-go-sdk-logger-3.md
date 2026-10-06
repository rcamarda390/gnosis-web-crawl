---
title: "Logging: Best Practices"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/go-sdk/logger.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Logging: Best Practices."
relates_to: ["bifrost-quickstart-go-sdk-logger", "bifrost-quickstart-go-sdk-logger-2"]
---

# Logging

> Source: https://docs.getbifrost.ai/quickstart/go-sdk/logger.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Logging: Best Practices.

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

* **Debug**: Use during development to trace request flow, inspect payloads, and diagnose issues
* **Info**: Use for normal operational events like successful requests, provider switches
* **Warn**: Use for recoverable issues like retries, fallback activations, deprecated usage
* **Error**: Use for failures that need attention but don't crash the application

## Next Steps

* **[Context Keys](./context-keys)** - Pass metadata through requests
* **[Provider Configuration](./provider-configuration)** - Configure multiple providers
* **[Streaming Responses](./streaming)** - Real-time response handling
* **[Core Features](../../features/)** - Advanced Bifrost capabilities

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
