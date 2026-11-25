---
title: "Supporting Remote Development and GitHub Codespaces: Execution location and access to client resources"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/advanced-topics/remote-extensions.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Supporting Remote Development and GitHub Codespaces: Execution location and access to client resources."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-advanced-topics-remote-extensions.md
  - by-subject/vscode-docs/api/vscode-docs-api-advanced-topics-remote-extensions-3.md
---

# Supporting Remote Development and GitHub Codespaces

> Source: https://code.visualstudio.com/api/advanced-topics/remote-extensions.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Supporting Remote Development and GitHub Codespaces: Execution location and access to client resources.

## Execution location and access to client resources

Running a workspace extension remotely does not isolate it from client resources. The client is the desktop VS Code application or browser that presents the UI. Extension kind describes where extension code should run, not which resources it can access through VS Code APIs.

A remote workspace extension's Node.js code and child processes run on the remote host. However, its API calls can route operations to the client. Contributing UI does not move the extension to the local extension host or give it arbitrary local Node.js execution. Available capabilities depend on the API, resource URI, client environment, and applicable permissions.

| Operation from a remote workspace extension | Execution or access model |
| --- | --- |
| Node.js filesystem APIs, native modules, and child processes | Operate in the remote extension host's environment, with that process's permissions. |
| vscode.workspace.fs | Routes by resource URI and filesystem provider. Access is not inherently limited to the remote workspace and can include client-local files. |
| vscode.env.clipboard | Uses the client clipboard service, subject to client capabilities and permissions. |
| Views, status bar items, and notifications | Render in the client UI. Extension-side callbacks remain in the remote extension host. |
| Webview scripts | Run in a sandbox on the client, separate from the remote extension code. |
| vscode.env.openExternal | Delegates opening to the client, subject to opener behavior and applicable restrictions. |
| vscode.commands.executeCommand | Routes to the command's implementation, which can be local or remote. Available effects depend on the command. |

## Execution location and access to client resources (cont. 1)

For file operations, a file: URI in a remote Node.js extension host normally identifies a remote file. Constructing a URI with vscode.Uri.file(...) does not select a client-local file. VS Code can bridge client-local file operations when the resource URI and available filesystem provider identify those resources. Preserve resource URIs returned by VS Code APIs, including their scheme and authority, instead of converting them to filesystem paths and reconstructing them.

Desktop and browser clients do not offer identical capabilities. Browser permissions and sandboxing can limit clipboard, filesystem, and external-opening operations. Do not assume that a browser client has unrestricted access to the local filesystem.

[Webview sandboxing and resource-loading restrictions](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-webview.md), including localResourceRoots and content security policies, govern webview content. They are not a general restriction on the extension's API calls.

## Debugging Extensions

While you can install a development version of your extension in a remote environment for testing, if you encounter issues, you will likely want to debug your extension directly in a remote environment. In this section, we will cover how to edit, launch, and debug your extension in GitHub Codespaces, a local container, an SSH host, or in WSL.

Typically, your best starting point for testing is to use a remote environment that restricts port access (for example Codespaces, a container, or remote SSH hosts with a restrictive firewall) since extensions that work in these environments tend to work in less restrictive ones like WSL.
