---
title: "Projects: A worked example"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/projects.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Projects: A worked example."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-projects.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-projects-3.md
---

# Projects

> Source: https://docs.getbifrost.ai/enterprise/projects.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Projects: A worked example.

## A worked example

An organisation has a platform team and a data-science team, both under an acme-internal customer. Engineers sign in with SSO and hold an "Engineer" access profile: OpenAI gpt-4o-mini only, \$200 per month. That is the right policy for their day-to-day work and none of it should change.

Leadership now wants to evaluate moving to Claude. Six named people, three from platform, two from data-science, plus one contractor, get \$5,000 for the quarter to run comparisons on Anthropic models. The spend must not touch their personal budgets, must report as one line item, must stop dead at \$5,000, and nobody else gets Anthropic.

As a project that is one entity: access rule Extend with an Anthropic provider config, accounting Project only, a \$5,000 quarterly budget, split policy Equal, and six explicit members. The engineers keep their own identity and their own profile for everything else, and add x-bf-project-id to eval calls only. Those calls, and only those calls, reach Anthropic; the spend lands on the project's \$5,000 and is taken off their personal, team and customer limits; every log row carries project=claude-eval; and the equal split caps each member near \$833 so one person cannot drain the pot.

## Why not an access profile?

An access profile is the closest alternative, and it gets part of the way. It handles "these six users only" perfectly well, and if the eval profile allows Anthropic while the Engineer profile allows only OpenAI, the spend does land on the right ledger. Five things still break:

* Assignments create one ledger per person, not a shared pot. A profile is a template; assigning it clones its budgets for each user. A \$5,000 profile given to six people is six \$5,000 budgets, so the initiative's real ceiling is \$30,000. Hand-setting \$833 each recreates the cap but not the pot: it applies only at the top tier, and every roster change means rewriting every ledger by hand.
* The payer becomes unpredictable as soon as the two profiles overlap. A caller holding several profiles has one of them picked to pay, at random among those that permit the requested provider and model. An evaluation benchmarks Claude *against* the incumbent, so the moment both profiles permit gpt-4o the comparison calls charge the engineer's personal budget on roughly half of requests, with nothing in the request to say which.
* It is always on. Access is the union of everything the caller holds, so they reach Anthropic on every request from assignment until detachment, including work unrelated to the eval. There is no per-request opt-in.
* Nothing marks a request as eval work. Access profiles are not a reporting dimension. "What did the eval cost" becomes "spend where provider is Anthropic", which is wrong the moment the eval touches GPT for its baseline, or anyone uses Anthropic for anything else.
* The spend still rolls up the organisation. When a profile pays, the teams and business units above the user pay too, so eval spend consumes the platform team's and the customer's budgets. Only a project's accounting mode can take a request off the caller's tree.

## Why not an access profile? (cont. 1)

Every one of those is the same root cause in a different costume: a profile is instantiated per person and evaluated on every request that person makes.

## Why not a team or a customer?

Teams and customers model reporting lines. A user's team drives which data they can see and which budgets their ordinary spend rolls up through, so inventing a claude-eval team to hold an initiative distorts both. Initiatives are also concurrent and short-lived where org position is singular and durable: a person belongs to one team for years while participating in several projects at once, each ending on its own schedule. And a team cannot be chosen per request, so it can never separate two kinds of work done by the same person.
