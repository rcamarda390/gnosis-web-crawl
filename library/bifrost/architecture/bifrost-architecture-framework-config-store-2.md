---
title: "Config Store: Data Models"
category: architecture
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/architecture/framework/config-store.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Config Store: Data Models."
relates_to:
  - by-subject/bifrost/architecture/bifrost-architecture-framework-config-store.md
---

# Config Store

> Source: https://docs.getbifrost.ai/architecture/framework/config-store.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Config Store: Data Models.

## Data Models

The ConfigStore manages a variety of data models, which are defined as GORM tables in the framework/configstore/tables directory. Some of the key models include:

* TableVirtualKey: Represents a virtual key with its associated governance rules, keys, and metadata.
* TableProvider & TableKey: Store provider-specific configurations and the physical API keys.
* TableBudget & TableRateLimit: Define spending limits and request rate limits for governance.
* TableCustomer & TableTeam: Enable multi-tenant configurations.
* TableModelPricing: Caches model pricing information for cost calculation.
* TablePlugin: Stores configuration for loaded plugins.

## Usage

The ConfigStore interface provides a rich set of methods for managing Bifrost's configuration.

### Managing Virtual Keys

```go theme={null}
// Create a new virtual key
newKey := &tables.TableVirtualKey{
    ID: "vk-12345",
    Name: "My Test Key",
    // ... other fields
}
err := store.CreateVirtualKey(ctx, newKey)

// Retrieve a virtual key
virtualKey, err := store.GetVirtualKey(ctx, "vk-12345")
```

### Managing Providers

```go theme={null}
// Get all provider configurations
providers, err := store.GetProvidersConfig(ctx)

// Update a specific provider
providerConfig := providers[schemas.OpenAI]
providerConfig.NetworkConfig.TimeoutSeconds = 120
err = store.UpdateProvider(ctx, schemas.OpenAI, providerConfig, envKeys)
```

### Executing Transactions

For operations that require multiple database writes, you can use a transaction to ensure atomicity.

```go theme={null}
err := store.ExecuteTransaction(ctx, func(tx *gorm.DB) error {
    // Perform multiple operations within this transaction
    if err := store.CreateBudget(ctx, budget1, tx); err != nil {
        return err // Rollback
    }
    if err := store.UpdateRateLimit(ctx, limit1, tx); err != nil {
        return err // Rollback
    }
    return nil // Commit
})
```

## Migrations

The ConfigStore includes a migration system to handle database schema changes between Bifrost versions. Migrations are automatically applied at startup, ensuring the database schema is always up-to-date. This process is managed by the migrator package and is transparent to the user.

The ConfigStore is a powerful and flexible component that provides the backbone for Bifrost's dynamic configuration capabilities. Its support for multiple backends and transactional operations makes it suitable for both small-scale and large-scale, production environments.
