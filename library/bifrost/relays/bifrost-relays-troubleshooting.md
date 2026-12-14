---
title: "Troubleshooting"
category: relays
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/relays/troubleshooting.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Troubleshooting."
relates_to:
  - by-subject/bifrost/relays/bifrost-relays-troubleshooting-2.md
---

# Troubleshooting

> Source: https://docs.getbifrost.ai/relays/troubleshooting.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Troubleshooting.

> What each relay error means, why it happens and how to fix it.

Start from the status code and message your application got back. Each section below shows the message, explains it in one line and gives the fix.

A good first check is Observability → Relay Logs. If the call has a row there, Bifrost accepted the call and the row tells you what happened next. Before concluding a call has no row, widen the time window and clear any filters, and make sure Relay Logs is set up at all (it needs the logging plugin and a log store). A genuinely missing row usually means Bifrost turned the call away before checking access: an unknown relay, no matching route, or a request body it could not measure.

## 404 relay "web-search" not found

Why: no relay has that name. Names are case-sensitive.

Fix:

* Check the name in the URL against the list on the Relays page.
* If the relay comes from config.json or Helm, look for skipping relay "web-search" from config file in the server log. The message after it says which setting is wrong. See A relay from config.json is missing.
* If the config store is turned off, no relays are served at all.

## 404 no route for POST /search on relay "web-search"

Why: the relay has no route for this method and path, and Relay Any Path is off.

Fix: compare the call with the route table:

* A trailing slash is an extra segment: /search/ does not match /search.
* * stays inside one segment: /results/* does not match /results/abc/pages. Use `/results/**` to match everything below, or `/results/**/pages` to match any depth before a fixed ending.
* If the route has Header Matchers, the call must send those headers too.
* The method must match: a GET route does not cover POST.

To see which route a call would match, enter it in Test Pricing. The result names the matched route, or says that none matched. Add the missing route, or [import them all from OpenAPI](by-subject/bifrost/relays/bifrost-relays-routes.md).

## 404 route DELETE /results/abc on relay "web-search" is disabled

Why: the call matched a route whose Enabled switch is off. A disabled route refuses its calls, even with Relay Any Path on, and even if a broader route lower down would match.

Fix: turn the route back on in the route table, or delete it if you want calls to reach a route below it.

## 403 Relay 'text-to-speech' is not allowed for virtual key 'research-assistant'

Why: the virtual key has no access to this relay. Relay access is off until you grant it, relay by relay.

Fix: open the virtual key and add the relay under Relay access. See [Virtual keys: relay access](by-subject/bifrost/features/bifrost-features-governance-virtual-keys.md).

In Enterprise, the message may name an access profile or a project instead, such as Relay 'translate' is not allowed for access profile 'contractors'. Grant the relay on that [access profile](by-subject/bifrost/enterprise/bifrost-enterprise-access-profiles.md) or [project](by-subject/bifrost/enterprise/bifrost-enterprise-projects.md). A key that belongs to a team, customer or user with an access profile takes its relays from the profile, so a grant on the key itself is not used.

## 402 or 429: budget or rate limit

Why: the caller's budget is used up, or it hit its request rate limit. Relay calls count against the same budgets and rate limits as model calls. The message names which limit ran out.

Fix: raise or reset the limit named in the message — the virtual key, team or customer, or in Enterprise an access profile or a project the call was scoped to. See [Budgets and limits](by-subject/bifrost/features/bifrost-features-governance-budget-and-limits.md).
