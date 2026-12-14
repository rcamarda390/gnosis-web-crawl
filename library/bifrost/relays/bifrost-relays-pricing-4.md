---
title: "Pricing: Examples"
category: relays
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/relays/pricing.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Pricing: Examples."
relates_to:
  - by-subject/bifrost/relays/bifrost-relays-pricing.md
  - by-subject/bifrost/relays/bifrost-relays-pricing-3.md
---

# Pricing

> Source: https://docs.getbifrost.ai/relays/pricing.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Pricing: Examples.

## Examples

> [tab] Per credit
>
> The API says how many credits a call used.
>
> ```json theme={null}
> { "cost_per_request": 0.001, "units_path": "usage.credits", "cost_per_unit": 0.008 }
> ```
>
> Reply {"usage": {"credits": 4}}: 0.001 + 4 × 0.008 = $0.033.

> [tab] Per page, SigV4
>
> A document API reports how many pages it read. Every operation is POST /, named in a header rather than the path, so the route [matches on a header](by-subject/bifrost/relays/bifrost-relays-routes.md).
>
> ```json theme={null}
> {
>   "auth": { "type": "aws_sigv4", "aws": { "service": "docs" } },
>   "routes": [
>     {
>       "method": "POST",
>       "path": "/",
>       "headers": { "X-Amz-Target": "Docs.AnalyzeDocument" },
>       "usage": { "units_path": "DocumentMetadata.Pages", "cost_per_unit": 0.065 }
>     }
>   ]
> }
> ```
>
> Reply {"DocumentMetadata": {"Pages": 3}, ...}: 3 × 0.065 = $0.195.

> [tab] Per character sent
>
> A translation API charges for the characters you send, so the units come from the request.
>
> ```json theme={null}
> {
>   "units_source": "request",
>   "units_measure": "chars",
>   "units_path": "Text",
>   "cost_per_unit": 0.000015
> }
> ```
>
> Request with 1,234 characters in Text: 1234 × 0.000015 = $0.01851.

> [tab] Whole body
>
> A text-to-speech API that takes SSML (XML, not JSON) and charges per character.
>
> ```json theme={null}
> { "units_source": "request", "units_measure": "body_chars", "cost_per_unit": 0.000016 }
> ```
>
> A 500-character body: 500 × 0.000016 = $0.008.

> [tab] Reported cost
>
> The API returns its own price.
>
> ```json theme={null}
> { "cost_per_request": 0.0005, "cost_path": "usage.cost" }
> ```
>
> Reply {"usage": {"cost": 0.0021}}: 0.0005 + 0.0021 = $0.0026.

## Test pricing

Test Pricing shows what a sample call would cost without sending anything to the API. Use it to check a new price before callers hit it.

1. Open Relays, select the relay and select Test Pricing.
2. Enter the Method, Path and expected Status. Add Request Headers if a route matches on a header.
3. Paste a sample Request Body and Response Body, and set the Response Content-Type.
4. Select Run Test.

The result shows the amount charged, the route that matched, each part of the price with the setting it came from, and the full sum. If a part comes out empty, a note explains why, for example *no quantity could be read from the response body with measure value at path usage.credits*.

A sample that matches one of the relay's job status checks is shown as a free status check. A live call is relayed free only when Bifrost started that job; the test does not check this, so a made-up job id also shows as free. The path is read as Bifrost reads a live call's, so /w/a/../x is tested as /w/x, and a path that climbs out of the relay (/../x) is shown as never reaching it.

The dashboard tests the saved relay, so save your pricing changes first. To test a price before saving it, send the full relay config to [Preview relay usage](https://docs.getbifrost.ai/api-reference/relays/preview-relay-usage.md) in the API reference.

## Next steps

* [Virtual keys: relay access](by-subject/bifrost/features/bifrost-features-governance-virtual-keys.md): who may call the relay, and which budgets the cost lands on.
* [Troubleshooting](by-subject/bifrost/relays/bifrost-relays-troubleshooting.md): a call's cost is not what you expected.
