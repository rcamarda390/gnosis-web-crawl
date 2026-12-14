---
title: "Agent access: Enterprise projects"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/agent-gateway/access-control.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Agent access: Enterprise projects."
relates_to:
  - by-subject/bifrost/features/bifrost-features-agent-gateway-access-control.md
  - by-subject/bifrost/features/bifrost-features-agent-gateway-access-control-2.md
  - by-subject/bifrost/features/bifrost-features-agent-gateway-access-control-4.md
---

# Agent access

> Source: https://docs.getbifrost.ai/features/agent-gateway/access-control.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Agent access: Enterprise projects.

## Enterprise projects

A [project](by-subject/bifrost/enterprise/bifrost-enterprise-projects.md) adds a scope to an individual request. For example, the same engineer can call an agent for a research project without placing every other request in that project.

Add the agent to the project's Agent access, configure membership, and send one project header with the caller's authentication:

The project's Agent access section with library-research selected

```http theme={null}
x-bf-vk: <your-virtual-key>
x-bf-project-name: research-evaluation
```

See [Projects](by-subject/bifrost/enterprise/bifrost-enterprise-projects.md) for project headers, membership, and access rules. Agent Gateway currently falls back to the caller's agent grants when the named project is unknown or the caller is not a member, so restrict those grants too.

## Enterprise projects (cont. 1)

> [accordion] Declare a project's agent access
>
> Add these grants to an existing project declaration. Membership is managed through the dashboard or API, separately from config.json.
>
> > [!NOTE]
> >
> > Enterprise supports agent_grants on projects and access profiles. The current OSS configuration schema does not yet list those two fields, so an editor using that schema may flag them.
>
> > [tab] config.json
> >
> > ```json theme={null}
> > {
> >   "governance": {
> >     "projects": [
> >       {
> >         "name": "research-evaluation",
> >         "is_active": true,
> >         "access_rule": "intersect",
> >         "membership_mode": "explicit",
> >         "accounting_mode": "both",
> >         "agent_grants": [
> >           { "agent_name": "library-research" }
> >         ]
> >       }
> >     ]
> >   }
> > }
> > ```
>
> > [tab] Helm values
> >
> > ```yaml theme={null}
> > bifrost:
> >   governance:
> >     projects:
> >       - name: research-evaluation
> >         is_active: true
> >         access_rule: intersect
> >         membership_mode: explicit
> >         accounting_mode: both
> >         agent_grants:
> >           - agent_name: library-research
> > ```
>
> Keep other project settings and grants in the same declaration. See [projects](by-subject/bifrost/enterprise/bifrost-enterprise-projects.md) for membership and accounting modes.

## Keep the agent's later calls attributed

An agent can pass its gateway access check and still have an LLM or MCP request denied. Those requests use their own provider and tool grants.

Enable [credential forwarding](by-subject/bifrost/features/bifrost-features-agent-gateway-authentication.md) and configure your agent server to reuse the caller's Bifrost credential. If the work belongs to a project, preserve its project header on those calls too. Otherwise they lose that project scope.
