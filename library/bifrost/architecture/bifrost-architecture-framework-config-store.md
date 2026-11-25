---
title: "Config Store"
category: architecture
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/architecture/framework/config-store.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Config Store."
relates_to:
  - by-subject/bifrost/architecture/bifrost-architecture-framework-config-store-2.md
---

# Config Store

> Source: https://docs.getbifrost.ai/architecture/framework/config-store.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Config Store.

> A persistent and flexible configuration management system for Bifrost, supporting multiple database backends.

The ConfigStore is a critical component of the Bifrost framework, providing a centralized and persistent storage solution for all gateway configurations. It abstracts the underlying database, offering a unified API for managing everything from provider settings and virtual keys to governance policies and plugin configurations.

## Core Features

* Unified Configuration API: A single interface (ConfigStore) for all configuration CRUD (Create, Read, Update, Delete) operations.
* Multiple Backend Support: Out-of-the-box support for SQLite and PostgreSQL, with an extensible architecture for adding new database backends.
* Comprehensive Data Management: Manages a wide range of configuration data, including:
  * Provider and key settings
  * Virtual keys and governance rules (budgets, rate limits)
  * Customer and team information for multi-tenancy
  * Plugin configurations
  * Vector store and log store settings
  * Model pricing information
* Transactional Operations: Ensures data consistency by supporting atomic transactions for complex configuration changes.
* Database Migrations: Integrated migration system to manage schema evolution across different versions of Bifrost.
* Environment Variable Handling: Securely manages sensitive data like API keys by storing references to environment variables instead of raw values.

## Architecture

The ConfigStore is designed around the ConfigStore interface, which defines all the methods for interacting with the configuration data. The primary implementation is RDBConfigStore, which uses [GORM](https://gorm.io/) as an ORM to communicate with relational databases.

## Supported Backends

* SQLite: The default, file-based database, perfect for local development, testing, and single-node deployments. It requires no external services.
* PostgreSQL: A robust, production-grade database suitable for large-scale, high-availability deployments.

The backend is selected and configured in Bifrost's main configuration file.

## Initialization

The ConfigStore is initialized at startup based on the provided configuration.

```go theme={null}
import (
    "github.com/maximhq/bifrost/framework/configstore"
    "github.com/maximhq/bifrost/core/schemas"
)

// Example: Initialize a SQLite-based ConfigStore
config := &configstore.Config{
    Enabled: true,
    Type:    configstore.ConfigStoreTypeSQLite,
    Config: &configstore.SQLiteConfig{
        File: "/path/to/config.db",
    },
}

var logger schemas.Logger // Assume logger is initialized
store, err := configstore.NewConfigStore(context.Background(), config, logger)
if err != nil {
    // Handle error
}
```

Here is an example for initializing a PostgreSQL-based ConfigStore:

```go theme={null}
// Example: Initialize a PostgreSQL-based ConfigStore
pgConfig := &configstore.Config{
    Enabled: true,
    Type:    configstore.ConfigStoreTypePostgres,
    Config: &configstore.PostgresConfig{
        Host:         "localhost",
        Port:         "5432",
        User:         "postgres",
        Password:     "secret",
        DBName:       "bifrost",
        SSLMode:      "disable",
        MaxIdleConns: 5,  // Optional: Maximum idle connections (default: 5)
        MaxOpenConns: 50, // Optional: Maximum open connections (default: 50)
    },
}

store, err = configstore.NewConfigStore(context.Background(), pgConfig, logger)
if err != nil {
    // Handle error
}
```

> [!NOTE]
>
> PostgreSQL databases used by Bifrost stores must be UTF8 encoded. See [PostgreSQL UTF8 Requirement](https://docs.getbifrost.ai/quickstart/gateway/setting-up.md#postgresql-utf8-requirement).

## Connection Pool Configuration

For PostgreSQL backends, you can configure the database connection pool to optimize performance based on your workload:

* MaxIdleConns: Maximum number of idle connections in the pool (default: 5)
* MaxOpenConns: Maximum number of open connections to the database (default: 50)

These parameters help manage database connection resources effectively. Increase them for high-traffic deployments or decrease them for resource-constrained environments.
