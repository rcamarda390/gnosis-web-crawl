---
title: "Quick Start: Example Configs"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Quick Start: Example Configs."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-2.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-4.md
---

# Quick Start

> Source: https://docs.getbifrost.ai/deployment-guides/config-json.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Quick Start: Example Configs.

## Example Configs

Ready-to-use reference configurations from the [examples/configs](https://github.com/maximhq/bifrost/tree/main/examples/configs) directory on GitHub:

> [accordion] Minimal / File-only
>
> | Example | Description |
> | - | - |
> | [noconfigstorenologstore](https://github.com/maximhq/bifrost/blob/main/examples/configs/noconfigstorenologstore/config.json) | Bare-minimum file-only mode - no database, no UI, providers loaded from file |
> | [partial](https://github.com/maximhq/bifrost/blob/main/examples/configs/partial/config.json) | SQLite config store with a minimal provider setup |
> | [v1compat](https://github.com/maximhq/bifrost/blob/main/examples/configs/v1compat/config.json) | "version": 1 for v1.4.x array semantics (empty = allow all) |

## Example Configs (cont. 1)

> [accordion] Storage
>
> | Example | Description |
> | - | - |
> | [withconfigstore](https://github.com/maximhq/bifrost/blob/main/examples/configs/withconfigstore/config.json) | SQLite config store (Web UI enabled) |
> | [withconfigstorelogsstorepostgres](https://github.com/maximhq/bifrost/blob/main/examples/configs/withconfigstorelogsstorepostgres/config.json) | PostgreSQL for both config store and logs store |
> | [withlogstore](https://github.com/maximhq/bifrost/blob/main/examples/configs/withlogstore/config.json) | SQLite logs store |
> | [withobjectstorages3](https://github.com/maximhq/bifrost/blob/main/examples/configs/withobjectstorages3/config.json) | S3 object storage offload for logs |
> | [withobjectstoragegcs](https://github.com/maximhq/bifrost/blob/main/examples/configs/withobjectstoragegcs/config.json) | GCS object storage offload for logs |
> | [withobjectstorageazure](https://github.com/maximhq/bifrost/blob/main/examples/configs/withobjectstorageazure/config.json) | Azure Blob Storage offload for logs using a connection string |
> | [withvectorstoreweaviate](https://github.com/maximhq/bifrost/blob/main/examples/configs/withvectorstoreweaviate/config.json) | Weaviate vector store (with [docker-compose](https://github.com/maximhq/bifrost/blob/main/examples/configs/withvectorstoreweaviate/docker-compose.yml)) |

> [accordion] Semantic Cache
>
> | Example | Description |
> | - | - |
> | [withsemanticcache](https://github.com/maximhq/bifrost/blob/main/examples/configs/withsemanticcache/config.json) | Semantic cache backed by Weaviate |
> | [withsemanticcachevalkey](https://github.com/maximhq/bifrost/blob/main/examples/configs/withsemanticcachevalkey/config.json) | Semantic cache backed by Valkey / Redis |
