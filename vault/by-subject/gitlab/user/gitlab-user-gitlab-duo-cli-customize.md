---
title: "Customize the GitLab Duo CLI"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo_cli/customize
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Customize the GitLab Duo CLI."
relates_to: ["gitlab-user-gitlab-duo-cli-customize-2"]
---

# Customize the GitLab Duo CLI

> Source: https://docs.gitlab.com/user/gitlab_duo_cli/customize · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Customize the GitLab Duo CLI.

{{< details >}}

- Tier: Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

{{< /details >}}

{{< history >}}

- Environment variable and option to enable user-level Agent Skills [introduced](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/releases/v8.83.0) in GitLab Duo CLI 8.83.0 as an [experiment](../../policy/development_stages_support.md#experiment), during the GitLab 19.0 release.

{{< /history >}}

The GitLab Duo CLI supports the following customizations:

- Use hooks to run custom commands at specific points in the GitLab Duo CLI lifecycle.
- Use custom slash commands to better align the CLI with your workflow or use case.
- Use plugins to install Agent Skills, custom slash commands, and Model Context Protocol (MCP)
  servers from a marketplace.
- Use [custom instructions](../duo_agent_platform/customize/_index.md) set for
  the GitLab Duo Agent Platform to match your workflow, coding standards, or
  project requirements.

## Hooks

{{< details >}}

- Status: Experiment

{{< /details >}}

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/work_items/2209) as an [experiment](../../policy/development_stages_support.md#experiment) in GitLab Duo CLI 8.95.0, during the GitLab 19.1 release.

{{< /history >}}

Use hooks to run custom commands at specific points in the GitLab Duo CLI lifecycle.

For example, you can inject additional context into every new chat session by running
a script that gathers information about your environment.

The GitLab Duo CLI supports hooks at two levels:

- User-level (global): Apply to all of your projects.
- Project-level: Apply only to a specific project. Project-level hooks are disabled by default to
  prevent running arbitrary code from checked-out repositories.

When both user-level and project-level `hooks.json` files exist, the CLI merges the hooks and runs
the user-level ones first.

> [!note]
> For security reasons, sensitive environment variables (`GITLAB_TOKEN`, `GITLAB_OAUTH_TOKEN`, `CI_JOB_TOKEN`) are excluded from hook processes.

## Hook execution

When a hook runs, the GitLab Duo CLI:

1. Sends a JSON object to the command's standard input with session metadata:

   ```json
   {
     "session_id": "abc-123",
     "cwd": "/path/to/project",
     "transcript_path": "",
     "hook_event_name": "SessionStart",
     "source": "startup"
   }
   ```

1. Sets environment variables `DUO_SESSION_ID` and `DUO_PROJECT_DIR` for the
   hook process.
1. Collects the command's standard output as additional context for the session.

The hook can return plain text on standard output, or a JSON object:

```json
{
  "hookSpecificOutput": {
    "hookEventName": "SessionStart",
    "additionalContext": "Your context string here"
  }
}
```

If the hook exits with a non-zero status or times out, it is logged as a warning
but does not block the session from starting.
