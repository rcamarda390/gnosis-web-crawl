---
title: "Mocker: Faker Variables"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/plugins/mocker.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Mocker: Faker Variables."
relates_to: ["bifrost-features-plugins-mocker", "bifrost-features-plugins-mocker-3", "bifrost-features-plugins-mocker-5"]
---

# Mocker

> Source: https://docs.getbifrost.ai/features/plugins/mocker.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Mocker: Faker Variables.

## Faker Variables

#### Personal Information

* `{{faker.name}}` - Full name
* `{{faker.first_name}}` - First name only
* `{{faker.last_name}}` - Last name only
* `{{faker.email}}` - Email address
* `{{faker.phone}}` - Phone number

#### Location

* `{{faker.address}}` - Street address
* `{{faker.city}}` - City name
* `{{faker.state}}` - State/province
* `{{faker.zip_code}}` - Postal code

#### Business

* `{{faker.company}}` - Company name
* `{{faker.job_title}}` - Job title

#### Text and Data

* `{{faker.lorem_ipsum}}` - Lorem ipsum text
* `{{faker.lorem_ipsum:10}}` - Lorem ipsum with 10 words
* `{{faker.uuid}}` - UUID v4
* `{{faker.hex_color}}` - Hex color code

#### Numbers and Dates

* `{{faker.integer}}` - Random integer (1-100)
* `{{faker.integer:10,50}}` - Random integer between 10-50
* `{{faker.float}}` - Random float (0-100, 2 decimals)
* `{{faker.float:1,10}}` - Random float between 1-10
* `{{faker.boolean}}` - Random boolean
* `{{faker.date}}` - Date (YYYY-MM-DD format)
* `{{faker.datetime}}` - Datetime (YYYY-MM-DD HH:MM:SS format)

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
