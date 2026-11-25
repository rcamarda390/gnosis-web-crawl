---
title: "GitLab Duo CLI (duo): Update the GitLab Duo CLI"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo_cli
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Duo CLI (duo): Update the GitLab Duo CLI."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-cli.md
---

# GitLab Duo CLI (duo)

> Source: https://docs.gitlab.com/user/gitlab_duo_cli · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Duo CLI (duo): Update the GitLab Duo CLI.

## Update the GitLab Duo CLI

To install the GitLab Duo CLI for the first time, see [set up](by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-set-up.md).

To manually update the GitLab Duo CLI to the latest version, run the command for your setup:

glab:

```shell
glab duo cli --update
```

duo:

To update the compiled binary, run the install script again.

On macOS and Linux:

```shell
bash <(curl --fail --silent --show-error --location "https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/raw/main/packages/cli/app/scripts/install_duo_cli.sh")
```

On Windows:

```shell
irm "https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/raw/main/packages/cli/app/scripts/install_duo_cli.ps1" | iex
```

If you previously installed the GitLab Duo CLI through npm, it no longer receives updates.

To get the latest version of the CLI, uninstall the npm package with npm uninstall --global @gitlab/duo-cli,
then run the previous script to install the compiled binary instead.

## Contribute to the GitLab Duo CLI

For information on contributing to the GitLab Duo CLI, see the
[development guide](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/blob/main/packages/cli/app/docs/development.md).

## Related topics

- [GitLab Duo CLI complete reference](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/blob/main/packages/cli/app/docs/cli-reference.md)
- [Security considerations for editor extensions](https://docs.gitlab.com/editor_extensions/security_considerations.md)
- [GitLab CLI](https://docs.gitlab.com/cli/)
- [Customize GitLab Duo Agent Platform](by-subject/gitlab/user/gitlab-user-duo-agent-platform-customize.md)
