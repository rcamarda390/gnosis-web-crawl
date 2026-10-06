---
title: "GitLab Duo CLI (duo): File location"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo_cli
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab Duo CLI (duo): File location."
relates_to: ["gitlab-user-gitlab-duo-cli"]
---

# GitLab Duo CLI (duo)

> Source: https://docs.gitlab.com/user/gitlab_duo_cli · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab Duo CLI (duo): File location.

## File location

The GitLab Duo CLI reads the file from a fixed location that can't be changed:

| Operating system                  | Path                                                            |
|-----------------------------------|-----------------------------------------------------------------|
| Linux and other operating systems | `/etc/gitlab/duo/settings.managed.json`                         |
| macOS                             | `/Library/Application Support/GitLab/duo/settings.managed.json` |
| Windows                           | `C:\Program Files\GitLab\duo\settings.managed.json`             |

Restrict write access to system administrators and grant read-only access
to all other users.

The GitLab Duo CLI reads the file when it starts.
Changes to the file apply the next time users start the GitLab Duo CLI.

In Windows Subsystem for Linux (WSL), the GitLab Duo CLI reads the Linux path inside the
distribution, and Windows group policy does not apply.

## File format

The file must contain a JSON object, and can include comments (`//` and `/* */`) and trailing commas.

The following example sets every setting you can enforce:

```json
{
  "telemetry": {
    "enabled": false
  },
  "showWorkItemsInNewSessions": true,
  "goalFlowInWelcomePrompts": true,
  "notifications": {
    "channel": "auto" // or "disabled"
  },
}
```

## Update the GitLab Duo CLI

To install the GitLab Duo CLI for the first time, see [set up](set_up.md).

To manually update the GitLab Duo CLI to the latest version, run the command for your setup:

{{< tabs >}}

{{< tab title="glab" >}}

```shell
glab duo cli --update
```

{{< /tab >}}

{{< tab title="duo" >}}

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

To get the latest version of the CLI, uninstall the npm package with `npm uninstall --global @gitlab/duo-cli`,
then run the previous script to install the compiled binary instead.

{{< /tab >}}

{{< /tabs >}}

## Contribute to the GitLab Duo CLI

For information on contributing to the GitLab Duo CLI, see the
[development guide](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/blob/main/packages/cli/app/docs/development.md).

## Related topics

- [GitLab Duo CLI complete reference](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/blob/main/packages/cli/app/docs/cli-reference.md)
- [Security considerations for editor extensions](../../editor_extensions/security_considerations.md)
- [GitLab CLI](https://docs.gitlab.com/cli/)
- [Customize GitLab Duo Agent Platform](../duo_agent_platform/customize/_index.md)
