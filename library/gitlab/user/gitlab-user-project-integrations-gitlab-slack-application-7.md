---
title: "GitLab for Slack app: Slash commands"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations/gitlab_slack_application
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab for Slack app: Slash commands."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-integrations-gitlab-slack-application.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-gitlab-slack-application-6.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-gitlab-slack-application-8.md
---

# GitLab for Slack app

> Source: https://docs.gitlab.com/user/project/integrations/gitlab_slack_application · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab for Slack app: Slash commands.

## Slash commands

You can use slash commands to run common GitLab operations.

For the GitLab for Slack app:

- You must authorize your Slack user when you run your first slash command.
- You can replace <project> with a project full path or
  create a project alias for slash commands.

If you use [Mattermost slash commands](by-subject/gitlab/user/gitlab-user-project-integrations-mattermost-slash-commands.md) instead:

- Replace /gitlab with the trigger name you've configured for these integrations.
- Remove <project>.

The following slash commands are available for GitLab:

| Command | Description |
| ------- | ----------- |
| /gitlab help | Shows all available slash commands. |
| /gitlab <project> issue show <id> | Shows the issue with the ID <id>. |
| /gitlab <project> issue new <title> <kbd>Shift</kbd>+<kbd>Enter</kbd> <description> | Creates an issue with the title <title> and description <description>. |
| /gitlab <project> issue search <query> | Shows up to five issues that match <query>. |
| /gitlab <project> issue move <id> to <project> | Moves the issue with the ID <id> to <project>. |
| /gitlab <project> issue close <id> | Closes the issue with the ID <id>. |
| /gitlab <project> issue comment <id> <kbd>Shift</kbd>+<kbd>Enter</kbd> <comment> | Adds a comment with the comment body <comment> to the issue with the ID <id>. |
| /gitlab <project> deploy <from> to <to> | Deploys from the <from> environment to the <to> environment. |
| /gitlab <project> run <job name> <arguments> | Executes the [ChatOps](by-subject/gitlab/ci/gitlab-ci-chatops.md) job <job name> on the default branch. |
| /gitlab incident declare | Opens a dialog to [create an incident from Slack](https://docs.gitlab.com/operations/incident_management/slack.md). |
{.sortable}

## deploy command

To deploy to an environment, GitLab tries to find a manual deployment action in the pipeline.

If only one deployment action is defined for an environment, that action is triggered.
If more than one deployment action is defined, GitLab tries to find an action name
that matches the environment name.

The command returns an error if GitLab cannot find a matching deployment action.

## Create a project alias

In the GitLab for Slack app, slash commands use a project full path by default.
You can use a project alias instead.

To create a project alias for slash commands in the GitLab for Slack app:

1. In the top bar, select Search or go to and find your project.
1. In the left sidebar, select Settings > Integrations.
1. Select GitLab for Slack app.
1. Next to the project path or alias, select Edit.
1. Enter the new alias and select Save changes.

If an alias collision occurs in a Slack workspace (for example, multiple projects or groups attempt to use the same alias), GitLab automatically assigns a fallback alias
in the following format:

- For projects: p-<project_id> (for example, p-12345)
- For groups: g-<group_id> (for example, g-67890)

You can use these fallback aliases in slash commands when the preferred alias is unavailable.

## Slack notifications

You can receive notifications to Slack channels for certain GitLab events.
