---
title: "Plans & Currency"
category: general
audience: agent
tags: ["codeburn"]
source_url: https://codeburn.app/docs/plans
last_reviewed: 2026-11-25
verified_against: "codeburn.app/docs snapshot 2026-10-12"
task: "Use Plans & Currency."
relates_to:
---

# Plans & Currency

> Source: https://codeburn.app/docs/plans · Verified against: codeburn.app/docs snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Plans & Currency.

Track subscription spend and display costs in your local currency.

## Subscription Plans

Track API-equivalent cost against your subscription plan. The dashboard shows a progress bar of spend against your plan price. For the live 5-hour, weekly and monthly limits a provider applies, see [Quotas](by-subject/codeburn/general/codeburn-quotas.md).

```
codeburn plan set claude-max     # $200/month
codeburn plan set claude-pro     # $20/month
codeburn plan set custom --monthly-usd 150 --provider claude
codeburn plan set custom --credits 3000 --provider copilot
codeburn plan set claude-max --reset-day 15
codeburn plan set none           # disable plan view
codeburn plan                    # show current
codeburn plan reset              # remove config
```

| Preset | Plan | Monthly |
| --- | --- | --- |
| claude-pro | Claude Pro | $20 |
| claude-max-5x | Claude Max 5x | $100 |
| claude-max | Claude Max 20x | $200 |
| cursor-pro | Cursor Pro | $20 |
| supergrok | SuperGrok | $30 |
| supergrok-heavy | SuperGrok Heavy | $300 |
| copilot-pro | Copilot Pro | 1,500 AI credits |
| copilot-pro-plus | Copilot Pro+ | 7,000 AI credits |
| copilot-max | Copilot Max | 20,000 AI credits |
| google-ai-pro | Google AI Pro (Antigravity) | $19.99 |
| google-ai-ultra-5x | Google AI Ultra 5x (Antigravity) | $99.99 |
| google-ai-ultra-20x | Google AI Ultra 20x (Antigravity) | $199.99 |

--provider scopes a plan to one of all, claude, codex, cursor, grok, copilot or antigravity. --reset-day sets the day of the month the plan resets (1 to 28, default 1). Copilot plans count AI credits (one credit is $0.01), so a custom Copilot plan takes --credits instead of --monthly-usd. Google AI plans cover Antigravity, the only local tool they apply to.

Presets use publicly stated plan prices. They do not model exact token allowances, because vendors do not publish precise consumer-plan limits. A flat subscription you use past its price reads as API value ("2.4x your plan's price in API value"), not as an overage bill.

## Currency

Display costs in any of 162 ISO 4217 currencies. Exchange rates fetched from [Frankfurter](https://www.frankfurter.app/) (European Central Bank data, free, no API key) and cached for 24 hours.

```
codeburn currency GBP            # British Pounds
codeburn currency AUD            # Australian Dollars
codeburn currency JPY            # Japanese Yen
codeburn currency                # show current
codeburn currency --reset        # back to USD
```

Config stored at ~/.config/codeburn/config.json. The currency setting applies everywhere: dashboard, status bar, menu bar, CSV/JSON exports, and JSON API output.
