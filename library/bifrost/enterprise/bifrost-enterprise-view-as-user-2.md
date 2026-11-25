---
title: "View as User: Limits"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/view-as-user.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use View as User: Limits."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-view-as-user.md
---

# View as User

> Source: https://docs.getbifrost.ai/enterprise/view-as-user.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use View as User: Limits.

## Limits

View as User is for reading. These limits are enforced by the gateway, not only by the UI:

| Request in a view tab | Result |
| - | - |
| GET, HEAD or OPTIONS | Runs as the viewed user |
| Any other method (POST, PUT, PATCH, DELETE) | 403 "View-as mode is read-only" |
| Authenticated with a Bifrost API key | 403 "View-as is not available for API keys" |
| Caller without Users → ViewAs | 403 |
| Viewed user does not exist | 404 "User not found" |

Some behavior to expect in a view tab:

* Reads sent as POST are refused. A page that loads its data with a POST request shows an error in the view tab, even though the user can open it normally.
* Live updates aren't switched. Updates the dashboard receives over its WebSocket connection, such as new rows streaming into the logs table, are not scoped to the viewed user. Reload the page to see the user's current list.
* Inference isn't covered. View as User applies to dashboard sessions. It doesn't let you send model, MCP or agent requests as another user.

## Audit

Starting a view writes a user.view_as_started event to the [audit log](by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs.md). The actor is the admin who started the view, and the resource is the viewed user, identified by ID and email.

Only the start is recorded. Individual pages read during the view are not audited one by one.

## API

The dashboard uses two calls, which you can also make with a dashboard session token. Bifrost API keys can't use them.

Start a view. Confirms the user exists and writes the audit event. It changes nothing else.

```bash theme={null}
curl -X POST http://localhost:8080/api/governance/users/view-as \
  -H "Authorization: Bearer <session_token>" \
  -H "Content-Type: application/json" \
  -d '{"user_id": "<user_id>"}'
```

```json theme={null}
{
  "user_id": "<user_id>",
  "name": "Jane Doe",
  "email": "jane@example.com"
}
```

It returns 400 when user_id is missing and 404 when the user doesn't exist.

Read as the user. Add the X-Bifrost-View-As header with the user's ID to any read request:

```bash theme={null}
curl http://localhost:8080/api/governance/users/me \
  -H "Authorization: Bearer <session_token>" \
  -H "X-Bifrost-View-As: <user_id>"
```

The header is listed in the gateway's default CORS allowed headers, so a dashboard served from another origin can send it.

## Next steps

* [Role-Based Access Control](by-subject/bifrost/enterprise/bifrost-enterprise-rbac.md) - Decide what each role can do
* [Data Access Control](by-subject/bifrost/enterprise/bifrost-enterprise-data-access-control.md) - Decide which records each role can see
* [Access Profiles](by-subject/bifrost/enterprise/bifrost-enterprise-access-profiles.md) - Attach provider, model and budget policies to users, teams and roles
* [Audit Logs](by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs.md) - Review who started a view and when
