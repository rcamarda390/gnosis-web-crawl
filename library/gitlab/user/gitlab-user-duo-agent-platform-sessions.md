---
title: "Sessions"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/duo_agent_platform/sessions
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Sessions."
relates_to:
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform-sessions-2.md
---

# Sessions

> Source: https://docs.gitlab.com/user/duo_agent_platform/sessions · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Sessions.

- Tier: Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

Sessions show the status and execution data for the agents and flows you've run.

Sessions are created by GitLab Duo Agentic Chat and foundational flows in the IDE or UI. Examples include:

- Flows that are executed on a runner, like the [Fix CI/CD Pipeline Flow](https://docs.gitlab.com/ci/pipelines/fix_pipeline.md).
  These sessions are visible in the UI under AI > Sessions.
- Flows that run in the IDE, like the [Software Development Flow](https://docs.gitlab.com/editor_extensions/software_development.md).
  These sessions are visible in the IDE, on the Flows tab, under Sessions.
  In VS Code and JetBrains IDEs, the Flows tab is available only in the
  [classic layout](by-subject/gitlab/user/gitlab-user-gitlab-duo-chat-agentic-chat.md).
- Sessions created by GitLab Duo Chat. These sessions are visible on the right sidebar
  by selecting GitLab Duo Chat history.
- Flows that are invoked by automations. These sessions are visible in the UI under AI > Sessions.

## View sessions for your project

Prerequisites:

- You must have the Developer, Maintainer, or Owner role for the project.

To view sessions for your project:

1. In the top bar, select Search or go to and find your project.
1. In the left sidebar, select AI > Sessions.
1. Select any session to view more details.

## View sessions you've triggered

To view sessions you've triggered:

1. In the right sidebar, select GitLab Duo sessions.
1. Select any session to view more details.
1. Optional. Filter the details to show all logs or a concise subset only.

### Triage sessions in the session inbox

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/616493) in GitLab 19.4 as an
  [experiment](https://docs.gitlab.com/policy/development_stages_support.md#experiment)
  [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named
  duo_panel_session_inbox. Disabled by default.
- [Changed](https://gitlab.com/gitlab-org/gitlab/-/issues/621748) in GitLab 19.5 to also
  require the GitLab Duo experiment and beta features setting.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/issues/634559) in GitLab 19.6.
  Feature flag duo_panel_session_inbox removed. The GitLab Duo experiment and beta features
  setting is no longer required.

The session list in the right sidebar has two tabs: Needs a decision and All.
Needs a decision shows sessions that wait for you to approve or respond to an agent action.
All shows every session you've triggered.

## GitLab Duo Agentic Chat sessions

Because chats are interactive, they require a clearer separation in the UI.
You can think of the Chat history as a filtered view of sessions that exists
exclusively for Chats.

To browse and switch Chat sessions in the GitLab Duo CLI, see [switch sessions](by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-use.md).

## Cancel a running session

You can cancel a session that is running or waiting for input. To cancel a session:

1. In the top bar, select Search or go to and find your project.
1. In the left sidebar, select AI > Sessions.
1. On the Details tab, scroll to the bottom.
1. Select Cancel session.
1. In the confirmation dialog, select Cancel session to confirm.

After cancellation:

- The session status changes to Stopped.
- The session cannot be resumed or restarted.
