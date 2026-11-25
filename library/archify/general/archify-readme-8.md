---
title: "archify README: Choose the right diagram"
category: general
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/README.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use archify README: Choose the right diagram."
relates_to:
  - by-subject/archify/general/archify-readme.md
  - by-subject/archify/general/archify-readme-7.md
  - by-subject/archify/general/archify-readme-9.md
---

# archify README

> Source: https://github.com/tt-a1i/archify/blob/HEAD/README.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use archify README: Choose the right diagram.

## Choose the right diagram

<details>
<summary>Ten diagram types, architecture comparisons, and examples</summary>

| Type | Best for | Include in your prompt |
|---|---|---|
| Architecture | Components, services, storage, boundaries | Scope, core components, primary path |
| Workflow | CI/CD, approvals, tool calls, runbooks | Participants, order, branches, exceptions |
| Sequence | API calls, cache fallback, auth, async traces | Callers, callees, returns, timing |
| Data Flow | Pipelines, lineage, PII, consumers | Sources, transforms, stores, boundaries |
| Lifecycle | States, retries, waits, terminal outcomes | States, events, retry and cancellation paths |
| ERD | Database schemas: tables, columns, keys, cardinality | Tables, every column with its type, primary/foreign/unique keys, relationship cardinality |
| Class | Classes, interfaces, selected members, type relationships | Types, key members, inheritance and implementations, composition, dependencies |
| Tree | Single-parent hierarchies: repositories, modules, capability breakdowns | Root, levels, what each branch contains |
| Timeline | When things happened: incident reviews, release histories | Timestamps with time zone, events, source lanes, whether times are observed or illustrative |
| Waterfall | Where the time went in one request or agent run | Spans, start times and durations, nesting, whether timings are measured or illustrative |

Architecture's optional deployment-ownership profile fails closed when authored owners, region placement, private database scope, or named crossings are missing; it is never implicit and does not inspect live infrastructure. See the [checked deployment proof](https://archify.si/gallery.html#proof-deployment-ownership).

For design or PR review, Architecture Delta compares validated Before / Delta / After snapshots with a machine receipt. Select an authored change or play one finite, viewer-only Review; it infers no impact, risk, or merge safety.

## Choose the right diagram (cont. 1)

node archify/bin/archify.mjs compare architecture base.json head.json architecture-delta.html --json

Architecture Delta showing added, removed, changed, and moved authored facts

Not sure which one fits? Use the [interactive scenario guide](https://archify.si/guide.html), or ask the zero-dependency CLI:

```bash
node archify/bin/archify.mjs guide "Show an API request with Redis cache miss"
node archify/bin/archify.mjs guide "Map Kafka topics, consumer groups, replay, and DLQ" --json
```

Workflow keeps the happy path clear across lanes:

Workflow example

Sequence explains one interaction over time:

Sequence example

Data Flow makes movement and sensitivity boundaries explicit:

Data Flow example

Lifecycle separates progress, waits, retries, and terminal outcomes:

Lifecycle example

New in 3.1: ERD, Class, Tree, Timeline and Waterfall.

ERD keeps tables, every column and key, and relationship cardinality together:

ERD example: an order management schema with customer, order, payment, inventory, product and order item tables grouped by domain

Class shows contracts, selected members, and which types depend on or implement them:

Class example: OrderService depends on the PaymentGateway interface, implemented by card and wallet gateways

Tree shows single-parent containment, such as a capability breakdown:

Tree example: a payment platform broken down into orders, payments and operations capabilities

Timeline places events on one proportional clock, with a lane per source:

Timeline example: an illustrative payment incident with release, monitoring and response events on one clock

Waterfall shows where the time went across nested and overlapping spans:

Waterfall example: illustrative timing of a checkout request where inventory lookup and discount calculation run concurrently
