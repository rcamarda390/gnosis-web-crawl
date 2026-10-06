---
title: "Adding a vector store: Implementation Steps"
category: contributing
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/contributing/adding-a-vectorstore.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Adding a vector store: Implementation Steps."
relates_to: ["bifrost-contributing-adding-a-vectorstore"]
---

# Adding a vector store

> Source: https://docs.getbifrost.ai/contributing/adding-a-vectorstore.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Adding a vector store: Implementation Steps.

## Implementation Steps

1. Add a new constant to the `VectorStoreType` in `store.go`.
2. Define a configuration struct in your new database file that contains all connection parameters (host, API keys, timeout settings, etc.).
3. Create a store struct that holds the database client, configuration, and logger.
4. Implement all methods from the `VectorStore` interface:
   * Connection and health checks (`Ping`)
   * Namespace/collection management (`CreateNamespace`, `DeleteNamespace`)
   * Single and batch retrieval (`GetChunk`, `GetChunks`)
   * Filtered queries (`GetAll` with pagination)
   * Similarity search (`GetNearest`)
   * Add/update operations (`Add`)
   * Delete operations (`Delete`, `DeleteAll`)
   * Cleanup (`Close`)
5. Implement query translation logic to convert the generic `Query` type to your database's native filter format.
6. Create a constructor function that initializes the database client and validates connectivity.
7. Update the `NewVectorStore` factory function in `store.go` to handle your new database type.
8. Update the `Config` struct's `UnmarshalJSON` method in `store.go` to properly parse your configuration.

## Query translation

Each vector database has its own query syntax. You'll need to implement functions to translate the generic `Query` type to your database's format. For example:

* Weaviate uses GraphQL-style filters
* Redis uses FT.SEARCH query syntax

Study the existing implementations (`buildWeaviateFilter`, `buildRedisQuery`) for patterns to follow.

## Error Handling

Make sure to properly handle errors during:

* Database connection establishment
* Client initialization and authentication
* Query execution (especially for complex similarity searches)
* Namespace creation and deletion
* Connection cleanup

## Testing Considerations

* Test all `VectorStore` interface methods with your backend
* Verify similarity search returns results in the correct order
* Test filtering with various query operators (Equal, GreaterThan, ContainsAny, etc.)
* Ensure pagination works correctly with cursors
* Test batch operations with different sizes
* Verify namespace isolation (data from one namespace doesn't leak to another)
* Consider performance benchmarks for large-scale vector operations

## Getting Help

If you need help, please reach out to the Bifrost team on [Discord](https://discord.gg/exN5KAydbU).

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
