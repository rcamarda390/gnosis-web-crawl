---
title: "Advanced Trade Scope & Permissions: Advanced Trade Scope & Permissions (continued 2)"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/rest-scopes
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Advanced Trade Scope & Permissions: Advanced Trade Scope & Permissions (continued 2)."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-rest-scopes.md
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-rest-scopes-3.md
---

# Advanced Trade Scope & Permissions

> Source: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/rest-scopes · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Advanced Trade Scope & Permissions: Advanced Trade Scope & Permissions (continued 2).

## Advanced Trade Scope & Permissions (continued 2)

> | private/cancel\_all\_by\_currency | wallet:buys:create | trade |
> | private/cancel\_all\_by\_currency\_pair | wallet:buys:create | trade |
> | private/cancel\_all\_by\_instrument | wallet:buys:create | trade |
> | private/cancel\_all\_by\_kind\_or\_type | wallet:buys:create | trade |
> | private/close\_position | wallet:buys:create | trade |
> | private/get\_open\_orders | wallet:transactions:read | view |
> | private/get\_open\_orders\_by\_currency | wallet:transactions:read | view |
> | private/get\_open\_orders\_by\_instrument | wallet:transactions:read | view |
> | private/get\_open\_orders\_by\_label | wallet:transactions:read | view |
> | private/get\_order\_state | wallet:transactions:read | view |
> | private/get\_order\_state\_by\_label | wallet:transactions:read | view |
> | private/get\_order\_history\_by\_currency | wallet:transactions:read | view |
> | private/get\_order\_history\_by\_instrument | wallet:transactions:read | view |
> | private/get\_order\_margin\_by\_ids | wallet:transactions:read | view |
> | private/get\_trigger\_order\_history | wallet:transactions:read | view |
> | private/get\_user\_trades\_by\_currency | wallet:transactions:read | view |
> | private/get\_user\_trades\_by\_currency\_and\_time | wallet:transactions:read | view |
> | private/get\_user\_trades\_by\_instrument | wallet:transactions:read | view |
> | private/get\_user\_trades\_by\_instrument\_and\_time | wallet:transactions:read | view |
> | private/get\_user\_trades\_by\_order | wallet:transactions:read | view |
> | private/get\_margins | wallet:accounts:read | view |
> | private/get\_account\_summaries | wallet:accounts:read | view |
> | private/get\_account\_summary | wallet:accounts:read | view |
> | private/get\_position | wallet:accounts:read | view |
> | private/get\_positions | wallet:accounts:read | view |
> | private/change\_margin\_model | wallet:user:update | trade |
> | private/get\_access\_log | wallet:user:read | view |

## Advanced Trade Scope & Permissions (continued 3)

> | private/get\_transaction\_log | wallet:transactions:read | view |
> | private/get\_settlement\_history\_by\_currency | wallet:transactions:read | view |
> | private/get\_settlement\_history\_by\_instrument | wallet:transactions:read | view |
> | private/simulate\_portfolio | wallet:accounts:read | view |
> | private/pme/simulate | wallet:accounts:read | view |
> | private/enable\_cancel\_on\_disconnect | wallet:buys:create | trade |
> | private/disable\_cancel\_on\_disconnect | wallet:buys:create | trade |
> | private/get\_cancel\_on\_disconnect | wallet:user:read | view |
> | private/create\_combo | wallet:buys:create | trade |
> | private/get\_leg\_prices | wallet:user:read | view |
> | private/create\_block\_rfq | wallet:buys:create | trade |
> | private/cancel\_block\_rfq | wallet:buys:create | trade |
> | private/accept\_block\_rfq | wallet:buys:create | trade |
> | private/cancel\_block\_rfq\_trigger | wallet:buys:create | trade |
> | private/get\_block\_rfqs | wallet:transactions:read | view |
> | private/add\_block\_rfq\_quote | wallet:buys:create | trade |
> | private/edit\_block\_rfq\_quote | wallet:buys:create | trade |
> | private/cancel\_block\_rfq\_quote | wallet:buys:create | trade |
> | private/cancel\_all\_block\_rfq\_quotes | wallet:buys:create | trade |
> | private/get\_block\_rfq\_quotes | wallet:transactions:read | view |
> | private/get\_block\_rfq\_makers | wallet:transactions:read | view |
> | private/get\_block\_rfq\_user\_info | wallet:transactions:read | view |
> | private/execute\_block\_trade | wallet:buys:create | trade |
> | private/verify\_block\_trade | wallet:buys:create | trade |
> | private/approve\_block\_trade | wallet:buys:create | trade |
> | private/reject\_block\_trade | wallet:buys:create | trade |
> | private/simulate\_block\_trade | wallet:transactions:read | view |
> | private/invalidate\_block\_trade\_signature | wallet:buys:create | trade |
> | private/get\_block\_trade | wallet:transactions:read | view |
