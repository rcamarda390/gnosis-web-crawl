---
title: "Mocker: Faker Variables"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/plugins/mocker.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Mocker: Faker Variables."
relates_to:
  - by-subject/bifrost/features/bifrost-features-plugins-mocker.md
  - by-subject/bifrost/features/bifrost-features-plugins-mocker-3.md
---

# Mocker

> Source: https://docs.getbifrost.ai/features/plugins/mocker.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Mocker: Faker Variables.

## Faker Variables

#### Personal Information

* {{faker.name}} - Full name
* {{faker.first_name}} - First name only
* {{faker.last_name}} - Last name only
* {{faker.email}} - Email address
* {{faker.phone}} - Phone number

#### Location

* {{faker.address}} - Street address
* {{faker.city}} - City name
* {{faker.state}} - State/province
* {{faker.zip_code}} - Postal code

#### Business

* {{faker.company}} - Company name
* {{faker.job_title}} - Job title

#### Text and Data

* {{faker.lorem_ipsum}} - Lorem ipsum text
* {{faker.lorem_ipsum:10}} - Lorem ipsum with 10 words
* {{faker.uuid}} - UUID v4
* {{faker.hex_color}} - Hex color code

#### Numbers and Dates

* {{faker.integer}} - Random integer (1-100)
* {{faker.integer:10,50}} - Random integer between 10-50
* {{faker.float}} - Random float (0-100, 2 decimals)
* {{faker.float:1,10}} - Random float between 1-10
* {{faker.boolean}} - Random boolean
* {{faker.date}} - Date (YYYY-MM-DD format)
* {{faker.datetime}} - Datetime (YYYY-MM-DD HH:MM:SS format)

## Best Practices

### Rule Organization

```go theme={null}
// Use priority to control rule evaluation order
rules := []mocker.MockRule{
    {Name: "specific-error", Priority: 100, Conditions: /* specific */},
    {Name: "general-success", Priority: 50, Conditions: /* general */},
    {Name: "catch-all", Priority: 0, Conditions: /* empty */},
}
```

### Development vs Production

```go theme={null}
// Development: High mock rate
config := mocker.MockerConfig{
    Enabled: true,
    Rules: []mocker.MockRule{
        {Probability: 1.0}, // Always mock
    },
}

// Production: Occasional testing
config := mocker.MockerConfig{
    Enabled: true,
    Rules: []mocker.MockRule{
        {Probability: 0.1}, // 10% mock rate
    },
}
```

### Performance Considerations

* Place specific conditions before general ones (higher priority)
* Use simple string matching over complex regex when possible
* Keep response templates reasonably sized
* Consider disabling debug logging in production

### Testing Your Configuration

```go theme={null}
func validateMockerConfig(config mocker.MockerConfig) error {
    _, err := mocker.NewMockerPlugin(config)
    return err
}

// Test before deployment
if err := validateMockerConfig(yourConfig); err != nil {
    log.Fatalf("Invalid mocker configuration: %v", err)
}
```

## Common Issues

### Plugin Not Triggering

1. Check if plugin is enabled: Enabled: true
2. Verify rule is enabled: rule.Enabled: true
3. Check probability: Probability: 1.0 for testing
4. Verify conditions match your request

### Latency Not Working

Use time.Duration constants, not raw integers:

```go theme={null}
// ❌ Wrong: 100 nanoseconds (barely noticeable)
Min: 100

// ✅ Correct: 100 milliseconds
Min: 100 * time.Millisecond
```

### Regex Not Matching

Test your regex pattern and ensure proper escaping:

```go theme={null}
// Case-insensitive matching
MessageRegex: stringPtr(`(?i).*help.*`)

// Escape special characters
MessageRegex: stringPtr(`\$\d+\.\d+`) // Match $12.34
```

### Controlling Fallbacks

```go theme={null}
Response{
    Type: mocker.ResponseTypeError,
    AllowFallbacks: boolPtr(false), // Block fallbacks
    Error: &mocker.ErrorResponse{
        Message: "Authentication failed",
    },
}
```

### Skip Mocker Not Working

Ensure you're using the correct context key format:

```go theme={null}
// ✅ Correct
ctx := context.WithValue(context.Background(),
    schemas.BifrostContextKey("skip-mocker"), true)

// ❌ Wrong
ctx := context.WithValue(context.Background(), "skip-mocker", true)
```

### Responses Request Issues

If responses requests aren't being mocked:

1. Verify the plugin supports ResponsesRequest (version 1.2.13+)
2. Check that your regex patterns match the message content
3. Ensure the request type is schemas.ResponsesRequest

### Debug Mode

Enable debug logging to troubleshoot:

```go theme={null}
client, initErr := bifrost.Init(context.Background(), schemas.BifrostConfig{
    Account: &account,
    LLMPlugins: []schemas.LLMPlugin{plugin},
    Logger:  bifrost.NewDefaultLogger(schemas.LogLevelDebug),
})
```
