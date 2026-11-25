---
title: "Customize the GitLab Duo CLI: Create a custom slash command"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo_cli/customize
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Customize the GitLab Duo CLI: Create a custom slash command."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-customize.md
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-customize-2.md
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-customize-4.md
---

# Customize the GitLab Duo CLI

> Source: https://docs.gitlab.com/user/gitlab_duo_cli/customize · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Customize the GitLab Duo CLI: Create a custom slash command.

## Create a custom slash command

To create a custom slash command, you create a Markdown file.

The filename is the command name, and the file content is the prompt.

For example, a file named daily.md creates the /daily command:

1. Create a commands directory:
   - For a project-level command, create the directory in the root of your project:
     <project>/.agents/commands/.
   - For a user-level command, use one of the following locations:
     - To keep your commands with your other GitLab Duo customization files:
       - On Linux or macOS, create the directory at ~/.gitlab/duo/commands/.
       - On Windows, create the directory at %APPDATA%\GitLab\duo\commands\.
       - If you have set GLAB_CONFIG_DIR or XDG_CONFIG_HOME, use $GLAB_CONFIG_DIR/commands/
         or $XDG_CONFIG_HOME/gitlab/duo/commands/. If both are set, GLAB_CONFIG_DIR takes
         priority.
     - To share commands with other AI tools:
       - On Linux or macOS, create the directory at ~/.agents/commands/.
       - On Windows, create the directory at %USERPROFILE%\.agents\commands\.
1. In the directory, create a Markdown file.
   Use the command name as the filename.
   Command names must start with a letter or number, and can contain only letters, numbers,
   hyphens, and underscores.
1. Add the prompt to the file.
1. Optional. Add a description field in YAML front matter at the top of the file.
   The description appears next to the command in the slash command menu.

   For example, a /daily command defined in daily.md:

   ```markdown
   ---
   description: Prepare a daily report
   ---

   Use `glab todo list` to fetch my open TODO items. Give me a concise morning report ranked by priority.
   ```

1. Restart the GitLab Duo CLI. The CLI discovers custom slash commands when it starts.

## Use a custom slash command

In interactive mode, enter the slash command at the prompt and press <kbd>Enter</kbd>.
The GitLab Duo CLI sends the file content as the prompt.

Any text you enter after the command name is added to the end of the prompt.

Use additional text to customize what the custom slash command does.

For example, /daily prioritize my milestone deliverables.

## Plugins

- Status: Experiment

- [Introduced](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/releases/v9.10.0) as an [experiment](https://docs.gitlab.com/policy/development_stages_support.md#experiment) in GitLab Duo CLI 9.10.0, during the GitLab 19.3 release.
- [Support for the Agent Plugins specification introduced](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/work_items/2830) in GitLab Duo CLI 9.15.0, during the GitLab 19.4 release.

Use plugins to extend the GitLab Duo CLI with additional capabilities.

A plugin is a directory that bundles extensions for the GitLab Duo CLI. A plugin can bundle
[Agent Skills](https://docs.gitlab.com/user/duo_agent_platform/customize/agent_skills.md),
custom slash commands, and
[MCP servers](https://docs.gitlab.com/user/gitlab_duo/model_context_protocol/mcp_clients.md).

A marketplace is a catalog of available plugins in a Git repository or a local
directory. The marketplace.json file lists the available plugins and where to
find them.

To use a plugin, you register the marketplace that contains it, then install the plugin from that
marketplace. Plugins are identified as <plugin>@<marketplace>.

For compatibility with the existing community plugin ecosystem, the GitLab Duo CLI also reads
.claude-plugin/marketplace.json files. Existing plugin marketplaces work with the GitLab Duo CLI
without modification.

The GitLab Duo CLI also supports plugins that follow the
[Agent Plugins specification](https://agent-plugins.org), an open, vendor-neutral standard for
packaging AI agent components.

Prerequisites:

- [Set up the GitLab Duo CLI](by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-set-up.md).
- Git, if you want to add a marketplace from a Git repository.
