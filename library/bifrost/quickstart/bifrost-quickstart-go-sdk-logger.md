---
title: "Logging"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/go-sdk/logger.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Logging."
relates_to:
  - by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-logger-2.md
---

# Logging

> Source: https://docs.getbifrost.ai/quickstart/go-sdk/logger.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Logging.

> Configure logging for debugging, monitoring, and troubleshooting your Bifrost integration.

Bifrost provides a flexible logging system with configurable log levels and output formats. You can use the built-in default logger or implement your own custom logger.

## Using the Default Logger

Bifrost includes a DefaultLogger that writes to stdout/stderr with timestamps. Create one with your desired log level:

```go theme={null}
import (
    "github.com/maximhq/bifrost"
    "github.com/maximhq/bifrost/core/schemas"
)

func main() {
    // Create logger with desired level
    logger := bifrost.NewDefaultLogger(schemas.LogLevelInfo)

    // Initialize Bifrost with the logger
    client, err := bifrost.Init(schemas.BifrostConfig{
        Account: &MyAccount{},
        Logger:  logger,
    })
    if err != nil {
        panic(err)
    }
}
```

## Log Levels

Bifrost supports four log levels, from most to least verbose:

| Level | Constant | Description |
| - | - | - |
| Debug | schemas.LogLevelDebug | Detailed debugging information for development |
| Info | schemas.LogLevelInfo | General operational messages |
| Warn | schemas.LogLevelWarn | Potentially harmful situations |
| Error | schemas.LogLevelError | Serious problems requiring attention |

```go theme={null}
// Debug level - most verbose, includes all messages
logger := bifrost.NewDefaultLogger(schemas.LogLevelDebug)

// Info level - general operational messages
logger := bifrost.NewDefaultLogger(schemas.LogLevelInfo)

// Warn level - only warnings and errors
logger := bifrost.NewDefaultLogger(schemas.LogLevelWarn)

// Error level - only errors (least verbose)
logger := bifrost.NewDefaultLogger(schemas.LogLevelError)
```

You can change the log level at runtime:

```go theme={null}
logger.SetLevel(schemas.LogLevelDebug)
```

## Output Formats

The default logger supports two output formats:

### JSON Output (Default)

Structured JSON logs, ideal for log aggregation systems:

```go theme={null}
logger := bifrost.NewDefaultLogger(schemas.LogLevelInfo)
logger.SetOutputType(schemas.LoggerOutputTypeJSON)
```

Output example:

```json theme={null}
{"level":"info","time":"2024-01-15T10:30:00Z","message":"Request completed"}
```

### Pretty Output

Human-readable colored output, ideal for development:

```go theme={null}
logger := bifrost.NewDefaultLogger(schemas.LogLevelInfo)
logger.SetOutputType(schemas.LoggerOutputTypePretty)
```

Output example:

```
10:30:00 INF Request completed
```

## Custom Logger Implementation

Implement the Logger interface to integrate with your existing logging infrastructure:

```go theme={null}
type Logger interface {
    Debug(msg string, args ...any)
    Info(msg string, args ...any)
    Warn(msg string, args ...any)
    Error(msg string, args ...any)
    Fatal(msg string, args ...any)
    SetLevel(level schemas.LogLevel)
    SetOutputType(outputType schemas.LoggerOutputType)
}
```
