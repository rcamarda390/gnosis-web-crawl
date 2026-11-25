---
title: "Configuration"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/configuration.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Configuration."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-configuration-2.md
---

# Configuration

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/configuration.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Configuration.

## Currency

```bash
codeburn currency GBP          # set to British Pounds
codeburn currency AUD          # set to Australian Dollars
codeburn currency JPY          # set to Japanese Yen
codeburn currency CNY          # set to Chinese Yuan
codeburn currency RON          # set to Romanian Leu
codeburn currency              # show current setting
codeburn currency --reset      # back to USD
```

Any [ISO 4217 currency code](https://en.wikipedia.org/wiki/ISO_4217#List_of_ISO_4217_currency_codes) is supported (162 currencies). Exchange rates fetched from [Frankfurter](https://www.frankfurter.app/) (European Central Bank data, free, no API key) and cached for 24 hours. Config stored at ~/.config/codeburn/config.json. The currency setting applies everywhere: dashboard, status bar, menu bar, CSV/JSON exports, and JSON API output.

## Model aliases

If you see $0.00 for some models, the model name reported by your provider does not match any entry in the LiteLLM pricing data. This commonly happens when using a proxy that rewrites model names.

```bash
codeburn model-alias "my-proxy-model" "claude-opus-4-6"   # add alias
codeburn model-alias --list                                # show configured aliases
codeburn model-alias --remove "my-proxy-model"             # remove alias
```

Aliases are stored in ~/.config/codeburn/config.json and applied at runtime before pricing lookup. The target name can be anything in the [LiteLLM model list](https://github.com/BerriAI/litellm/blob/main/model_prices_and_context_window.json) or a canonical name from the fallback table (e.g. claude-sonnet-4-6, claude-opus-4-5, gpt-4o). Built-in aliases ship for known proxy model name variants. User-configured aliases take precedence over built-ins.

## Local models, custom prices, and proxies

```bash
codeburn price-override my-model --input 0.27 --output 1.10   # USD per 1M tokens
codeburn model-savings "llama3.1:8b" gpt-4o                   # local model, counted as savings
codeburn model-flat-rate auto-genius                          # subscription SKU, $0 is correct
codeburn proxy-path ~/work/copilot-repo                       # subscription-covered project
```

price-override sets exact rates for any model (input, output, cache read, cache creation), useful for private deployments or models LiteLLM prices wrong. model-savings maps a free local model to a paid baseline: the local calls stay $0, and the dashboard shows what the same tokens would have cost on the baseline. model-flat-rate marks a subscription-billed product SKU so the unpriced warning stays quiet and model-alias is not suggested — aliasing those ids invents spend. --remove also opts out of a built-in SKU. proxy-path marks a project routed through a subscription-backed proxy (e.g. Claude Code over GitHub Copilot), so its API-rate cost is reported as subscription-covered and your net out-of-pocket stays honest. All four support --list and --remove.

```bash
codeburn price-discount set claude 20                  # 20% off calculated Claude Code costs
codeburn price-discount set claude-opus-4-8:output 30  # one model's output tokens
codeburn price-discount list                           # or: price-discount remove <scope>
```

## Local models, custom prices, and proxies (cont. 1)

On an enterprise agreement you pay a percentage off list price. price-discount takes that percentage off every cost CodeBurn calculates from tokens, after long-context tiers and fast or flex rates, so the discount follows LiteLLM's list prices as they change. A scope is a provider id (as in --provider), a model id, or a model id and token kind (input, output, cacheWrite, cacheRead); the most specific scope wins. Costs a tool recorded itself and subscription-included calls are left as they are. codeburn models shows the effective discount per row, and export records carry listCost. Discounts are stored under discounts in ~/.config/codeburn/config.json and apply to all history, not from a date. Optimize findings and savings estimates use list prices.
