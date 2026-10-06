---
title: "GitHub Copilot: 3. List Models"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/github-copilot.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use GitHub Copilot: 3. List Models."
relates_to: ["bifrost-providers-supported-providers-github-copilot", "bifrost-providers-supported-providers-github-copilot-2"]
---

# GitHub Copilot

> Source: https://docs.getbifrost.ai/providers/supported-providers/github-copilot.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitHub Copilot: 3. List Models.

## 3. List Models

```bash theme={null}
curl http://localhost:8080/v1/models?provider=github-copilot
```

Returns what your plan and organization policy actually allow, which may be narrower than
GitHub's published catalog.

***

## 4. Cost tracking

<Warning>
  **Bifrost logs \$0 for every Copilot request today.** No `github-copilot` pricing rows exist
  in the Bifrost datasheet, so there is nothing for the cost engine to apply. That is a
  reporting gap, not free usage: GitHub still bills you.
</Warning>

Copilot bills **GitHub AI Credits** at 1 credit = \$0.01, converted from token counts at
per-model rates. The rate card is per model and covers input, output and cached-input
tokens, with some models (the GPT-5.6 family, and Anthropic models) adding a separate
cache-write cost. Code completions and next edit suggestions are not billed in credits at
all. Separately, subscribers who stayed on a legacy annual plan are still billed in premium
requests rather than credits.

Bifrost's cost engine can express that shape: `input_cost_per_token`,
`output_cost_per_token`, `cache_read_input_token_cost` and `cache_creation_input_token_cost`
map onto GitHub's four token categories, so no new pricing field is needed. What is missing
is the data. Until per-model rows are published, or you add
<u>[custom pricing](/providers/custom-pricing)</u> for the models you use, cost stays \$0.

See <u>[Models and pricing for GitHub Copilot](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing)</u>
for the current per-model rate card.

***

## 5. Troubleshooting

Every Copilot error from Bifrost is prefixed `github copilot:` and names the field to change.

| Message mentions | Fix |
| - | - |
| rejected the App JWT (401) | `app_id` does not match the App owning `private_key`, the key was rotated, or this host's clock has drifted. Bifrost logs a warning when it detects drift over thirty seconds. |
| cannot mint installation tokens (403) | The credentials belong to an OAuth app or a personal access token, not a GitHub App. |
| installation ... was not found (404) | The App is not installed on that account, or `installation_id` belongs to a different App. |
| repository\_id ... not one this installation can access (422) | Use a repository ID the installation actually covers. |
| organization does not support GitHub App installation authentication (401) | An organization owner must enable Copilot requests from GitHub App installations. |
| lacks the Copilot Requests permission or All repositories access (403) | Re-approve the App's permissions, and widen the installation to All repositories. |
| refusing to use the Copilot host GitHub returned | Only on GitHub Enterprise. Bifrost will not fall back to the public Copilot host, because that would send your prompts outside your instance. |

Every Copilot setup fault blocks fallbacks. That covers auth failures from GitHub (a revoked
credential, a policy excluding a model) and configuration faults Bifrost catches itself
before any request goes out: missing credentials, a non-numeric installation ID, a private
key that will not parse, an implausible token expiry.

All of them mean the same thing, and quietly draining that traffic onto another paid
provider is the wrong outcome: you would be billed elsewhere for a request you asked Copilot
to serve, and the setup mistake would never surface.

Rate limits and server errors are transient rather than faults, so those still fall back
normally.

## 5. Troubleshooting (cont. 1)

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
