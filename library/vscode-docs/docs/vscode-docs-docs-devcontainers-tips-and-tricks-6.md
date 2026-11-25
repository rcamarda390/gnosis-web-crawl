---
title: "Dev Containers Tips and Tricks: Advanced container configuration tips"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/devcontainers/tips-and-tricks.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Dev Containers Tips and Tricks: Advanced container configuration tips."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-tips-and-tricks.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-tips-and-tricks-5.md
---

# Dev Containers Tips and Tricks

> Source: https://code.visualstudio.com/docs/devcontainers/tips-and-tricks.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Dev Containers Tips and Tricks: Advanced container configuration tips.

## Advanced container configuration tips

See the [Advanced container configuration](https://code.visualstudio.com/remote/advancedcontainers/overview.md) articles for information on the following topics:

* [Adding environment variables](https://code.visualstudio.com/remote/advancedcontainers/environment-variables.md)
* [Adding another local file mount](https://code.visualstudio.com/remote/advancedcontainers/add-local-file-mount.md)
* [Changing or removing the default source code mount](https://code.visualstudio.com/remote/advancedcontainers/change-default-source-mount.md)
* [Improving container disk performance](https://code.visualstudio.com/remote/advancedcontainers/improve-performance.md)
* [Adding a non-root user to your dev container](https://code.visualstudio.com/remote/advancedcontainers/add-nonroot-user.md)
* [Setting the project name for Docker Compose](https://code.visualstudio.com/remote/advancedcontainers/set-docker-compose-project-name.md)
* [Using Docker or Kubernetes from inside a container](https://code.visualstudio.com/remote/advancedcontainers/use-docker-kubernetes.md)
* [Connecting to multiple containers at once](https://code.visualstudio.com/remote/advancedcontainers/connect-multiple-containers.md)
* [Developing inside a container on a remote Docker Machine or SSH host](https://code.visualstudio.com/remote/advancedcontainers/develop-remote-host.md)
* [Reducing Dockerfile build warnings](https://code.visualstudio.com/remote/advancedcontainers/reduce-docker-warnings.md)
* [Sharing git credentials with your container](https://code.visualstudio.com/remote/advancedcontainers/sharing-git-credentials.md)

## Extension tips

While many extensions will work unmodified, there are a few issues that can prevent certain features from working as expected. In some cases, you can use another command to work around the issue, while in others, the extension may need to be modified. The [Remote Extensions Tips](by-subject/vscode-docs/docs/vscode-docs-docs-remote-troubleshooting.md) section provides a quick reference for common issues and tips on resolving them. You can also refer to the main extension article on [Supporting Remote Development](by-subject/vscode-docs/api/vscode-docs-api-advanced-topics-remote-extensions.md) for an in-depth guide on modifying extensions to support remote extension hosts.

## Questions and feedback

### Reporting issues

If you run into an issue with the Dev Containers extension, it's important to collect the correct logs so that we'll be able to help [diagnose your issue](https://aka.ms/vscode-remote/issues/new). You can get the Dev Containers extension logs with Dev Containers: Show Container Log.

If you're experiencing issues using other extensions remotely (for example, other extensions aren't loading or installing properly in a remote context), it's helpful to grab the log from the Remote Extension Host output channel (Output: Focus on Output View), and select Log (Remote Extension Host) from the dropdown.

> Note: If you only see Log (Extension Host), this is the local extension host, and the remote extension host didn't launch. This is because the log channel is created only after the log file is created, so if the remote extension host does not launch, the remote extension host log file was not created and is not shown in the Output view. This is still helpful information to include in your issue.

### Remote question and feedback resources

We have a variety of other remote resources:

* Search on [Stack Overflow](https://stackoverflow.com/questions/tagged/vscode-remote).
* Add a [feature request](https://aka.ms/vscode-remote/feature-requests) or [report a problem](https://aka.ms/vscode-remote/issues/new).
