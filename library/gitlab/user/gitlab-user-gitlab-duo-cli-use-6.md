---
title: "Use the GitLab Duo CLI: Image requirements"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo_cli/use
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Use the GitLab Duo CLI: Image requirements."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-use.md
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-use-5.md
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-use-7.md
---

# Use the GitLab Duo CLI

> Source: https://docs.gitlab.com/user/gitlab_duo_cli/use · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use the GitLab Duo CLI: Image requirements.

## Image requirements

To use an image as context, the image must meet the following requirements:

- Format: PNG, JPEG, or WebP file
- Size: 10 MB or smaller
- Dimensions: Not wider or taller than 8,000 pixels

## Example prompts

You can ask GitLab Duo CLI to fix a UI bug shown in a screenshot attached to an issue:

```plaintext
Look at the screenshot attached to issue 1234 and fix the alignment bug it shows.
```

You can ask GitLab Duo CLI to explain an architecture diagram:

```plaintext
Read docs/architecture.png, explain the data flow, and identify any single points of failure.
```

You can ask GitLab Duo CLI to turn a whiteboard photo into a design document:

```plaintext
Read whiteboard.jpg and turn it into a design document in docs/design.md.
```

## Select a model

- [Introduced](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/releases/v8.68.0) model selection option and environment variable in GitLab Duo CLI 8.68.0, during the GitLab 18.10 release.
- [Introduced](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/releases/v8.76.0) model selection slash command in GitLab Duo CLI 8.76.0, during the GitLab 18.10 release.

You can select a model for interactive mode or headless mode.

## For interactive mode

The model you select persists across sessions, and you can switch models
mid-conversation without losing context.

Prerequisites:

- GitLab Duo CLI 8.76.0 or later.

To select a model for interactive mode:

1. In interactive mode, type /model and press <kbd>Enter</kbd>.
1. Use the arrow keys to scroll through the list of available models, or enter a model name to
   filter the list.
1. Select a model and press <kbd>Enter</kbd> to switch to it.

## For headless mode

The model you select does not persist across sessions.

Prerequisites:

- GitLab Duo CLI 8.68.0 or later.

To select a model for headless mode:

1. Find the [gitlab_identifier for the model](https://gitlab.com/gitlab-org/modelops/applied-ml/code-suggestions/ai-assist/-/blob/HEAD/ai_gateway/model_selection/models.yml).
1. When you run the GitLab Duo CLI, set the --model option or the GITLAB_DUO_MODEL environment
   variable to the gitlab_identifier value.

glab:

   Use the --model option:

   ```shell
   glab duo cli --model <gitlab_identifier_for_the_model>
   ```

   Use the GITLAB_DUO_MODEL environment variable:

   ```shell
   GITLAB_DUO_MODEL=<gitlab_identifier_for_the_model> glab duo cli
   ```

   For example, to use [GPT-5-Codex - OpenAI](https://gitlab.com/gitlab-org/modelops/applied-ml/code-suggestions/ai-assist/-/blob/HEAD/ai_gateway/model_selection/models.yml#L448):

   ```shell
   glab duo cli --model gpt_5_codex
   ```

   ```shell
   GITLAB_DUO_MODEL=gpt_5_codex glab duo cli
   ```

duo:

   Use the --model option:

   ```shell
   duo --model <gitlab_identifier_for_the_model>
   ```

   Use the GITLAB_DUO_MODEL environment variable:

   ```shell
   GITLAB_DUO_MODEL=<gitlab_identifier_for_the_model> duo
   ```

   For example, to use [GPT-5-Codex - OpenAI](https://gitlab.com/gitlab-org/modelops/applied-ml/code-suggestions/ai-assist/-/blob/HEAD/ai_gateway/model_selection/models.yml#L448):

   ```shell
   duo --model gpt_5_codex
   ```

   ```shell
   GITLAB_DUO_MODEL=gpt_5_codex duo
   ```

## Switch sessions

GitLab Duo Chat sessions store your conversation history and workflow data, and are shared across
the GitLab Duo CLI, the GitLab UI, and editor extensions.

For example, you can start a conversation in your browser and continue it in your terminal.

To browse and switch to a session:

1. In interactive mode, type /sessions and press <kbd>Enter</kbd>.
1. Use the arrow keys to scroll through the list of available sessions, or enter text to filter the
   list.
1. Select a session and press <kbd>Enter</kbd>.

To switch to a session in headless mode, use the --existing-session-id option.

## Model Context Protocol (MCP) connections

To connect the GitLab Duo CLI to local or remote MCP servers, use the same MCP configuration
as the GitLab IDE extensions. For instructions, see [configure MCP servers](https://docs.gitlab.com/user/gitlab_duo/model_context_protocol/mcp_clients.md#configure-mcp-servers).
