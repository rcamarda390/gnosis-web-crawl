---
title: "Set up the GitLab Duo CLI"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo_cli/set_up
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Set up the GitLab Duo CLI."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-set-up-2.md
---

# Set up the GitLab Duo CLI

> Source: https://docs.gitlab.com/user/gitlab_duo_cli/set_up · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Set up the GitLab Duo CLI.

- Tier: Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

You can use the GitLab Duo CLI through the [GitLab CLI](https://docs.gitlab.com/cli/) (glab). With the GitLab CLI, you get access to other GitLab features and you only need to authenticate once, using OAuth or a personal access token.

Alternatively, you can install and use the GitLab Duo CLI (duo) as a standalone AI tool, authenticating
separately with a personal access token.

Both setups support interactive and headless modes, along with all GitLab Duo CLI options, commands,
and functionality.

## Prerequisites

- GitLab 19.2 or later.
- The [prerequisites for the GitLab Duo Agent Platform](by-subject/gitlab/user/gitlab-user-duo-agent-platform.md).
- For GitLab Self-Managed and GitLab Dedicated,
  [access to the GitLab Duo CLI](by-subject/gitlab/user/gitlab-user-gitlab-duo-cli.md).
- A [default GitLab Duo namespace](https://docs.gitlab.com/user/profile/preferences.md#namespace-resolution-in-your-local-environment)
  set, or an open project that has access to GitLab Duo.

> [!note]
> If you are on GitLab 18.11 to 19.1, you can use the latest version of the GitLab Duo CLI by turning on [beta and experimental features](by-subject/gitlab/user/gitlab-user-duo-agent-platform-turn-on-off.md).

## With the GitLab CLI

Prerequisites:

- [GitLab CLI](https://docs.gitlab.com/cli/) 1.107.0 or later.
- GitLab CLI is [authenticated](https://docs.gitlab.com/cli/#authenticate-with-gitlab).

To set up the GitLab Duo CLI for use through the GitLab CLI:

1. Run the glab command for the GitLab Duo CLI:

   ```shell
   glab duo cli
   ```

1. Follow the prompts to install the GitLab Duo CLI binary.

The GitLab CLI automatically handles authentication, so you can start using the GitLab Duo CLI
immediately.

## Without the GitLab CLI

To use the GitLab Duo CLI as a standalone tool, install it and then authenticate.

## Install

To install the GitLab Duo CLI as a compiled binary, download and run the install script.

On macOS and Linux:

```shell
bash <(curl --fail --silent --show-error --location "https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/raw/main/packages/cli/app/scripts/install_duo_cli.sh")
```

On Windows:

```shell
irm "https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/raw/main/packages/cli/app/scripts/install_duo_cli.ps1" | iex
```

## Authenticate

> [!note]
> If glab is already installed and authenticated on your system when you first run duo, duo
> automatically uses glab as a credential helper. You do not need to authenticate separately. This
> requires glab 1.85.2 or later and duo 8.68.0 or later.
>
> If you authenticated duo before this feature was available and want to use glab as a
> credential helper instead, delete your authentication settings from ~/.gitlab/storage.json.

Prerequisites:

- A [personal access token](https://docs.gitlab.com/user/profile/personal_access_tokens.md) with api permissions.

To authenticate:

1. Run duo in your terminal. The first time you run the GitLab Duo CLI, a configuration screen
   appears.
1. For Instance URL, press <kbd>Enter</kbd> to accept https://gitlab.com, or enter the URL of
   your GitLab Self-Managed or GitLab Dedicated instance.
1. For Personal Access Token, enter your personal access token and press <kbd>Enter</kbd>.
   To create a token, select Create a token. The link opens the personal access token page for
   your instance with the required scope preselected.

   The GitLab Duo CLI validates the token. If validation fails, press <kbd>Enter</kbd> to enter the
   token again. After the token is verified, the GitLab Duo CLI saves the configuration and exits.
1. To start using the GitLab Duo CLI, run duo again.

To modify the configuration after initial setup, use duo config edit.
