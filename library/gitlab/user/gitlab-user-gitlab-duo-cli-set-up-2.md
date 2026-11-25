---
title: "Set up the GitLab Duo CLI: Configure with environment variables"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo_cli/set_up
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Set up the GitLab Duo CLI: Configure with environment variables."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-set-up.md
---

# Set up the GitLab Duo CLI

> Source: https://docs.gitlab.com/user/gitlab_duo_cli/set_up · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Set up the GitLab Duo CLI: Configure with environment variables.

## Configure with environment variables

- Support for GITLAB_HOST [introduced](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/releases/v10.1.0) in GitLab Duo CLI 10.1.0, during the GitLab 19.6 release.

Use environment variables to configure the GitLab Duo CLI when you:

- Run the GitLab Duo CLI in headless mode, CI/CD pipelines, or scripts, where you can't
  authenticate interactively.
- Configure developer machines centrally and want to use the same variables as the
  [GitLab CLI](https://docs.gitlab.com/cli/).

Prerequisites:

- A [personal access token](https://docs.gitlab.com/user/profile/personal_access_tokens.md) with api permissions.

The GitLab Duo CLI, the GitLab CLI, the
[GitLab for VS Code extension](https://docs.gitlab.com/editor_extensions/visual_studio_code/setup.md#configure-with-environment-variables),
and the GitLab Duo plugin for JetBrains IDEs all read GITLAB_HOST and GITLAB_TOKEN.
Use these shared variables when possible, so one configuration covers all of these tools.
Before you start the GitLab Duo CLI, set GITLAB_HOST and GITLAB_TOKEN:

| Variable       | Description |
| -------------- | ----------- |
| GITLAB_HOST  | Your GitLab instance URL or hostname. For example, https://gitlab.example.com. If you omit http:// or https://, the GitLab Duo CLI uses https://. |
| GITLAB_TOKEN | Your personal access token for GITLAB_HOST. |

For example:

```shell
export GITLAB_HOST="https://gitlab.example.com"
export GITLAB_TOKEN="<your-personal-access-token>"
```

The GitLab Duo CLI also reads these variables:

| Variable                          | Description |
| --------------------------------- | ----------- |
| GITLAB_URL or GITLAB_BASE_URL | Your GitLab instance URL, including the http:// or https://. For example, https://gitlab.example.com. Takes priority over GITLAB_HOST. |
| GITLAB_OAUTH_TOKEN              | Your authentication token. Used only when GITLAB_TOKEN is not set. |

The GitLab Duo CLI reads these variables as follows:

## Configure with environment variables (cont. 1)

- GITLAB_TOKEN takes priority over a token you saved with duo config edit and over the
  GitLab CLI credentials.
- If you set GITLAB_TOKEN without GITLAB_HOST, GITLAB_URL, or GITLAB_BASE_URL, the
  GitLab Duo CLI sends the token to the instance you saved with duo config edit, or to
  https://gitlab.com. Always set GITLAB_HOST with GITLAB_TOKEN.
- The GitLab Duo CLI does not read GITLAB_CLIENT_ID.

The GitLab Duo CLI also respects standard proxy environment variables:

- HTTP_PROXY or http_proxy: Proxy URL for HTTP requests.
- HTTPS_PROXY or https_proxy: Proxy URL for HTTPS requests.
- NO_PROXY or no_proxy: Comma-separated list of hosts to exclude from proxying.

To avoid storing a personal access token in environment variables, authenticate with OAuth instead.
Use the GitLab Duo CLI with the GitLab CLI, and do not set GITLAB_TOKEN or GITLAB_OAUTH_TOKEN.
The GitLab CLI reads GITLAB_HOST and GITLAB_CLIENT_ID itself.

## Related topics

- [GitLab Duo CLI complete reference](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/blob/main/packages/cli/app/docs/cli-reference.md)
- [Security considerations for editor extensions](https://docs.gitlab.com/editor_extensions/security_considerations.md)
- [GitLab CLI](https://docs.gitlab.com/cli/)
