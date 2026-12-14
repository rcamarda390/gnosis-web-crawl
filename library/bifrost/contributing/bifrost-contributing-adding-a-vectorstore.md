---
title: "Adding a vector store"
category: contributing
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/contributing/adding-a-vectorstore.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Adding a vector store."
relates_to:
  - by-subject/bifrost/contributing/bifrost-contributing-adding-a-vectorstore-2.md
---

# Adding a vector store

> Source: https://docs.getbifrost.ai/contributing/adding-a-vectorstore.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Adding a vector store.

> Learn how to contribute a backend for the vector store in Bifrost

The Vector store in Bifrost is designed to be extensible, allowing support for different vector database backends. This guide outlines the philosophy, architecture, and steps to add support for a new vector database.

This guide will help you add a new custom backend for the vector store. Currently, Bifrost supports Weaviate, Redis (and Valkey-compatible stores), Qdrant, Pinecone, pgvector, and the in-process Chromem store.

## Setup

We assume you have some idea about how Bifrost works and you have already [set up bifrost for local development](by-subject/bifrost/contributing/bifrost-contributing-setting-up-repo.md).

## Architecture

The system is built around a few key components:

1. VectorStore Interface: This is the heart of the system. It defines all the methods required for vector operations including namespace management, similarity search, CRUD operations, and filtering (e.g., CreateNamespace, GetNearest, Add, Delete). Any valid store must implement this interface.
2. Database-Specific Stores: Unlike relational stores, vector databases have unique characteristics. Each implementation (e.g., WeaviateStore, RedisStore) uses the native client library for that database to provide optimal performance.
3. Configuration Structs: Each database type has its own configuration struct (e.g., WeaviateConfig, RedisConfig) that defines connection details and database-specific settings.
4. Query Abstraction: The Query type provides a common way to express filters across different backends, with each implementation translating to its native query language.

## Vector store structure

The vector store is used for semantic search and similarity matching in Bifrost. This enables features like RAG (Retrieval-Augmented Generation) and intelligent document retrieval. Bifrost exposes a single interface (VectorStore) for all vector operations.

Any custom backend for vector store should implement the VectorStore interface. The interface is defined in [vectorstore/store.go](https://github.com/maximhq/bifrost/blob/main/framework/vectorstore/store.go).

## Key interface methods

The VectorStore interface includes methods for:

* Namespace Management: Create and delete namespaces (collections/indices)
* Health Checks: Ping to verify connectivity
* Data Operations: Add, get, and delete vector embeddings with metadata
* Similarity Search: Find nearest neighbors using vector similarity
* Filtering: Query with metadata filters and pagination
* Batch Operations: Retrieve or delete multiple items efficiently

## Using native clients

Unlike the config and log stores which use GORM, vector stores use native database clients. This is because:

* Vector databases have specialized APIs optimized for similarity search
* Each database has unique features (e.g., Weaviate's GraphQL, Redis's vector syntax)
* Performance is critical for vector operations

You should use the official Go client library for your target vector database.

## Conventions

When adding a new database, please follow these conventions:

## File Placement

* The main interface and factory method are in framework/vectorstore/store.go.
* Create a new file for your database implementation, named after the database (e.g., framework/vectorstore/pinecone.go).

## Naming Conventions

* Define a constant for your database type in store.go following the pattern VectorStoreType[DatabaseName] (e.g., VectorStoreTypeWeaviate).
* Name your config struct as [DatabaseName]Config (e.g., WeaviateConfig).
* Name your store struct as [DatabaseName]Store (e.g., WeaviateStore).
* Name your constructor function as new[DatabaseName]Store (e.g., newWeaviateStore).
