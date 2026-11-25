---
title: "Quotas: Peak and off-peak hours"
category: general
audience: agent
tags: ["codeburn"]
source_url: https://codeburn.app/docs/quotas
last_reviewed: 2026-11-25
verified_against: "codeburn.app/docs snapshot 2026-10-12"
task: "Use Quotas: Peak and off-peak hours."
relates_to:
  - by-subject/codeburn/general/codeburn-quotas.md
---

# Quotas

> Source: https://codeburn.app/docs/quotas · Verified against: codeburn.app/docs snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Quotas: Peak and off-peak hours.

## Peak and off-peak hours

Two vendors charge less outside their peak hours. When a period has usage on their own first-party routes, codeburn models adds a Peak / Off-peak column that splits the cost between the two windows.

| Route | Peak hours | Off-peak |
| --- | --- | --- |
| DeepSeek Harness (DeepSeek API) | Monday to Friday, 01:00 to 04:00 and 06:00 to 10:00 UTC, except Chinese public holidays | Billed at half the rate |
| ZCode (Z.ai GLM Coding Plan) | Monday to Friday, 14:00 to 18:00 Singapore time | Plan credits count at half the rate |

The split only shows where usage ran. CodeBurn does not reprice it: the vendor applies the discount on its own bill. The same models through a gateway such as OpenRouter are not split, because a gateway charges the same price all day.
