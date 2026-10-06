---
title: "Use the GitLab Duo CLI: For interactive mode"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo_cli/use
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Use the GitLab Duo CLI: For interactive mode."
relates_to: ["gitlab-user-gitlab-duo-cli-use", "gitlab-user-gitlab-duo-cli-use-4", "gitlab-user-gitlab-duo-cli-use-6"]
---

# Use the GitLab Duo CLI

> Source: https://docs.gitlab.com/user/gitlab_duo_cli/use · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Use the GitLab Duo CLI: For interactive mode.

## For interactive mode

The model you select persists across sessions, and you can switch models
mid-conversation without losing context.

Prerequisites:

- GitLab Duo CLI 8.76.0 or later.

To select a model for interactive mode:

1. In interactive mode, type `/model` and press <kbd>Enter</kbd>.
1. Use the arrow keys to scroll through the list of available models, or enter a model name to
   filter the list.
1. Select a model and press <kbd>Enter</kbd> to switch to it.

## For headless mode

The model you select does not persist across sessions.

Prerequisites:

- GitLab Duo CLI 8.68.0 or later.

To select a model for headless mode:

1. Find the [`gitlab_identifier` for the model](https://gitlab.com/gitlab-org/modelops/applied-ml/code-suggestions/ai-assist/-/blob/HEAD/ai_gateway/model_selection/models.yml).
1. When you run the GitLab Duo CLI, set the `--model` option or the `GITLAB_DUO_MODEL` environment
   variable to the `gitlab_identifier` value.

   {{< tabs >}}

   {{< tab title="glab" >}}

   Use the `--model` option:

   ```shell
   glab duo cli --model <gitlab_identifier_for_the_model>
   ```

   Use the `GITLAB_DUO_MODEL` environment variable:

   ```shell
   GITLAB_DUO_MODEL=<gitlab_identifier_for_the_model> glab duo cli
   ```

   For example, to use [`GPT-5-Codex - OpenAI`](https://gitlab.com/gitlab-org/modelops/applied-ml/code-suggestions/ai-assist/-/blob/HEAD/ai_gateway/model_selection/models.yml#L448):

   ```shell
   glab duo cli --model gpt_5_codex
   ```

   ```shell
   GITLAB_DUO_MODEL=gpt_5_codex glab duo cli
   ```

   {{< /tab >}}

   {{< tab title="duo" >}}

   Use the `--model` option:

   ```shell
   duo --model <gitlab_identifier_for_the_model>
   ```

   Use the `GITLAB_DUO_MODEL` environment variable:

   ```shell
   GITLAB_DUO_MODEL=<gitlab_identifier_for_the_model> duo
   ```

   For example, to use [`GPT-5-Codex - OpenAI`](https://gitlab.com/gitlab-org/modelops/applied-ml/code-suggestions/ai-assist/-/blob/HEAD/ai_gateway/model_selection/models.yml#L448):

   ```shell
   duo --model gpt_5_codex
   ```

   ```shell
   GITLAB_DUO_MODEL=gpt_5_codex duo
   ```

   {{< /tab >}}

   {{< /tabs >}}

## Switch sessions

GitLab Duo Chat sessions store your conversation history and workflow data, and are shared across
the GitLab Duo CLI, the GitLab UI, and editor extensions.

For example, you can start a conversation in your browser and continue it in your terminal.

To browse and switch to a session:

1. In interactive mode, type `/sessions` and press <kbd>Enter</kbd>.
1. Use the arrow keys to scroll through the list of available sessions, or enter text to filter the
   list.
1. Select a session and press <kbd>Enter</kbd>.

To switch to a session in headless mode, use the `--existing-session-id` option.

## Model Context Protocol (MCP) connections

To connect the GitLab Duo CLI to local or remote MCP servers, use the same MCP configuration
as the GitLab IDE extensions. For instructions, see [configure MCP servers](../gitlab_duo/model_context_protocol/mcp_clients.md#configure-mcp-servers).

## Related topics

- [GitLab Duo CLI complete reference](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/blob/main/packages/cli/app/docs/cli-reference.md)
- [Security considerations for editor extensions](../../editor_extensions/security_considerations.md)
- [GitLab CLI](https://docs.gitlab.com/cli/)
- [Customize GitLab Duo Agent Platform](../duo_agent_platform/customize/_index.md)
- [GitLab Duo Agent Platform sessions](../duo_agent_platform/sessions/_index.md)

## Troubleshooting

When working with the GitLab Duo CLI, you might encounter the following issues.
