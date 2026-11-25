---
title: "GitLab Duo CLI reference"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo_cli/reference
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Duo CLI reference."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-reference-2.md
---

# GitLab Duo CLI reference

> Source: https://docs.gitlab.com/user/gitlab_duo_cli/reference · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Duo CLI reference.

- Tier: Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

Use these options, commands, and environment variables when you start or run the GitLab Duo CLI.

This is not a complete list. For a full reference, see the
[GitLab Duo CLI complete reference](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/blob/main/packages/cli/app/docs/cli-reference.md).

## Options

The GitLab Duo CLI supports these options:

- -C, --cwd <path>: Change the working directory.
- -h, --help: Display help for the GitLab Duo CLI or a specific command. For example, duo --help or
  duo run --help.
- -v, --version: Display version information.
- --model <model>: Select the AI model to use for the session.
- --startup-cards [value]: Show the [welcome and onboarding cards](by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-use.md) when a
  session starts.

For a complete list of options, see the GitLab Duo CLI complete reference.

## Commands

The following commands are available for each setup:

glab:

- glab duo cli: Start interactive mode.
- glab duo cli log: View and manage logs.
- glab duo cli run: Start headless mode.

duo:

- duo: Start interactive mode.
- duo config: Manage the configuration and authentication settings.
- duo log: View and manage logs.
- duo run: Start headless mode.

For a complete list of commands, see the GitLab Duo CLI complete reference.

## Environment variables

- AI_AGENT environment variable [introduced](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/releases/v8.95.0) in GitLab Duo CLI 8.95.0, during the GitLab 19.0 release.

You can configure the GitLab Duo CLI using environment variables:

- DUO_WORKFLOW_GIT_HTTP_PASSWORD: Git HTTP authentication password.
- DUO_WORKFLOW_GIT_HTTP_USER: Git HTTP authentication username.
- GITLAB_BASE_URL or GITLAB_URL: GitLab instance URL.
- GITLAB_DUO_MODEL: AI model to use for the session.
- GITLAB_HOST: GitLab instance URL or hostname for GITLAB_TOKEN, shared with the GitLab CLI
  and editor extensions. GITLAB_BASE_URL and GITLAB_URL take priority. For details, see
  [configure with environment variables](by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-set-up.md).
- GITLAB_OAUTH_TOKEN or GITLAB_TOKEN: Authentication token.
- STARTUP_CARDS: Show the [welcome and onboarding cards](by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-use.md) when a session
  starts.

When the GitLab Duo CLI runs a command on your behalf, it sets the AI_AGENT environment variable
in that process. Scripts and tools can read AI_AGENT to detect that they are running in an
AI-driven execution.

For a complete list of environment variables, see the GitLab Duo CLI complete reference.
