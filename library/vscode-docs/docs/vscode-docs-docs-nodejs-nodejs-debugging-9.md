---
title: "Node.js debugging in VS Code: Overriding source map paths"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/nodejs/nodejs-debugging.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Node.js debugging in VS Code: Overriding source map paths."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-nodejs-debugging.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-nodejs-debugging-8.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-nodejs-debugging-10.md
---

# Node.js debugging in VS Code

> Source: https://code.visualstudio.com/docs/nodejs/nodejs-debugging.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Node.js debugging in VS Code: Overriding source map paths.

## Overriding source map paths

The debugger uses sourceMapPathOverrides to implement custom sourcemap-to-disk path mapping. Good defaults are in place for most tools, but in advanced cases you may need to customize it. The default path overrides form an object map that looks like this:

```js
{
  'webpack:///./~/*': "${workspaceFolder}/node_modules/*",
  'webpack:////*': '/*',
  'webpack://@?:*/?:*/*': "${workspaceFolder}/*",
  // and some more patterns...
}
```

This maps paths or URLs in the source map from the left to the right. The pattern ?:* is a non-greedy, non-capturing match, and * is a greedy capturing match. The debugger then replaces the corresponding * in the right-hand pattern with the fragment captured from the source map path. For example, the last pattern in the above example would map webpack://@my/package/foo/bar to ${workspaceFolder}/foo/bar.

Note that for browser debugging, the webRoot is used in place of the workspaceFolder in the default sourceMapPathOverrides.

## Remote debugging

> Note: VS Code now has universal [remote development capabilities](by-subject/vscode-docs/docs/vscode-docs-docs-remote-remote-overview.md). Using the [Remote Development](https://aka.ms/vscode-remote/download/extension) extensions, Node.js development in remote scenarios and containers is no different than Node.js development in a local setup. This is the recommended way to remote debug Node.js programs. Check out the [Getting started](by-subject/vscode-docs/docs/vscode-docs-docs-remote-remote-overview.md) section and [Remote tutorials](by-subject/vscode-docs/docs/vscode-docs-docs-remote-remote-overview.md) to learn more.

If you are unable to use any of the Remote Development extensions to debug your Node.js program, below is a guide on how to debug a remote Node.js program from your local instance of VS Code.

The Node.js debugger supports remote debugging where you attach to a process running on a different machine, or in a container. Specify a remote host via the address attribute. For example:

```json
{
    "type": "node",
    "request": "attach",
    "name": "Attach to remote",
    "address": "192.168.148.2", // <- remote address here
    "port": 9229
}
```

By default, VS Code will stream the debugged source from the remote Node.js folder to the local VS Code and show it in a read-only editor. You can step through this code, but cannot modify it. If you want VS Code to open the editable source from your workspace instead, you can set up a mapping between the remote and local locations. A localRoot and a remoteRoot attribute can be used to map paths between a local VS Code project and a (remote) Node.js folder. This works even locally on the same system or across different operating systems. Whenever a code path needs to be converted from the remote Node.js folder to a local VS Code path, the remoteRoot path is stripped off the path and replaced by localRoot. For the reverse conversion, the localRoot path is replaced by the remoteRoot.

## Remote debugging (cont. 1)

```json
{
    "type": "node",
    "request": "attach",
    "name": "Attach to remote",
    "address": "TCP/IP address of process to be debugged",
    "port": 9229,
    "localRoot": "${workspaceFolder}",
    "remoteRoot": "C:\\Users\\username\\project\\server"
}
```

## Access Loaded Scripts

If you need to set a breakpoint in a script that is not part of your workspace and therefore cannot be easily located and opened through normal VS Code file browsing, you can access the loaded scripts via the LOADED SCRIPTS view in the Run and Debug view:

Loaded Scripts Explorer

The LOADED SCRIPTS view lets you quickly select the script by typing its name or filter the list when Enable Filter on Type is on.

Scripts are loaded into a read-only editor where you can set breakpoints. These breakpoints are remembered across debug sessions but you only have access to the script content while a debug session is running.
