---
title: "Visual Studio Code for the Web: GitHub repos"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/remote/vscode-web.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Visual Studio Code for the Web: GitHub repos."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-vscode-web.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-vscode-web-3.md
---

# Visual Studio Code for the Web

> Source: https://code.visualstudio.com/docs/remote/vscode-web.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Visual Studio Code for the Web: GitHub repos.

## GitHub repos

You can open a GitHub repository in VS Code for the Web directly from a URL, following the schema: https://vscode.dev/github/<organization>/<repo>. Using the [VS Code repository](https://github.com/microsoft/vscode) as an example, this would look like: https://vscode.dev/github/microsoft/vscode.

This experience is delivered at a custom vscode.dev/github URL, which is powered by the [GitHub Repositories](https://marketplace.visualstudio.com/items?itemName=GitHub.remotehub) extension (which is part of the broader [Remote Repositories](https://marketplace.visualstudio.com/items?itemName=ms-vscode.remote-repositories) extension).

GitHub Repositories allows you to remotely browse and edit a repository from within the editor, without needing to pull code onto your local machine. You can learn more about the extension and how it works in our [GitHub Repositories](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-github.md) guide.

>Note: The [GitHub Repositories](https://marketplace.visualstudio.com/items?itemName=GitHub.remotehub) extension works in VS Code Desktop as well to provide fast repository browsing and editing. Once you have the extension installed, you can open a repo with the GitHub Repositories: Open Repository... command.

You can also open GitHub repositories in vscode.dev through your browser's search bar (aka omnibox) by installing the vscode.dev [extension](https://chrome.google.com/webstore/detail/vs-code/kobakmhnkfaghloikphojodjebdelppk) for Chrome and Edge. Then, type code to activate the omnibox, followed by your repository's name. Suggestions are populated by your browser search history, so if the repo you want doesn't come up, you can also type in the fully qualified <owner>/<repo> name to open it, for example microsoft/vscode.

Type code in your browser and search a GitHub repository to open in vscode.dev

## GitHub repos (cont. 1)

If you're already in VS Code for the Web at [https://vscode.dev](https://vscode.dev), you can alternatively navigate to different repos via the [Remote Repositories](https://marketplace.visualstudio.com/items?itemName=ms-vscode.remote-repositories) extension commands. Select the remote indicator in the lower left of the Status bar, and you'll be presented with the Open Remote Repository... command.

GitHub Repositories

## Azure Repos

You can open Azure Repos just like Github repos in VS Code for the Web.

When you navigate to a URL with the schema https://vscode.dev/azurerepos/<organization>/<project>/<repo>, you will be able to read, search the files in the repo, and commit your changes to Azure Repos. You can fetch, pull, and sync changes, and view branches.

You can open any repository, branch, or tag from Azure Repos in VS Code for the Web by prefixing vscode.dev to the Azure Repos URL.

Alternatively, when you are on an Azure DevOps repository or pull request, you can press (kbstyle(.)) to open it in VS Code for the Web.
