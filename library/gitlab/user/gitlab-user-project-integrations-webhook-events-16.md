---
title: "Webhook events: Complete payload example (cont. 2)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations/webhook_events
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Webhook events: Complete payload example (cont. 2)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhook-events.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhook-events-15.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhook-events-17.md
---

# Webhook events

> Source: https://docs.gitlab.com/user/project/integrations/webhook_events · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Webhook events: Complete payload example (cont. 2).

## Complete payload example (cont. 2)

> [!note]
> The fields assignee_id and merge_status are [deprecated](https://docs.gitlab.com/api/merge_requests.md).

## Wiki page events

Wiki page events are triggered when a wiki page is created, updated, or deleted.

Request header:

```plaintext
X-Gitlab-Event: Wiki Page Hook
```

Payload example:

```json
{
  "object_kind": "wiki_page",
  "user": {
    "id": 1,
    "name": "Administrator",
    "username": "root",
    "avatar_url": "http://www.gravatar.com/avatar/e64c7d89f26bd1972efa854d13d7dd61?s=80\u0026d=identicon",
    "email": "admin@example.com"
  },
  "project": {
    "id": 1,
    "name": "awesome-project",
    "description": "This is awesome",
    "web_url": "http://example.com/root/awesome-project",
    "avatar_url": null,
    "git_ssh_url": "git@example.com:root/awesome-project.git",
    "git_http_url": "http://example.com/root/awesome-project.git",
    "namespace": "root",
    "visibility_level": 0,
    "path_with_namespace": "root/awesome-project",
    "default_branch": "master",
    "homepage": "http://example.com/root/awesome-project",
    "url": "git@example.com:root/awesome-project.git",
    "ssh_url": "git@example.com:root/awesome-project.git",
    "http_url": "http://example.com/root/awesome-project.git"
  },
  "wiki": {
    "web_url": "http://example.com/root/awesome-project/-/wikis/home",
    "git_ssh_url": "git@example.com:root/awesome-project.wiki.git",
    "git_http_url": "http://example.com/root/awesome-project.wiki.git",
    "path_with_namespace": "root/awesome-project.wiki",
    "default_branch": "master"
  },
  "object_attributes": {
    "title": "Awesome",
    "content": "awesome content goes here",
    "format": "markdown",
    "message": "adding an awesome page to the wiki",
    "slug": "awesome",
    "url": "http://example.com/root/awesome-project/-/wikis/awesome",
    "action": "create",
    "diff_url": "http://example.com/root/awesome-project/-/wikis/home/diff?version_id=78ee4a6705abfbff4f4132c6646dbaae9c8fb6ec",
    "version_id": "3ad67c972065298d226dd80b2b03e0fc2421e731"
  }
}
```

## Pipeline events

- object_attributes.default_branch [introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/606357) in GitLab 19.3.
- object_attributes.root_pipeline_id, bridges, and source_pipeline.bridge_id [introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/241952) in GitLab 19.2 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named ci_pipeline_otlp_trace_correlation. Disabled by default.
- object_attributes.root_pipeline_id, bridges, and source_pipeline.bridge_id [generally available](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/260524) in GitLab 19.5. Feature flag ci_pipeline_otlp_trace_correlation removed.
- builds[].exit_code and bridges[].exit_code [introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/637131) in GitLab 19.6.

Pipeline events are triggered when the status of a pipeline changes.

Pipeline webhooks triggered by blocked users are not processed.

Pipeline webhooks expose object_attributes.name.

The payload also includes these attributes for pipeline relationships:

- object_attributes.root_pipeline_id: The ID of the top-level pipeline in a parent-child pipeline hierarchy.
  If the pipeline is not a child pipeline, the value is the ID of the pipeline itself.
- bridges: The trigger jobs in the pipeline.
  Each entry has the same attributes as a builds entry, except artifacts_file, and includes "bridge": true.
  For bridges, runner and exit_code are always null.
- source_pipeline.bridge_id: The ID of the upstream trigger job that created the pipeline.
  The value is null if the upstream job is not a trigger job.
  source_pipeline is included only when the pipeline has an upstream pipeline.
- builds[].exit_code: The exit code that GitLab stored when the job failed.
  GitLab stores values from 0 to 32767, so a larger exit code is stored as 32767.
  The value is null if the job didn't fail or the runner reported no exit code.

Request header:

```plaintext
X-Gitlab-Event: Pipeline Hook
```

## Pipeline events (cont. 1)

Payload example:
