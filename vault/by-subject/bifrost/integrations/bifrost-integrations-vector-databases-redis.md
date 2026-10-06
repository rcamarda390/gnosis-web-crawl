---
title: "Redis / Valkey"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/vector-databases/redis.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Redis / Valkey."
relates_to: ["bifrost-integrations-vector-databases-redis-2"]
---

# Redis / Valkey

> Source: https://docs.getbifrost.ai/integrations/vector-databases/redis.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Redis / Valkey.

> Redis and Valkey vector store integration for semantic caching in Bifrost.

## Redis

Redis provides high-performance in-memory vector storage using RediSearch-compatible APIs, ideal for applications requiring sub-millisecond response times and fast semantic search capabilities. Valkey deployments that expose compatible `FT.*` commands are supported through the same configuration.

## Key Features

* **High Performance**: Sub-millisecond cache retrieval with Redis's in-memory storage
* **Cost Effective**: Open-source solution with no licensing costs
* **HNSW Algorithm**: Fast vector similarity search with excellent recall rates
* **Connection Pooling**: Advanced connection management for high-throughput applications
* **TTL Support**: Automatic expiration of cached entries
* **Streaming Support**: Full streaming response caching with proper chunk ordering
* **Flexible Filtering**: Advanced metadata filtering with exact string matching

## Setup & Installation

**Redis Cloud:**

* Sign up at [cloud.redis.io](https://cloud.redis.io)
* Create a new database with RediSearch module enabled
* Get your connection details

**Local Redis with RediSearch:**

```bash theme={null}
# Using Docker with Redis Stack (includes RediSearch)
docker run -d --name redis-stack -p 6379:6379 redis/redis-stack:latest
```

**Local Valkey Bundle:**

```bash theme={null}
# Example Valkey bundle with search/vector support
docker run -d --name valkey-bundle -p 6379:6379 valkey/valkey-bundle:9.0.0
```

## Configuration Options

<Tabs group="redis-config">
  <Tab title="Go SDK">
    ```go theme={null}
    // Configure Redis-compatible vector store (Redis or Valkey endpoint)
    vectorConfig := &vectorstore.Config{
        Enabled: true,
        Type:    vectorstore.VectorStoreTypeRedis, // Keep type as "redis" for Valkey too
        Config: vectorstore.RedisConfig{
            Addr:     "localhost:6379",        // Redis/Valkey server address - REQUIRED
            Username: "",                      // Optional: Redis username
            Password: "",                      // Optional: Redis password
            DB:       0,                       // Optional: Redis database number (default: 0)

            // Optional: TLS and cluster settings
            UseTLS:             false,             // Enable TLS for encrypted connections
            InsecureSkipVerify: false,             // Skip TLS cert verification
            ClusterMode:        false,             // Use Redis Cluster client for cluster endpoints

            // Optional: Connection pool settings
            PoolSize:        10,               // Maximum socket connections
            MaxActiveConns:  10,               // Maximum active connections
            MinIdleConns:    5,                // Minimum idle connections
            MaxIdleConns:    10,               // Maximum idle connections

            // Optional: Timeout settings
            DialTimeout:     5 * time.Second,  // Connection timeout
            ReadTimeout:     3 * time.Second,  // Read timeout
            WriteTimeout:    3 * time.Second,  // Write timeout
            ContextTimeout:  10 * time.Second, // Operation timeout
        },
    }

    // Create vector store
    store, err := vectorstore.NewVectorStore(context.Background(), vectorConfig, logger)
    if err != nil {
        log.Fatal("Failed to create vector store:", err)
    }
    ```
  </Tab>
