---
title: "Use the GitLab Duo CLI"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo_cli/use
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Use the GitLab Duo CLI."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-use-2.md
---

# Use the GitLab Duo CLI

> Source: https://docs.gitlab.com/user/gitlab_duo_cli/use · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use the GitLab Duo CLI.

- Tier: Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

You can use the GitLab Duo CLI in two modes:

- Interactive mode: Provides a chat experience similar to GitLab Duo Chat in the GitLab UI or in
  editor extensions. Supports build, plan, and auto modes.
- Headless mode: Enables non-interactive use in runners, scripts, and other automated workflows.

## Prerequisites

- The GitLab Duo CLI installed and [set up](by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-set-up.md).
- A [default GitLab Duo namespace](https://docs.gitlab.com/user/profile/preferences.md#namespace-resolution-in-your-local-environment)
  set, or an open project that has access to GitLab Duo.

## Interactive mode

To use the GitLab Duo CLI in interactive mode:

1. Based on your setup, enter the command to start interactive mode:

glab:

   ```shell
   glab duo cli
   ```

duo:

   ```shell
   duo
   ```

1. The prompt > appears in your terminal window. After the prompt, enter your question or
   request and press <kbd>Enter</kbd>.

   For example:

   ```plaintext
   What is this repository about?

   Which issues need my attention?

   Help me implement issue 15.

   The pipelines in MR 23 are failing. Please help me fix them.
   ```

To cancel a response while the GitLab Duo CLI is working, press <kbd>Escape</kbd>.
The GitLab Duo CLI stops the current operation and returns to the prompt.

Use the <kbd>↑</kbd> key to view your prompt history, or <kbd>Control</kbd>+<kbd>R</kbd> to search it.

When you start a new session, the prompt placeholder might show a tip about a GitLab Duo CLI feature.

## Startup cards

- Welcome card [introduced](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/releases/v9.11.0) in GitLab Duo CLI 9.11.0, during the GitLab 19.4 release.
- --startup-cards option and STARTUP_CARDS environment variable [introduced](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/releases/v9.17.0) in GitLab Duo CLI 9.17.0, during the GitLab 19.4 release.
- Onboarding card [introduced](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/releases/v9.28.0) in GitLab Duo CLI 9.28.0, during the GitLab 19.5 release.

Startup cards appear in your terminal when you start a new session in interactive mode:
an onboarding card on your first run, and a welcome card on later runs.
The cards do not appear when you resume an existing session.

Startup cards are enabled by default, but you can turn them off.

#### Onboarding card

The first time you run the GitLab Duo CLI on a machine, an onboarding card helps you
connect MCP servers and install
[plugins](by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-customize.md) from the GitLab marketplace.

The card displays navigation hints to select and run the steps. Completed steps show a checkmark
with the number of connected MCP servers or installed plugins.

The card stays until you send your first prompt, even after you complete both steps.
It does not appear again on later runs.

#### Welcome card

Every time you start a new session, a welcome card appears by default.
You can turn off the card with the Show work items on session start setting.

The card suggests prompts to kick off common tasks and displays navigation hints for browsing
and running prompts. For example, when you work in a GitLab project, the suggested prompts are
built from your open merge requests and issues. Otherwise, the card shows generic examples.

When you select a prompt for one of your merge requests and its source branch exists, the
prompt tells GitLab Duo to check out that branch first.

## Startup cards (cont. 1)

If the Run suggested prompts as /goal sessions setting is enabled and your
instance is GitLab 19.3 or later, the prompt to address review feedback runs as a /goal session.

#### Hide the startup cards

Startup cards are enabled by default. To turn them off, set --startup-cards to false:

glab:

```shell
glab duo cli --startup-cards false
```

duo:

```shell
duo --startup-cards false
```

Alternatively, set the STARTUP_CARDS environment variable to false.
If you set both, the --startup-cards option takes precedence over the environment variable.
