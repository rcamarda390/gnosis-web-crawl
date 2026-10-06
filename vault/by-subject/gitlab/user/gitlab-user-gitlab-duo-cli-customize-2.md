---
title: "Customize the GitLab Duo CLI: Create hooks"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo_cli/customize
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Customize the GitLab Duo CLI: Create hooks."
relates_to: ["gitlab-user-gitlab-duo-cli-customize", "gitlab-user-gitlab-duo-cli-customize-3"]
---

# Customize the GitLab Duo CLI

> Source: https://docs.gitlab.com/user/gitlab_duo_cli/customize · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Customize the GitLab Duo CLI: Create hooks.

## Create hooks

The GitLab Duo CLI supports the `SessionStart` event, which runs when a new session starts or an existing
session resumes.

To create a hook:

1. Create a `hooks.json` file:
   - For a user-level hook:
     - On Linux or macOS, create the file at `~/.gitlab/duo/hooks.json`.
     - On Windows, create the file at `%APPDATA%\GitLab\duo\hooks.json`.
   - For a project-level hook, create the file in the root of your project: `<project>/.gitlab/duo/hooks.json`.
1. Define your hooks in the file.
   - Create a matcher group for each `SessionStart` event source that should trigger the hook (`startup`
     or `resume`).
   - Each matcher group has an optional regex `matcher` value and an array of command hooks:

     | Field | Description |
     |-------|-------------|
     | `matcher` | Optional. Regex tested against the event source (`startup` or `resume` for `SessionStart`). Omit to match all. |
     | `hooks[].type` | Must be `"command"`. |
     | `hooks[].command` | A shell command to execute. |
     | `hooks[].timeout` | Optional. Timeout in seconds. Default: 30. |

   - For example:

     ```json
     {
       "hooks": {
         "SessionStart": [
           {
             "matcher": "startup",
             "hooks": [
               {
                 "type": "command",
                 "command": "cat ~/.my-coding-preferences.md",
                 "timeout": 10
               }
             ]
          }
         ]
       }
     }
     ```

1. If you have project-level hooks, enable them when you start the GitLab Duo CLI:

   {{< tabs >}}

   {{< tab title="glab" >}}

   ```shell
   glab duo cli --enable-project-hooks
   ```

   {{< /tab >}}

   {{< tab title="duo" >}}

   ```shell
   duo --enable-project-hooks
   ```

   {{< /tab >}}

   {{< /tabs >}}

   Alternatively, set the environment variable:

   ```shell
   export GITLAB_ENABLE_PROJECT_HOOKS=true
   ```

## Custom slash commands

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/merge_requests/3617) in GitLab Duo CLI 9.2.0, during the GitLab 19.2 release.

{{< /history >}}

Create custom slash commands for prompts you use frequently.

The GitLab Duo CLI supports custom slash commands at two levels:

- User-level: Apply to all of your projects.
- Project-level: Apply only to a specific project.

If a user-level command and a project-level command share the same name, the project-level command
takes precedence. Custom slash commands cannot override built-in slash commands or
[Agent Skills slash commands](../duo_agent_platform/customize/agent_skills.md#expose-skills-as-slash-commands).
