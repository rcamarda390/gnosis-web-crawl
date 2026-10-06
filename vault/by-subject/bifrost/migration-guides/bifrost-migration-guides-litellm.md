---
title: "Migrating from LiteLLM"
category: migration-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/migration-guides/litellm.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Migrating from LiteLLM."
relates_to: ["bifrost-migration-guides-litellm-2"]
---

# Migrating from LiteLLM

> Source: https://docs.getbifrost.ai/migration-guides/litellm.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Migrating from LiteLLM.

> Automatically migrate models, keys, organizations, teams, users, and virtual keys from a LiteLLM proxy to Bifrost.

## Overview

The LiteLLM migration tool reads the entities from a running LiteLLM proxy and recreates them in Bifrost through the management API. It is a one-time, operator-run migration: point it at your LiteLLM deployment and your Bifrost gateway, and it will provision the equivalent providers, keys, governance entities, and virtual keys.

It is distributed as an npx package:

```bash theme={null}
npx @maximhq/bifrost-migration-cli
```

* Read from LiteLLM APIs - reads from the LiteLLM management API, the LiteLLM `config.yaml`, and (optionally) the LiteLLM Postgres database. Both files and the database are needed because the management API masks secrets.
* **Dry-run first** - set `DRY_RUN=1` to print a full migration plan and report without writing anything to Bifrost.
* **Idempotent** - re-running is safe. Entities that already exist (HTTP 409) are treated as success, and custom-provider names are deterministic.
* **Fault tolerant** - a single bad record is logged and counted, but does not abort the rest of the migration.

<Note>
  This page covers the data migration tool, which moves your LiteLLM configuration and governance entities into Bifrost. If you instead want to keep using the LiteLLM SDK and point it at Bifrost, see the [LiteLLM SDK integration](/integrations/litellm-sdk).
</Note>

***

## What gets migrated

The tool migrates five entity types. They are processed in dependency order so that owner links resolve correctly:

| Order | LiteLLM source | Bifrost target | Notes |
| - | - | - | - |
| 1 | Model deployments | Providers, provider keys, global model configs | Resolves credentials, structured Azure/Bedrock/Vertex creds, vllm/ollama per-key URLs, and custom providers |
| 2 | Organizations | Customers | `organization_alias` becomes name |
| 3 | Teams | Teams | Linked to the migrated customer via the org alias |
| 4 | Internal users | Users + team memberships | Email required |
| 5 | Virtual keys | Virtual keys | Owner is a team **or** customer; model allow-lists folded onto the VK |

Models are migrated first so that virtual keys can attach to concrete provider keys by ID. Organizations are migrated before teams (a team links to its customer), and teams before users (a user links to its teams).

***

## Prerequisites

<Steps>
  <Step title="A running LiteLLM proxy">
    You need the proxy URL and its admin/master key. To migrate encrypted secrets (model credentials stored in the database), you also need the LiteLLM `config.yaml` path and, for database-stored deployments, the Postgres connection URL and the salt key used to encrypt them.
  </Step>

  <Step title="A running Bifrost gateway">
    Bifrost must be reachable with its management API enabled. You need the gateway URL and a Bifrost API key with permission to create providers, keys, and governance entities.
  </Step>

  <Step title="Node.js">
    Required to run the tool via `npx`.
  </Step>
</Steps>

<Info>
  The migration only **reads** from LiteLLM. It never modifies your LiteLLM deployment.
</Info>

***
