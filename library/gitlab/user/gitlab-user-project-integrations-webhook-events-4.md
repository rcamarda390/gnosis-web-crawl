---
title: "Webhook events: Tag events (cont. 1)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations/webhook_events
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Webhook events: Tag events (cont. 1)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhook-events.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhook-events-3.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhook-events-5.md
---

# Webhook events

> Source: https://docs.gitlab.com/user/project/integrations/webhook_events · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Webhook events: Tag events (cont. 1).

## Tag events (cont. 1)

```json
{
  "object_kind": "tag_push",
  "event_name": "tag_push",
  "before": "0000000000000000000000000000000000000000",
  "after": "82b3d5ae55f7080f1e6022629cdb57bfae7cccc7",
  "ref": "refs/tags/v1.0.0",
  "ref_protected": true,
  "checkout_sha": "82b3d5ae55f7080f1e6022629cdb57bfae7cccc7",
  "message": "Tag message",
  "user_id": 1,
  "user_name": "John Smith",
  "user_username": "jsmith",
  "user_email": "john@example.com",
  "user_avatar": "https://s.gravatar.com/avatar/d4c74594d841139328695756648b6bd6?s=8://s.gravatar.com/avatar/d4c74594d841139328695756648b6bd6?s=80",
  "project_id": 1,
  "project": {
    "id": 1,
    "name": "Example",
    "description": "",
    "web_url": "http://example.com/jsmith/example",
    "avatar_url": null,
    "git_ssh_url": "git@example.com:jsmith/example.git",
    "git_http_url": "http://example.com/jsmith/example.git",
    "namespace": "Jsmith",
    "visibility_level": 0,
    "path_with_namespace": "jsmith/example",
    "default_branch": "master",
    "ci_config_path": null,
    "homepage": "http://example.com/jsmith/example",
    "url": "git@example.com:jsmith/example.git",
    "ssh_url": "git@example.com:jsmith/example.git",
    "http_url": "http://example.com/jsmith/example.git"
  },
  "commits": [],
  "total_commits_count": 0,
  "push_options": {},
  "repository": {
    "name": "Example",
    "url": "ssh://git@example.com/jsmith/example.git",
    "description": "",
    "homepage": "http://example.com/jsmith/example",
    "git_http_url": "http://example.com/jsmith/example.git",
    "git_ssh_url": "git@example.com:jsmith/example.git",
    "visibility_level": 0
  }
}
```

## Work item events

- type attribute in object_attributes [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/467415) in GitLab 17.2.
- Support for epics [introduced](https://gitlab.com/groups/gitlab-org/-/work_items/13056) in GitLab 17.3. [The new look for epics](https://docs.gitlab.com/user/group/epics/_index.md#epics-as-work-items) must be enabled.
- Support for epics [generally available](https://gitlab.com/gitlab-org/gitlab/-/issues/468310) in GitLab 18.1.
- start_date field in object_attributes [introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/238048) in GitLab 19.1.

Work item events are triggered when a work item is created, edited, closed, or reopened.
To receive these events, when you [create a webhook](by-subject/gitlab/user/gitlab-user-project-integrations-webhooks.md),
in the Trigger section, select Work item events.
For confidential work items, select Confidential work items events.
Webhooks with only Work item events selected do not receive events for confidential work items.

The supported work item types are:

- [Epics](https://docs.gitlab.com/user/group/epics/_index.md)
- [Issue](https://docs.gitlab.com/user/project/issues/_index.md)
- [Tasks](https://docs.gitlab.com/user/tasks.md)
- [Incidents](https://docs.gitlab.com/operations/incident_management/incidents.md)
- [Test cases](https://docs.gitlab.com/ci/test_cases/_index.md)
- [Requirements](by-subject/gitlab/user/gitlab-user-project-requirements.md)
- [Objectives and key results (OKRs)](by-subject/gitlab/user/gitlab-user-okrs.md)

For issues and [Service Desk](https://docs.gitlab.com/user/project/service_desk/_index.md) issues, the object_kind is issue, and the type is Issue.
For all other work items, the object_kind field is work_item, and the type is the work item type.

For work item type Epic, to get events for changes, the webhook must be registered for the group.

The available values for object_attributes.action in the payload are:

- open
- close
- reopen
- update

The assignee and assignee_id keys are deprecated
and contain the first assignee only.

The escalation_status and escalation_policy fields are
only available for issue types which [support escalations](https://docs.gitlab.com/operations/incident_management/paging.md#paging),
such as incidents.

## Work item events (cont. 1)

Request header:

```plaintext
X-Gitlab-Event: Issue Hook
```

Payload example:
