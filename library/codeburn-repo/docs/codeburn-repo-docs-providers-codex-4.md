---
title: "Codex: Credit-metered plans (Business, Edu, Enterprise on flexible pricing) (cont. 1)"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/codex.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Codex: Credit-metered plans (Business, Edu, Enterprise on flexible pricing) (cont. 1)."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-codex.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-codex-3.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-codex-5.md
---

# Codex

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/codex.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Codex: Credit-metered plans (Business, Edu, Enterprise on flexible pricing) (cont. 1).

## Credit-metered plans (Business, Edu, Enterprise on flexible pricing) (cont. 1)

- Number encodings are mixed within the same object: limit and used
  arrive as strings while used_percent arrives as a number. Every numeric
  field is decoded flexibly (number | string) on both sides.
- reset_after_seconds is not the window length. Pace projection needs the
  whole-window duration, so it is derived as the calendar month preceding
  reset_at, resolved in UTC: reset_at is a UTC boundary, and a local
  calendar would make the month length depend on the viewer's timezone (a
  2026-03-01Z reset spans 28 days in UTC but 31 in Toronto).
- Two other positions for this object have been observed in other clients
  (top-level individual_limit, and nested under rate_limit), in both
  snake_case and camelCase. All are accepted; spend_control wins.
- credits.has_credits means the account settles in credits, not dollars, so
  credits.balance must not be rendered with a currency symbol in that case.
  credits.unlimited means credit-metered but deliberately uncapped.
- has_credits is not "is credit-metered". The live Enterprise workspace
  above is credit-metered (it has a spend_control allowance) yet reports
  has_credits: false with a null balance, so the flag tracks whether the
  account holds a *credit balance*, which is orthogonal to the allowance. Do not
  derive one from the other. The has_credits: true rendering path has not been
  observed against a real account; if a seat-based account ever reports it
  alongside a dollar balance, the footer would drop the $ and round to whole
  units.

## plan_type cannot distinguish Business from Enterprise

A live ChatGPT Enterprise workspace reports plan_type: "business" on this
endpoint, and the id_token's https://api.openai.com/auth → chatgpt_plan_type
claim says "business" too, even though ChatGPT's own workspace switcher
displays "Enterprise". Neither source carries the distinction, so the label
CodeBurn shows is faithfully what OpenAI returns. Do not try to infer a tier
from the presence of a spend control.

The switcher renders from the accounts endpoints, and those are not reachable
with a Codex token, verified against a live Enterprise workspace:

| Endpoint | Result |
| --- | --- |
| /backend-api/accounts/check/v4-2023-04-27 | 403 |
| /backend-api/accounts/check | 403 |
| /backend-api/me | 403 |
| /backend-api/settings/account_user_setting | 403 |

Not an expiry or a missing-header problem: the same token returns 200 on
/wham/usage (and on /backend-api/gizmo_creator_profile) in the same run. The
Codex OAuth access token carries scopes `openid profile email offline_access
api.connectors.read api.connectors.invoke` with audience
https://api.openai.com/v1, with no ChatGPT web-app account scope, so the accounts
surfaces reject it by design. Adding a ChatGPT-Account-Id header does not
change this. Business is therefore the correct label to display; closing
this gap would need a different credential, not a different endpoint.

Composite tiers (enterprise_cbp_usage_based, self_serve_business_usage_based)
*are* normalized down to their base tier before lookup.
