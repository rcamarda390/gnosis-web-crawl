---
title: "Agent access: Allow any virtual key (cont. 1)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/agent-gateway/access-control.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Agent access: Allow any virtual key (cont. 1)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-agent-gateway-access-control.md
  - by-subject/bifrost/features/bifrost-features-agent-gateway-access-control-3.md
---

# Agent access

> Source: https://docs.getbifrost.ai/features/agent-gateway/access-control.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Agent access: Allow any virtual key (cont. 1).

## Allow any virtual key (cont. 1)

> [accordion] Declare agent grants through config.json or Helm
>
> Use virtual key IDs, not their secret values, in an agent's virtual_key_ids.
>
> > [tab] config.json
> >
> > ```json theme={null}
> > {
> >   "client": {
> >     "enforce_auth_on_inference": true
> >   },
> >   "agents": [
> >     {
> >       "name": "library-research",
> >       "agent_card_url": "https://research.example.com/.well-known/agent-card.json",
> >       "allow_by_default": false,
> >       "virtual_key_ids": ["application-key-id", "evaluation-key-id"]
> >     }
> >   ]
> > }
> > ```
>
> > [tab] Helm values
> >
> > ```yaml theme={null}
> > bifrost:
> >   client:
> >     enforceAuthOnInference: true
> >   agents:
> >     - name: library-research
> >       agent_card_url: https://research.example.com/.well-known/agent-card.json
> >       allow_by_default: false
> >       virtual_key_ids:
> >         - application-key-id
> >         - evaluation-key-id
> > ```
>
> The keys must already exist. Keep the rest of your agent registration, such as authentication, in the same declaration. allow_by_default: true enables default access while retaining virtual_key_ids.
>
> For config.json, a virtual key can alternatively declare agent_grants: [{ "agent_name": "library-research" }] under governance.virtual_keys. In Helm, use the agent's virtual_key_ids as shown above; the virtual-key values renderer does not currently copy agent_grants.

## Enterprise access profiles

Use an [access profile](by-subject/bifrost/enterprise/bifrost-enterprise-access-profiles.md) when several users or groups need the same agents.

1. Edit the profile and add the registration names under Agent access.
2. Apply the profile to the intended holders. Profiles can be assigned to users directly, through roles or identity-provider mappings, or attached to teams, business units, and customers.
3. When changing an existing profile, propagate Agent access to the assigned copies that should receive the change.

Agent access and Save & Propagate in the access-profile edit sheet

A user's active access profiles grant their named agents. Multiple profiles add their grants together. An inactive or expired profile does not grant access. A profile without agent grants adds no agents, although an agent allowing default access can still be available.

For a user's virtual key, check the user's active access profiles before adding direct grants. These keys use the combined grants of their user's active profiles and may be locked against direct edits. The agent's access view also shows associated access profiles.

## Enterprise access profiles (cont. 1)

> [accordion] Declare profile agent access
>
> Add agent grants to your existing profile declaration. These examples show the relevant fields; keep the profile's provider, MCP, and limit configuration alongside them.
>
> > [tab] config.json
> >
> > ```json theme={null}
> > {
> >   "access_profiles": [
> >     {
> >       "name": "Research team",
> >       "is_active": true,
> >       "agent_grants": [
> >         { "agent_name": "library-research" }
> >       ]
> >     }
> >   ]
> > }
> > ```
>
> > [tab] Helm values
> >
> > ```yaml theme={null}
> > bifrost:
> >   accessProfiles:
> >     - name: Research team
> >       is_active: true
> >       agent_grants:
> >         - agent_name: library-research
> > ```
>
> Assign the profile through the dashboard or your existing provisioning configuration. See [access profiles](by-subject/bifrost/enterprise/bifrost-enterprise-access-profiles.md) for assignment and propagation.
