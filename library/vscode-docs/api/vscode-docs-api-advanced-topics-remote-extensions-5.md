---
title: "Supporting Remote Development and GitHub Codespaces: Handling dependencies with remote extensions"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/advanced-topics/remote-extensions.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Supporting Remote Development and GitHub Codespaces: Handling dependencies with remote extensions."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-advanced-topics-remote-extensions.md
  - by-subject/vscode-docs/api/vscode-docs-api-advanced-topics-remote-extensions-4.md
  - by-subject/vscode-docs/api/vscode-docs-api-advanced-topics-remote-extensions-6.md
---

# Supporting Remote Development and GitHub Codespaces

> Source: https://code.visualstudio.com/api/advanced-topics/remote-extensions.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Supporting Remote Development and GitHub Codespaces: Handling dependencies with remote extensions.

## Handling dependencies with remote extensions

Extensions can take dependencies on other extensions for APIs. For example:

- An extension can export an API from their activate function.
- This API will become available to all extensions running in the same extension host.
- Consumer extensions declare in their package.json that they depend on the providing extension using the extensionDependencies property.

Extension dependencies work fine when all the extensions are running locally and share the same extension host.

When dealing with remote scenarios, it is possible that an extension running remotely has an extension dependency on an extension running locally. For example, the local extension exposes a command that is critical to the functioning of the remote extension. In this case, we recommend that the remote extension declares the local extension as an extensionDependency, but the problem is that the extensions run on two different extension hosts, which means that the API from the provider is not available to the consumer. It is therefore required that the providing extension give up entirely the ability to export any APIs by using "api": "none" in their extension's package.json. The extensions can still communicate using VS Code commands (which are asynchronous).

This may seem an unnecessarily strict constraint on the providing extension, but an extension that uses "api": "none" only gives up the ability to return APIs from its activate method. Consumer extensions that execute on other extension hosts can still take a dependency on them and will be activated.

## Common problems

VS Code's APIs are designed to automatically run in the right location regardless of where your extension happens to be located. With this in mind, there are a few APIs that will help you avoid unexpected behaviors.

## Incorrect execution location

If your extension is not functioning as expected, it may be running in the wrong location. Most commonly, this shows up as an extension running remotely when you expect it to only be run locally. You can use the Developer: Show Running Extensions command from the Command Palette (kbstyle(F1)) to see where an extension is running.

If the Developer: Show Running Extensions command shows that a UI extension is incorrectly being treated as a workspace extension or vice versa, try setting the extensionKind property in your extension's [package.json](by-subject/vscode-docs/api/vscode-docs-api-get-started-extension-anatomy.md) as described in the [Extension Kinds section](by-subject/vscode-docs/api/vscode-docs-api-advanced-topics-extension-host.md).

You can quickly test the effect of changing an extension's kind with the remote.extensionKind [setting](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md). This setting is a map of extension IDs to extension kinds. For example, if you want to force the [Azure Databases](https://marketplace.visualstudio.com/items?itemName=ms-azuretools.vscode-cosmosdb) extension to be a UI extension (instead of its Workspace default) and the [Remote - SSH: Editing Configuration Files](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-ssh-edit) extension to be a workspace extension (instead of its UI default), you would set:

```json
{
  "remote.extensionKind": {
      "ms-azuretools.vscode-cosmosdb": ["ui"],
      "ms-vscode-remote.remote-ssh-edit": ["workspace"]
  }
}
```

Using remote.extensionKind allows you to quickly test published versions of extensions without having to modify their package.json and rebuild them.
