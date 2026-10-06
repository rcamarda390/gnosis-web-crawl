---
title: "Migrating from LiteLLM: How credentials are resolved"
category: migration-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/migration-guides/litellm.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Migrating from LiteLLM: How credentials are resolved."
relates_to: ["bifrost-migration-guides-litellm", "bifrost-migration-guides-litellm-2", "bifrost-migration-guides-litellm-4"]
---

# Migrating from LiteLLM

> Source: https://docs.getbifrost.ai/migration-guides/litellm.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Migrating from LiteLLM: How credentials are resolved.

## How credentials are resolved

The LiteLLM management API masks secrets: `/credentials` shows values like `os****KE` and `/model/info` omits the `api_key` entirely. The tool therefore reads real credential material from two unredacted sources:

* **`config.yaml`** - `credential_list` and `model_list` entries carry plaintext values: environment references like `os.environ/FOO` and literal keys.
* **The LiteLLM Postgres database** (`LITELLM_CredentialsTable`, `LITELLM_ProxyModelTable`) - values are encrypted with the salt key and decrypted by the tool using `LITELLM_SALT_KEY`.

Credential values map onto Bifrost key values as follows:

| LiteLLM value | Bifrost key value | Meaning |
| - | - | - |
| `os.environ/OPENAI_API_KEY` | `env.OPENAI_API_KEY` | Resolved from the environment at runtime |
| `sk-abc...` (literal) | `sk-abc...` | Stored as a literal value |

<Warning>
  For environment-reference keys (`env.FOO`), the tool migrates the **reference**, not the resolved value. The corresponding environment variables must be set wherever Bifrost runs.
</Warning>

***

## Budgets and rate limits

| LiteLLM | Bifrost | Notes |
| - | - | - |
| `max_budget` | `budgets[].max_limit` | Omitted when `<= 0` (LiteLLM "no cap"). |
| `budget_duration` | `budgets[].reset_duration` | `mo` → `M`; other units (`s`, `m`, `h`, `d`, `w`) are identical. |
| `max_budget` with no duration | `reset_duration: MAX_BUDGET_PERIOD` | Defaults to `10Y`. |
| `tpm_limit` | `rate_limit.token_max_limit` | Reset window `1m`. |
| `rpm_limit` | `rate_limit.request_max_limit` | Reset window `1m`. |

When the same actual model appears in multiple LiteLLM deployments, their model-level limits are folded into a single Bifrost model config using the lowest limit per dimension.

## Provider name normalization

LiteLLM provider slugs are normalized to Bifrost standard provider names:

| LiteLLM | Bifrost |
| - | - |
| `vertex_ai`, `vertex_ai_beta` | `vertex` |
| `hosted_vllm` | `vllm` |
| `ollama_chat` | `ollama` |
| `cohere_chat` | `cohere` |
| `text-completion-openai` | `openai` |
| `azure_ai` | `azure` |
| `fireworks_ai` | `fireworks` |

## Models and providers that are skipped

* **Partial wildcards** (e.g. `openai/gpt-4*`) are not representable in Bifrost and are skipped.
* **Unsupported or unresolvable providers** (including provider globs like `*/...`) are skipped and reported.
* **Custom `api_base` on an unsupported base provider** (anything outside `openai`, `anthropic`, `gemini`, `bedrock`) is skipped.
* **Deployments with no resolvable credential** skip key creation but still create a model config for rate limits.

<Note>
  Bifrost has no organization-level model gates. Any model restriction a LiteLLM organization imposes is folded onto the virtual keys that belong to it, mirroring LiteLLM's layered enforcement (a request must satisfy the key, team, and org restrictions).
</Note>

## Ownership and links

* A team inside a LiteLLM organization is linked to the migrated customer (resolved via the org alias). If the customer cannot be resolved, the team is created unlinked and a warning is logged.
* A user is linked to the Bifrost teams matching its LiteLLM team memberships. Unresolvable links are warned and skipped.
* A virtual key's owner resolves to a Bifrost **team** (preferred) or **customer** - the two are mutually exclusive. If the owner cannot be resolved, the VK is created unlinked.

***

## Provider compatibility

Bifrost natively supports the standard providers that also exist in LiteLLM, applying the [name normalization](#provider-name-normalization) above. These include `anthropic`, `azure`, `bedrock`, `cerebras`, `cohere`, `elevenlabs`, `fireworks`, `gemini`, `groq`, `huggingface`, `mistral`, `nebius`, `ollama`, `openai`, `openrouter`, `perplexity`, `replicate`, `runway`, `vertex`, `vllm`, and `xai`.

LiteLLM also supports many OpenAI-compatible providers that are not Bifrost standard providers (for example `deepseek`, `together_ai`, `sambanova`, `nvidia_nim`, `moonshot`, `hyperbolic`). These can generally be modeled as Bifrost custom providers with the `openai` base provider and the provider's OpenAI-compatible base URL.

***
