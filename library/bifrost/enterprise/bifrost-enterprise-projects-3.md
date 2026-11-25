---
title: "Projects: Why not a shared virtual key?"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/projects.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Projects: Why not a shared virtual key?."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-projects.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-projects-2.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-projects-4.md
---

# Projects

> Source: https://docs.getbifrost.ai/enterprise/projects.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Projects: Why not a shared virtual key?.

## Why not a shared virtual key?

A shared key gets the money right, since it is one pot with one cap, and loses the person. Every log row records the same key, so there is no per-person attribution and no way to cap an individual's slice. Membership is unenforced: anyone holding the secret has the access. Most importantly a key *replaces* the caller's identity rather than composing with it, so audit, RBAC and data access control all lose track of who actually ran the request.

## How a request resolves

```mermaid theme={null}
flowchart TD
  A[Request names a project<br/>x-bf-project-id or -name] --> B{Project exists?}
  B -- no --> R["403 access_blocked<br/>project not found"]
  B -- yes --> C{Caller admitted?<br/>member, or open membership}
  C -- no --> R
  C -- yes --> D{Enabled and not expired?}
  D -- no --> E["403 access_blocked<br/>project has expired"]
  D -- yes --> F[Combine access<br/>per the access rule]
  F --> G[Select which caps apply<br/>per the accounting mode]
  G --> H[Check caps, serve, then charge]
```

## Activating a project on a request

A request names a project with one of two headers:

| Header | Value |
| - | - |
| x-bf-project-id | The project's id |
| x-bf-project-name | The project's name, which is globally unique |

The Use project button on a project's page shows both, with a copy-ready request that sends one of them.

> [!NOTE]
>
> Send one or the other. If x-bf-project-id is present at all it decides the outcome and the name header is ignored, including when its value is empty. An empty or unrecognised id resolves to no project, which is refused rather than quietly falling back to the caller's own access.

A request may name one project. There is no list form, and no request is placed in a project implicitly: activation is always the explicit header.

When a named project cannot scope the request, the answer is 403 with a top-level type of access_blocked and the message project "<name>" not found. It does not exist or does not admit this request. That single answer deliberately covers both "no such project" and "you are not one of its members": a caller who may not use a project has no business learning whether it exists.

A request that names no project is served exactly as it is today, against the caller's own access and ledgers.

Resolution happens once, before the request is served, and every consumer downstream reads the resolved project rather than the caller's header. The same funnel governs the LLM, streaming, realtime and MCP paths, so the behaviour is identical on all of them.

## Membership

membership_mode decides who may use the project:

* explicit (default) admits only the users on its roster.
* open admits every authenticated caller. There are no member rows, so an open project cannot divide its budgets between members.

Members are users, never keys or teams. A key authenticates a request; the user behind it is who belongs to a project.

> [!WARNING]
>
> A request authenticating with a plain virtual key never resolves to a user, so it can only use projects with open membership. Against an explicit roster it is refused exactly as though the project did not exist. If your callers present virtual keys directly rather than signing in, either open the project's membership or scope it through a user identity.

An explicit project with an empty roster is usable by nobody. This is a legitimate intermediate state while you set one up, and the dashboard says so rather than treating it as an error.
