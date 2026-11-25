---
title: "Browser debugging in VS Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/nodejs/browser-debugging.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Browser debugging in VS Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-browser-debugging-2.md
---

# Browser debugging in VS Code

> Source: https://code.visualstudio.com/docs/nodejs/browser-debugging.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Browser debugging in VS Code.

Visual Studio Code includes a built-in debugger for Edge and Chrome. There are a couple ways to get started with it.

* Use the Open Link command to debug a URL.
* Clicking a link in the [JavaScript debug terminal](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-nodejs-debugging.md).
* Use a launch config to launch a browser with your app.

You can also debug web apps in VS Code's [integrated browser](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-integrated-browser.md) without launching an external browser.

We also have more detailed walkthroughs to get started with [React](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-reactjs-tutorial.md), [Angular](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-angular-tutorial.md), and [Vue](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-vuejs-tutorial.md), as well as other debugging [recipes](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-debugging-recipes.md).

## Open Link command

The simplest way to debug a webpage is through the Debug: Open Link command found in the Command Palette (kb(workbench.action.showCommands)). When you run this command, you'll be prompted for a URL to open, and the debugger will be attached.

Using the Open Link command to attach to a URL

If your default browser is Edge, VS Code will use it to open the page. Otherwise, it will try to find an installation of Chrome on your system instead.

## Launch configuration

Launch configs are the traditional way to set up debugging in VS Code, and provide you the most flexibility for running complex applications.

In this section, we'll go into more detail about configurations and features for more advanced debugging scenarios. Instructions for Node.js [stepping over external code](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-nodejs-debugging.md) also apply to browser-based debugging.

>Note: If you are just getting started with VS Code, you can learn about general debugging features and creating launch.json configuration files in the [Debugging](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md) topic.

## Launching browsers

In most cases, you'll want to start a new instance of the browser to debug your webpage or file. To do this, you can create a file named .vscode/launch.json that looks like this:

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "type": "msedge",
      "request": "launch",
      "name": "Launch my cool app",
      "url": "http://localhost:8000"
    }
  ]
}
```

When you hit kb(workbench.action.debug.start) or the Start button in the Run and Debug view, http://localhost:8000 will be opened in debug mode. If you'd like to use Chrome instead of Edge, replace msedge with chrome.

To debug inside VS Code without opening an external browser, use editor-browser as the type. Learn more about [debugging in the integrated browser](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-integrated-browser.md).

You can also debug a single file without running a server, for example:

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "type": "msedge",
      "request": "launch",
      "name": "Launch hello.html",
      "file": "${workspaceFolder}/hello.html"
    }
  ]
}
```

## Attaching to browsers

To attach to a running browser, it needs to be launched in a special debug mode. You can do this using the following command, replacing edge.exe with the path to your Edge or Chrome binary:

```bash
edge.exe --remote-debugging-port=9222 --user-data-dir=remote-debug-profile
```

Setting the --remote-debugging-port tells the browser to listen on that port for a debug connection. Setting a separate --user-data-dir forces a new instance of the browser to be opened; if this flag isn't given, then the command will open a new window of any running browser and not enter debug mode.

Next, add a new section to the vscode/launch.json file as below:

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "type": "msedge",
      "request": "attach",
      "name": "Attach to browser",
      "port": 9222
    }
  ]
}
```

Now, you can press kb(workbench.action.debug.start) or the Start button in the Run and Debug view to attach to the running browser. You can even add an address property to debug a browser running on a different machine.
