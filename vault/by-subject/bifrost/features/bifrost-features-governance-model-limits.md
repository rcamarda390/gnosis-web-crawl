---
title: "Model Limits"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/model-limits.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Model Limits."
relates_to: ["bifrost-features-governance-model-limits-2"]
---

# Model Limits

> Source: https://docs.getbifrost.ai/features/governance/model-limits.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Model Limits.

> Set budget and rate limits at the model level — globally or per virtual key, optionally filtered to a specific provider — from a single unified interface.

## Overview

Model limits let you enforce spending caps and rate limits keyed on a specific model (or all models), an optional provider, and a **scope** that determines who the limit applies to.

They are the unified control plane for all model-level governance in Bifrost:

* **Global provider budgets** — cap what OpenAI (or any provider) can spend across all traffic
* **Virtual key top-level budgets** — limit how much a specific virtual key can spend across all its providers
* **Virtual key per-provider budgets** — limit what a virtual key can spend on a single provider
* **Per-model limits** — enforce fine-grained caps on individual models for any of the above scopes

<Note>
  The `access_profile` scope is available in Bifrost Enterprise. Support for **customer** and **team** scopes is coming soon.
</Note>

***

## Scope system

Every model limit has a **scope** that determines the audience it applies to.

| Scope | Who it applies to | Scope Target required? | Created how? |
| - | - | - | - |
| `global` | All traffic through Bifrost | No | By you |
| `virtual_key` | All requests made with a specific virtual key | Yes — the virtual key ID | By you |
| `user` | All requests made by a specific user (Enterprise only) | Yes — the user | Created for you when a profile sets a per-model budget |

**Scope + model name combinations:**

| model\_name | provider | scope | What it governs |
| - | - | - | - |
| `*` (All Models) | `openai` | `global` | Global OpenAI provider budget |
| `*` (All Models) | *(none)* | `virtual_key` | That VK's top-level cross-provider budget |
| `*` (All Models) | `anthropic` | `virtual_key` | That VK's Anthropic-only budget |
| `gpt-4o` | `openai` | `global` | Hard cap on gpt-4o usage across all traffic |
| `claude-3-5-sonnet-20241022` | *(none)* | `virtual_key` | Per-VK cap on a specific model |

***

## Configuration

<Tabs>
  <Tab title="Web UI">
    Navigate to **Budget & Limits → Model Limits** in the Bifrost dashboard.

    ### Table view

    The table shows all configured model limits with their current usage. Use the toolbar to find what you need:

    * **Search** — filter by model name
    * **Scope** dropdown — narrow to `Global`, `Virtual Key`, or `User`. `User` covers both limits set on a user directly and those that came from their access profile.
    * **Provider** dropdown — show only limits for a specific provider

    The **Scope Target** column links directly back to the parent entity (e.g. clicking a virtual key badge takes you to that VK).

    <img src="https://mintlify.s3.us-west-1.amazonaws.com/bifrost/media/ui-model-limits-table.png" alt="Model Limits Table" />

    ### Adding a model limit

    Click **Add Model Limit** to open the configuration sheet.

    1. **Provider** — select a specific provider or leave as *All Providers*
    2. **Model Name** — search and select a model, or pick *All Models* to cover every model for the chosen provider/scope
    3. **Scope** — choose `Global` or `Virtual Key` or `User`
    4. **Scope Target** — appears when scope is `Virtual Key`; select the target virtual key
    5. **Budget** — add one or more budget lines, each with a dollar cap and reset duration. Multiple budgets per limit are supported (e.g. `$50/day` + `$500/month`).
    6. **Rate Limits** — optionally set token and/or request limits with their own reset durations

    Click **Create Limit** to save.

    <img src="https://mintlify.s3.us-west-1.amazonaws.com/bifrost/media/ui-model-limits-sheet.png" alt="Model Limit Sheet" />

    <Note>
      Model name and scope are locked after creation. To change them, delete the limit and recreate it.
    </Note>
  </Tab>

  <Tab title="API">
    ### List model limits

    ```bash theme={null}
    curl "http://localhost:8080/api/governance/model-configs" \
      -H "Content-Type: application/json"
    ```
