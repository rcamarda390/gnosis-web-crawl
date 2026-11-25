---
title: "Local & Proxy Pricing"
category: general
audience: agent
tags: ["codeburn"]
source_url: https://codeburn.app/docs/proxy-pricing
last_reviewed: 2026-11-25
verified_against: "codeburn.app/docs snapshot 2026-10-12"
task: "Use Local & Proxy Pricing."
relates_to:
---

# Local & Proxy Pricing

> Source: https://codeburn.app/docs/proxy-pricing · Verified against: codeburn.app/docs snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Local & Proxy Pricing.

Three commands for models CodeBurn cannot price from the public tables.

## Which One Do I Need?

| Situation | Command |
| --- | --- |
| The model has real rates, but they are wrong or missing (private deployment, custom endpoint, a LiteLLM proxy with its own price list) | price-override |
| The model is free to run locally and you want credit for what it avoided | model-savings |
| A project is routed through a subscription-backed proxy, so its API-rate cost is not money you pay | proxy-path |
| The model name simply does not match a known one | [model-alias](by-subject/codeburn/general/codeburn-model-aliases.md) |

## price-override

Set exact rates for a model. All rates are USD per 1,000,000 tokens.

```
codeburn price-override my-model --input 0.27 --output 1.10
codeburn price-override my-model --input 0.27 --output 1.10 \
  --cache-read 0.03 --cache-creation 0.34
codeburn price-override --list
codeburn price-override --remove my-model
```

| Flag | Description |
| --- | --- |
| --input <usd-per-1M> | Input token price (required) |
| --output <usd-per-1M> | Output token price (required) |
| --cache-read <usd-per-1M> | Cache-read token price |
| --cache-creation <usd-per-1M> | Cache-creation token price |
| --list | List configured overrides |
| --remove <model> | Remove an override |
| --format <format> | text or json |

## model-savings

Map a local model to a paid baseline. The local call still costs $0 — actual cost is untouched — but CodeBurn also reports what the same tokens would have cost on the baseline.

```
codeburn model-savings "llama3.1:8b" gpt-4o
codeburn model-savings --list
codeburn model-savings --remove "llama3.1:8b"
```

If the same model also has a model alias, savings win: the call is treated as $0 actual cost and the baseline is used only for the counterfactual. The command warns you when that overlap exists.

## proxy-path

Mark a project directory as routed through a subscription-backed LLM proxy (for example Claude Code running over GitHub Copilot). Sessions whose canonical path is under it keep their full API-rate cost as the would-be figure, but that amount is reported as subscription-covered so the report can show net out-of-pocket. API-key sessions elsewhere are untouched.

```
codeburn proxy-path /Users/me/work/copilot-repo
codeburn proxy-path --list
codeburn proxy-path --remove /Users/me/work/copilot-repo
```

The path must be an absolute project directory; the filesystem root is rejected as too broad. Matching is done against the session's recorded working directory, on a path segment boundary; matching is case-insensitive on macOS and Windows, case-sensitive on Linux.

## Storage

All three write to ~/.config/codeburn/config.json (as priceOverrides, localModelSavings, and proxyPaths) and print the config path after every change. All three support --list and --remove.
