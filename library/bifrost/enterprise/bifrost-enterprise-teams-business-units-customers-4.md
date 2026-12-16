---
title: "Teams, Business Units & Customers: Examples"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/teams-business-units-customers.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Teams, Business Units & Customers: Examples."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-teams-business-units-customers.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-teams-business-units-customers-3.md
---

# Teams, Business Units & Customers

> Source: https://docs.getbifrost.ai/enterprise/teams-business-units-customers.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Teams, Business Units & Customers: Examples.

## Examples

### Department budgets that roll up to a contract

1. Create the customer Acme and attach "Acme Contract" with a \$20,000 monthly ceiling.
2. Create the teams Platform (\$5,000) and Data Science (\$8,000), each with its own profile, and link both to Acme.
3. A Platform engineer's request is charged to Platform and to Acme. Platform stops at \$5,000; all of Acme stops at \$20,000 combined.

### Regional cost reporting

Create business units for each region and sync membership from your IdP's department or region attribute. Every request is charged to the user's region, so Usage on each business unit shows that region's total, without changing any keys.

### A shared service key for a team

Create a virtual key owned by the Platform team for a CI pipeline. It draws from Platform's budget and Acme's, and every Platform member with team-level visibility can see it.

## Next steps

* [Access Profiles](by-subject/bifrost/enterprise/bifrost-enterprise-access-profiles.md) - Policies and budgets for users and groups, and who pays when several apply.
* [Data Access Control](by-subject/bifrost/enterprise/bifrost-enterprise-data-access-control.md) - What each operator can see in their teams, business units, and customers.
* [How Identity Sync Works](by-subject/bifrost/enterprise/bifrost-enterprise-how-identity-sync-works.md) - Keep membership in sync with your identity provider.
* [Budget and Limits](by-subject/bifrost/features/bifrost-features-governance-budget-and-limits.md) - Budget and rate-limit concepts shared across Bifrost.
