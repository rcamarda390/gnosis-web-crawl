---
title: "Searching in GitLab: Search for a commit SHA"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/search
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Searching in GitLab: Search for a commit SHA."
relates_to:
  - by-subject/gitlab/user/gitlab-user-search.md
  - by-subject/gitlab/user/gitlab-user-search-3.md
---

# Searching in GitLab

> Source: https://docs.gitlab.com/user/search · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Searching in GitLab: Search for a commit SHA.

## Search for a commit SHA

To search for a commit SHA:

1. In the top bar, select Search or go to and find your project.
1. Select Search or go to again and type the commit SHA you want to search for.
1. Press <kbd>Enter</kbd> to search, or select from the list.

If a single result is returned, GitLab redirects to the commit result
and gives you the option to return to the search results page.

## Syntax

Basic search uses exact substring matching with the following options:

| Syntax       | Description                                     | Example |
|--------------|-------------------------------------------------|---------|
| filename:  | Filename                                        | filename:*spec.rb |
| path:      | Repository location (full or partial matches)   | path:spec/workers/ |
| extension: | File extension without . (exact matches only) | extension:js |

### Examples

| Query                                 | Description |
|---------------------------------------|-------------|
| rails -filename:gemfile.lock        | Returns rails in all files except the gemfile.lock file. |
| helper -extension:yml -extension:js | Returns helper in all files except files with a .yml or .js extension. |
| helper path:lib/git                 | Returns helper in all files with a lib/git* path (for example, spec/lib/gitlab). |
