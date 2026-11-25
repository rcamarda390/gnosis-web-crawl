---
title: "Access Profiles: Declaring profiles in config.json and Helm (cont. 1)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/access-profiles.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Access Profiles: Declaring profiles in config.json and Helm (cont. 1)."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-access-profiles.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-access-profiles-8.md
---

# Access Profiles

> Source: https://docs.getbifrost.ai/enterprise/access-profiles.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Access Profiles: Declaring profiles in config.json and Helm (cont. 1).

## Declaring profiles in config.json and Helm (cont. 1)

* Split mode (default) - The profile is attached when the entry is new or changes. Changes made in the dashboard are otherwise kept.
* config.json as source of truth - The file wins on every start. An entity entry without access_profile has its profile removed; its virtual keys are kept.

An entity that already holds the declared profile is not re-attached, so its usage is kept. Entries are skipped with a warning when the entity still has legacy budgets or a rate limit (migrate it in the dashboard first), or when the profile name is unknown.

## Examples

### Give every engineer their own budget

1. Create an "Engineering" profile with the providers, models, and monthly budget each engineer should have.
2. Attach it to the Engineer role with Apply to existing users with this role and Set as default for new users.
3. Every engineer gets their own copy and a virtual key. New engineers are covered the moment they gain the role.

### Cap a team's total spend

1. Create a "Platform Pool" profile with a \$5,000 monthly budget.
2. Open the Platform team and Attach Platform Pool.
3. Every request a Platform member makes, and every request made with a Platform-owned key, is charged to the one \$5,000 pool. When it is spent, the team is paused until the next reset, even for members whose personal budgets have room.

### Individual and team caps together

Attach "Engineering" (\$200 a month each) to the Engineer role and "Platform Pool" (\$5,000 a month) to the Platform team. Each engineer's own requests use their \$200 first. After that, they're paid by Platform Pool until the team reaches \$5,000 combined.

### Bill a customer contract

Attach an "Acme Contract" profile with the contract's monthly ceiling to the Acme customer. Every team and business unit under Acme, and every key Acme owns, now draws from that one ceiling.

### Keep everyone's keys on policy

Remove Create Standalone from the Developer role's Virtual Keys permissions. Any key a developer creates is now owned by them, governed by their profiles, and locked. A developer who holds no profile still gets keys with no profile governing them, so give every developer one, for example by attaching a profile to the Developer role.

### Raise a monthly budget without resetting usage

1. Edit the profile and set the new monthly budget.
2. Click Save and Propagate, check only Budgets, and click Propagate.
3. Everyone holding the profile, including teams and customers, gets the new limit and keeps their month-to-date spend.

## Next steps

* [Teams, Business Units & Customers](by-subject/bifrost/enterprise/bifrost-enterprise-teams-business-units-customers.md) - How the organization hierarchy fits together and what each level is charged.
* [Data Access Control](by-subject/bifrost/enterprise/bifrost-enterprise-data-access-control.md) - Control which teams, business units, and customers each operator can see.
* [RBAC](by-subject/bifrost/enterprise/bifrost-enterprise-rbac.md) - Define the roles profiles attach to, and the Create Standalone permission.
* [How Identity Sync Works](by-subject/bifrost/enterprise/bifrost-enterprise-how-identity-sync-works.md) - How profiles follow roles and IdP attributes.
* [Projects](by-subject/bifrost/enterprise/bifrost-enterprise-projects.md) - Scope access and spend to a piece of work rather than to a person.
* [Virtual Keys](https://docs.getbifrost.ai/features/governance/virtual-keys.md) - The underlying virtual key concept.
* [Model Limits](https://docs.getbifrost.ai/features/governance/model-limits.md) - Per-model limits outside of profiles.
