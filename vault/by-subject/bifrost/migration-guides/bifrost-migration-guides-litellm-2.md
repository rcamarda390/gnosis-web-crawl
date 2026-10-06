---
title: "Migrating from LiteLLM: Configuration"
category: migration-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/migration-guides/litellm.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Migrating from LiteLLM: Configuration."
relates_to: ["bifrost-migration-guides-litellm", "bifrost-migration-guides-litellm-3"]
---

# Migrating from LiteLLM

> Source: https://docs.getbifrost.ai/migration-guides/litellm.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Migrating from LiteLLM: Configuration.

## Configuration

The tool is configured entirely through environment variables.

| Variable | Required | Default | Description |
| - | - | - | - |
| `LITELLM_URL` | Yes | — | Base URL of the LiteLLM proxy (e.g. `http://localhost:4000`). |
| `LITELLM_MASTER_KEY` | Yes | — | LiteLLM admin/master key used to read entities from the management API. |
| `LITELLM_CONFIG` | Yes | — | Path to the LiteLLM `config.yaml`. Read directly for unredacted credential references (env refs and literals). |
| `BIFROST_URL` | Yes | — | Base URL of the Bifrost gateway (e.g. `http://localhost:8080`). |
| `BIFROST_API_KEY` | Yes | — | Bifrost API key (sent as a bearer token) for the management API. |
| `LITELLM_DB_URL` | No | — | LiteLLM Postgres connection URL. Needed to decrypt credentials and budgets for deployments stored in the database. Omit if all models live in `config.yaml`. |
| `LITELLM_SALT_KEY` | No | `LITELLM_MASTER_KEY` | Salt key used to decrypt database-stored secrets. Falls back to the master key when unset. |
| `DEFAULT_PROVIDER` | No | `openai` | Provider assumed for a bare model name with no prefix and no `custom_llm_provider` (mirrors LiteLLM's own default). |
| `MAX_BUDGET_PERIOD` | No | `10Y` | Reset window applied to a budget that has a spend cap but no `budget_duration`. LiteLLM allows never-resetting budgets; Bifrost requires a window, so this long default stands in for "effectively never". |
| `DRY_RUN` | No | `0` | Set to `1` to plan and report without writing to Bifrost. |

***

## Running the migration

<Steps>
  <Step title="Set the environment variables">
    ```bash theme={null}
    export LITELLM_URL="http://localhost:4000"
    export LITELLM_MASTER_KEY="sk-1234"
    export LITELLM_CONFIG="/path/to/litellm/config.yaml"

    # Only when models are stored in the LiteLLM database:
    export LITELLM_DB_URL="postgresql://user:pass@localhost:5432/litellm"
    export LITELLM_SALT_KEY="your-litellm-salt-key"

    export BIFROST_URL="http://localhost:8080"
    export BIFROST_API_KEY="your-bifrost-api-key"
    ```
  </Step>

  <Step title="Run a dry run and review the plan">
    ```bash theme={null}
    DRY_RUN=1 npx @maximhq/bifrost-migration-cli
    ```

    This prints what would be created and a report of everything that could not be carried over faithfully (skipped providers, unmapped models, dropped fields). Sample output:

    ```text theme={null}
    fetched 12 model deployment(s) from LiteLLM; resolved 3 named credential(s) and 12 deployment param set(s)
    PLAN provider "openai" (custom=false, base_url=""): 1 key(s)
           key "openai/OPENAI_API_KEY" models=[*]
    PLAN model config source="gpt-4o" provider="openai" model="gpt-4o" budgets=1 rateLimit=true
    dry-run: 4 provider(s), 6 model config(s) planned, no writes performed
    REPORT skipped providers (1):
      - cohere (custom api_base is not supported for model "cohere/command-r")
    ```
  </Step>

  <Step title="Run the migration">
    Once the plan looks correct, run without `DRY_RUN`:

    ```bash theme={null}
    npx @maximhq/bifrost-migration-cli
    ```

    The tool logs each write with an `OK` / `FAIL` / `SKIP` / `WARN` prefix and a per-entity summary:

## Running the migration (cont. 1)

    ```text theme={null}
    OK   provider "openai" (custom=false, base_url="")
    OK   key "openai/OPENAI_API_KEY" (models=[*])
    OK   org "org-123" -> customer "Acme"
    OK   team "team-abc" -> team "Platform" (customer=true)
    OK   user "alice@acme.com" -> "usr_..."
    OK   vkey "prod-key" (owner=team:Platform, providers=2)
    done: 4 provider(s), 5 key(s), 6 model config(s) written, 0 failed
    ```
  </Step>

  <Step title="Verify in Bifrost">
    Check the migrated entities in the Bifrost UI or via the management API - providers and keys, customers, teams, users, and virtual keys. Pay attention to any `REPORT` and `WARN` lines from the run (see [Mapping details and limitations](#mapping-details-and-limitations)).
  </Step>
</Steps>

***
