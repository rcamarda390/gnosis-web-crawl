---
title: "GitHub Codespaces: Some extensions behave differently in the web (cont. 4)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/remote/codespaces.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use GitHub Codespaces: Some extensions behave differently in the web (cont. 4)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-codespaces.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-codespaces-4.md
---

# GitHub Codespaces

> Source: https://code.visualstudio.com/docs/remote/codespaces.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitHub Codespaces: Some extensions behave differently in the web (cont. 4).

## Some extensions behave differently in the web (cont. 4)

| Extension | Issue / Reason | Workaround |
|-|-|-|
| Other [Remote Development extensions](by-subject/vscode-docs/docs/vscode-docs-docs-remote-remote-overview.md) (WSL, Dev Containers, Remote - SSH) cannot be installed in a Codespace. | The Codespace is already a remote context. | If you'd like to run in another remote context (for example WSL or a remote SSH computer), open VS Code desktop (not connected to a Codespace) and launch one of the other remote extensions. If you'd like to use a [custom dev container](by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-create-dev-container.md), you can use the same .devcontainer in both Codespaces and Dev Containers. |
| My_Favorite_Extension doesn't work and isn't listed above. | There are a few other issues that can prevent features from working as expected in remote contexts. | In some cases, you can use another command to work around the issue, but in others, the extension may need to be modified. Check out the [remote extension tips](by-subject/vscode-docs/docs/vscode-docs-docs-remote-troubleshooting.md) for common remote issues and tips on resolving them. |

## Why is an extension not installable in the browser

There are a small number of extensions that have built-in assumptions or need to run on the desktop. Examples are when an extension accesses files from the VS Code installation on the desktop or when an extension depends on an executable that must run in a desktop environment. When you try to install such an extension in the browser, you will be informed that the extension is not available.

Notice such an extension can still be used when connecting to a Codespace from VS Code running on the desktop.

## How do I allow VS Code to access my clipboard for reading?

In certain cases, VS Code might ask you for permission to access the clipboard when reading from it. You should be able to grant access to the clipboard from your browser either through settings (search for "site permissions") or by looking for this option in the address bar on the right:

Allow clipboard access in browser

Once you have granted VS Code access to the clipboard, you can retry the operation.

## How do I allow VS Code to always open new tabs and windows?

Sometimes browsers will, as a security precaution, block VS Code from opening new tabs or windows. If this happens, VS Code will detect the blocking action and explicitly prompt the user. However, you can allow VS Code to always open new windows and tabs by opening the site settings via the context menu in the browser navigation bar and allowing Pop-up Windows.

Allow pop-up window in browser

## How do I allow VS Code in a browser to access local files and folders?

Opening local files and folders in VS Code from a browser requires the browser to support the [File System Access API](https://developer.mozilla.org/en-US/docs/Web/API/File_System_Access_API). As of today both [Microsoft Edge](https://www.microsoft.com/en-us/edge) and Google Chrome offer this level of support. If you want to access local files and folders when using VS Code in a browser, please consider switching to one of these two browsers.

## Questions or feedback

If you have questions, you can consult the GitHub Codespaces [Troubleshooting guide](https://docs.github.com/github/developing-online-with-codespaces/troubleshooting-your-codespace). If you'd like to provide feedback, you can enter issues in the GitHub Codespaces [Discussions](https://github.com/community/community/discussions/categories/codespaces).
