---
title: "Redis / Valkey: Configuration Options (cont. 1)"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/vector-databases/redis.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Redis / Valkey: Configuration Options (cont. 1)."
relates_to: ["bifrost-integrations-vector-databases-redis", "bifrost-integrations-vector-databases-redis-3"]
---

# Redis / Valkey

> Source: https://docs.getbifrost.ai/integrations/vector-databases/redis.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Redis / Valkey: Configuration Options (cont. 1).

## Configuration Options (cont. 1)

  <Tab title="config.json">
    ```json theme={null}
    {
      "vector_store": {
        "enabled": true,
        "type": "redis",
        "config": {
          "addr": "localhost:6379",
          "username": "",
          "password": "",
          "db": 0,
          "use_tls": false,
          "insecure_skip_verify": false,
          "ca_cert_pem": "",
          "cluster_mode": false,
          "pool_size": 10,
          "max_active_conns": 10,
          "min_idle_conns": 5,
          "max_idle_conns": 10,
          "dial_timeout": "5s",
          "read_timeout": "3s",
          "write_timeout": "3s",
          "context_timeout": "10s"
        }
      }
    }
    ```

    **For Redis Cloud or Valkey service endpoints:**

    ```json theme={null}
    {
      "vector_store": {
        "enabled": true,
        "type": "redis",
        "config": {
          "addr": "your-redis-host:port",
          "username": "your-username",
          "password": "your-password",
          "db": 0,
          "use_tls": true,
          "ca_cert_pem": "-----BEGIN CERTIFICATE-----\n...\n-----END CERTIFICATE-----",
          "cluster_mode": false,
          "context_timeout": "10s"
        }
      }
    }
    ```

    **For managed Redis Cluster endpoints:**

    ```json theme={null}
    {
      "vector_store": {
        "enabled": true,
        "type": "redis",
        "config": {
          "addr": "your-cluster-endpoint:6379",
          "username": "your-username",
          "password": "your-password",
          "db": 0,
          "use_tls": true,
          "ca_cert_pem": "-----BEGIN CERTIFICATE-----\n...\n-----END CERTIFICATE-----",
          "cluster_mode": true,
          "context_timeout": "10s"
        }
      }
    }
    ```
  </Tab>
</Tabs>

## Redis-Specific Features

**Vector Search Algorithm:**
Redis uses the **HNSW (Hierarchical Navigable Small World)** algorithm for vector similarity search, which provides:

* **Fast Search**: O(log N) search complexity
* **High Accuracy**: Excellent recall rates for similarity search
* **Memory Efficient**: Optimized for in-memory operations
* **Cosine Similarity**: Uses cosine distance metric for semantic similarity

**Connection Pool Management:**
Redis provides extensive connection pool configuration:

```go theme={null}
config := vectorstore.RedisConfig{
    Addr:            "localhost:6379",
    UseTLS:          true,                     // Enable TLS
    ClusterMode:     true,                     // Enable cluster mode
    PoolSize:        20,                    // Max socket connections
    MaxActiveConns:  20,                    // Max active connections
    MinIdleConns:    5,                     // Min idle connections
    MaxIdleConns:    10,                    // Max idle connections
    ConnMaxLifetime: 30 * time.Minute,      // Connection lifetime
    ConnMaxIdleTime: 5 * time.Minute,       // Idle connection timeout
    DialTimeout:     5 * time.Second,       // Connection timeout
    ReadTimeout:     3 * time.Second,       // Read timeout
    WriteTimeout:    3 * time.Second,       // Write timeout
    ContextTimeout:  10 * time.Second,      // Operation timeout
}
```

## Performance Optimization

**Connection Pool Tuning:**
For high-throughput applications, tune the connection pool settings:

```json theme={null}
{
  "vector_store": {
    "config": {
      "pool_size": 50,           // Increase for high concurrency
      "max_active_conns": 50,    // Match pool_size
      "min_idle_conns": 10,      // Keep connections warm
      "max_idle_conns": 20,      // Allow some idle connections
      "conn_max_lifetime": "1h", // Refresh connections periodically
      "conn_max_idle_time": "10m" // Close idle connections
    }
  }
}
```

**Memory Optimization:**

* **TTL**: Use appropriate TTL values to prevent memory bloat
* **Namespace Cleanup**: Regularly clean up unused namespaces

**Batch Operations:**
Redis supports efficient batch operations:

```go theme={null}
// Batch retrieval
results, err := store.GetChunks(ctx, namespace, []string{"id1", "id2", "id3"})

// Batch deletion
deleteResults, err := store.DeleteAll(ctx, namespace, queries)
```
