---
title: "Pricing: Where units come from"
category: relays
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/relays/pricing.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Pricing: Where units come from."
relates_to:
  - by-subject/bifrost/relays/bifrost-relays-pricing.md
  - by-subject/bifrost/relays/bifrost-relays-pricing-3.md
---

# Pricing

> Source: https://docs.getbifrost.ai/relays/pricing.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Pricing: Where units come from.

## Where units come from

Three settings say what one "unit" is:

Units Read From (units_source) picks which body to read:

| Option | Value | Use it when |
| - | - | - |
| Response body (default) | response | The API says what it used, such as "pages": 3 or "credits": 4. |
| Request body | request | The API charges for what you send, such as the characters of a text to translate. |

Measure (units_measure) picks what to count:

| Option | Value | Counts |
| - | - | - |
| Number at path (default) | value | The number at Units Path. |
| Characters of the string at path | chars | The length of the text at Units Path. |
| Size of the whole body (bytes) | body_bytes | The size of the whole body. Units Path is not used. |
| Characters of the whole body | body_chars | The characters of the whole body, in any format (JSON, XML, plain text). Units Path is not used. |

Units Path (units_path) is where the value sits in a JSON body, written with dots: usage.credits, DocumentMetadata.Pages. Paths are case-sensitive. If the path points at a list, the values are added up: results.#.credits sums credits over every item of results.

If the API reports usage only when the request asks for it, such as Tavily's include_usage, set that field with [body overrides](by-subject/bifrost/relays/bifrost-relays-routes.md) so a caller cannot leave it out and go unbilled.

A response body is read as JSON when its content type contains json, or when it has no content type and is valid JSON. For request-side units, Bifrost reads valid JSON regardless of the caller's Content-Type. A missing or negative number counts as no units.

On a charged route that reads units from the request, a body that has the key only in different letter case (text when Units Path is Text) is refused with 400 before the call is sent, since the API would likely accept it but nothing could be billed.

## Blocks and minimums

Some APIs charge per block of units, or have a minimum charge. Two optional fields cover that:

* Block Size (units_block_size) charges per started block. With 100, sending 250 characters is 3 blocks.
* Minimum Units (units_minimum) is the fewest units charged once any units were read.

For example, an API that charges $0.01 per 100 characters with a 3-unit minimum:

```json theme={null}
{
  "units_source": "request",
  "units_measure": "chars",
  "units_path": "Text",
  "cost_per_unit": 0.01,
  "units_block_size": 100,
  "units_minimum": 3
}
```

| Characters sent | Blocks of 100 | Units charged (minimum 3) | Cost |
| - | - | - | - |
| 50 | 1 | 3 | $0.03 |
| 250 | 3 | 3 | $0.03 |
| 1,250 | 13 | 13 | $0.13 |

## Cost the API reports

If the API's reply says what the call cost, set Reported Cost Path (cost_path) on the Advanced tab to where that number is. Bifrost adds it to the price. If the path points at a list of numbers, they are added up.

For example, this pricing charges a $0.0005 fee per call plus whatever the API reports at usage.cost:

```json theme={null}
{ "cost_per_request": 0.0005, "cost_path": "usage.cost" }
```

A reply of {"usage": {"cost": 0.0021}} then costs 0.0005 + 0.0021 = $0.0026.

Ignore Reported Cost (ignore_upstream_cost: true, set on the relay rather than inside usage) turns off reported cost on every route of the relay at once, while your fee and unit price still apply.

The Advanced tab with Reported Cost Path and Ignore Reported Cost highlighted

### Model and token fields

The same Usage Extraction section has fields that only add detail to Relay Logs. They never change the price.

| Field | What it records |
| - | - |
| Model Path (model_path) with Model Source (model_source) | Which model the caller asked for. With Body, a path in the request body. With Query, the name of a query parameter, such as model for ?model=nova-3. |
| Input Tokens Path, Output Tokens Path, Total Tokens Path (input_tokens_path, output_tokens_path, total_tokens_path) | Token counts in the reply. If only input and output are set, the total is their sum. |

Virtual-key model restrictions do not apply to relay calls, even when a model path is set.
