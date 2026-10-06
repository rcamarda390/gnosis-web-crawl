---
title: "Set up the GitLab Duo CLI: Authenticate with environment variables"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo_cli/set_up
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Set up the GitLab Duo CLI: Authenticate with environment variables."
relates_to: ["gitlab-user-gitlab-duo-cli-set-up"]
---

# Set up the GitLab Duo CLI

> Source: https://docs.gitlab.com/user/gitlab_duo_cli/set_up · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Set up the GitLab Duo CLI: Authenticate with environment variables.

## Authenticate with environment variables

Prerequisites:

- A [personal access token](../profile/personal_access_tokens.md) with `api` permissions.

The GitLab Duo CLI respects standard proxy environment variables:

- `HTTP_PROXY` or `http_proxy`: Proxy URL for HTTP requests.
- `HTTPS_PROXY` or `https_proxy`: Proxy URL for HTTPS requests.
- `NO_PROXY` or `no_proxy`: Comma-separated list of hosts to exclude from proxying.

To authenticate with environment variables:

1. Set `GITLAB_TOKEN` or `GITLAB_OAUTH_TOKEN` to your personal access token.

   ```shell
   export GITLAB_TOKEN="<your-personal-access-token>"
   ```

1. Optional. Set `GITLAB_BASE_URL` or `GITLAB_URL` to your custom GitLab instance URL, for example `https://gitlab.example.com`. The default is `https://gitlab.com`.

   ```shell
   export GITLAB_BASE_URL="<your-instance-url>"
   ```

This method is useful for headless mode, CI/CD pipelines, and scripted workflows
where interactive authentication is not possible.

## Related topics

- [GitLab Duo CLI complete reference](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/blob/main/packages/cli/app/docs/cli-reference.md)
- [Security considerations for editor extensions](../../editor_extensions/security_considerations.md)
- [GitLab CLI](https://docs.gitlab.com/cli/)
