---
title: "Webhook events: Comment on a code snippet (cont. 1)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations/webhook_events
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Webhook events: Comment on a code snippet (cont. 1)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhook-events.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhook-events-8.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhook-events-10.md
---

# Webhook events

> Source: https://docs.gitlab.com/user/project/integrations/webhook_events · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Webhook events: Comment on a code snippet (cont. 1).

## Comment on a code snippet (cont. 1)

```json
{
  "object_kind": "note",
  "event_type": "note",
  "user": {
    "id": 1,
    "name": "Administrator",
    "username": "root",
    "avatar_url": "http://www.gravatar.com/avatar/e64c7d89f26bd1972efa854d13d7dd61?s=40\u0026d=identicon",
    "email": "admin@example.com"
  },
  "project_id": 5,
  "project":{
    "id": 5,
    "name":"Gitlab Test",
    "description":"Aut reprehenderit ut est.",
    "web_url":"http://example.com/gitlab-org/gitlab-test",
    "avatar_url":null,
    "git_ssh_url":"git@example.com:gitlab-org/gitlab-test.git",
    "git_http_url":"http://example.com/gitlab-org/gitlab-test.git",
    "namespace":"Gitlab Org",
    "visibility_level":10,
    "path_with_namespace":"gitlab-org/gitlab-test",
    "default_branch":"master",
    "homepage":"http://example.com/gitlab-org/gitlab-test",
    "url":"http://example.com/gitlab-org/gitlab-test.git",
    "ssh_url":"git@example.com:gitlab-org/gitlab-test.git",
    "http_url":"http://example.com/gitlab-org/gitlab-test.git"
  },
  "repository":{
    "name":"Gitlab Test",
    "url":"http://example.com/gitlab-org/gitlab-test.git",
    "description":"Aut reprehenderit ut est.",
    "homepage":"http://example.com/gitlab-org/gitlab-test"
  },
  "object_attributes": {
    "id": 1245,
    "internal": false,
    "note": "Is this snippet doing what it's supposed to be doing?",
    "noteable_type": "Snippet",
    "author_id": 1,
    "created_at": "2015-05-17T18:35:50.000Z",
    "updated_at": "2015-05-17T18:35:50.000Z",
    "project_id": 5,
    "attachment": null,
    "line_code": null,
    "commit_id": "",
    "noteable_id": 53,
    "system": false,
    "st_diff": null,
    "action": "create",
    "url": "http://example.com/gitlab-org/gitlab-test/-/snippets/53#note_1245"
  },
  "snippet": {
    "id": 53,
    "title": "test",
    "description": "A snippet description.",
    "content": "puts 'Hello world'",
    "author_id": 1,
    "project_id": 5,
    "created_at": "2015-04-09T02:40:38.000Z",
    "updated_at": "2015-04-09T02:40:38.000Z",
    "file_name": "test.rb",
    "type": "ProjectSnippet",
    "visibility_level": 0,
    "url": "http://example.com/gitlab-org/gitlab-test/-/snippets/53"
  }
}
```

## Merge request events

- Webhook event for when setting or canceling auto-merge [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/515530) in GitLab 19.2.
- Webhook event for when a thread is unresolved on a merge request [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/349623) in GitLab 19.7.

Merge request events are triggered when:

- A new merge request is created.
- An existing merge request is updated, approved (by all required approvers), unapproved, merged, or closed.
- An individual user adds or removes their approval to an existing merge request.
- A reviewer is re-requested to review a merge request.
- A merge request is set to auto-merge, or auto-merge is canceled.
- A commit is added in the source branch.
- All threads are resolved on the merge request.
- A thread is unresolved on a merge request that previously had all threads resolved.

Merge request events can be triggered even if the changes field is empty.
Webhook receivers should always inspect the content of the changes field for the
actual changes in a merge request.

For both thread events, blocking_discussions_resolved reflects the thread state only
when the setting is turned on for the project.
Otherwise, the payload is the same whether the threads were resolved or reopened, and
you can use the [merge requests API](https://docs.gitlab.com/api/merge_requests.md) to check the
thread state.
