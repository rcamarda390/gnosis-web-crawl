---
title: "GitLab Duo Agent Platform context"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/duo_agent_platform/context
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Duo Agent Platform context."
relates_to:
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform-context-2.md
---

# GitLab Duo Agent Platform context

> Source: https://docs.gitlab.com/user/duo_agent_platform/context · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Duo Agent Platform context.

GitLab Duo uses context to make decisions and offer suggestions.
Context can be available in these ways:

- Always
- Based on your location, so the context changes when you go to another page.
- When referenced explicitly, for example when you mention the information by URL, ID, or file path.

You can also manage context exclusions to keep project content out of that context.

## Context available to GitLab Duo

- Page title and URL [added](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/209186) to Agentic Chat context in GitLab 18.6.
- Your username [added](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/270494) to the context in GitLab 19.6.

The following table shows when each type of context is available:

| Context | GitLab Duo Agentic Chat | Software development flow |
|---------|-------------------------|---------------------------|
| Your GitLab username[^username] | Always | Always |
| GitLab documentation | Always | Not available |
| General programming knowledge, best practices, and language specifics | Always | Always |
| Files in your project that Git tracks | Always | Always |
| Results from the [Search API](https://docs.gitlab.com/api/search.md) | Always | Always |
| Current page title and URL in the GitLab UI | Based on location | Not available |
| Files open in your IDE[^open] | Based on location | Based on location |
| Files, including images[^ide] (PNG, JPEG, WebP) | When referenced | When referenced |
| Images attached to issues, merge requests, and epics[^ide] | When referenced | When referenced |
| Epics, issues, and merge requests | When referenced | When referenced |
| Pipelines | When referenced, including job logs | When referenced, for the merge request pipeline status only |
| Commits | When referenced | Not available |
| Work items | When referenced | When referenced |
| Wiki pages | When referenced | Not available |

[^ide]: Images are available only in your IDE. For attached images, give the upload reference
    as it appears in the Markdown.
    For an attachment outside the current project, give its full URL.
    For more information, see
    [image requirements](https://docs.gitlab.com/user/project/merge_requests/developer.md#image-requirements).

[^open]: To stop GitLab Duo from using a file as context, close the file in your IDE.

## Context available to GitLab Duo (cont. 1)

[^username]: GitLab Duo uses your username to recognize you in issues, merge requests, and comments.
    Sessions that a service account owns do not get a username.

Unlike GitLab Duo Non-Agentic Chat, Agentic Chat can search for referenced resources without exact IDs or URLs.
For example, you can ask "Find the merge request about authentication" and Agentic Chat searches for relevant merge requests.

Agentic Chat also looks up the context it needs from SDLC data, GitLab Orbit, MCP clients, and custom instructions.
