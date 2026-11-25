---
title: "Browser debugging in VS Code: Launch configuration attributes"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/nodejs/browser-debugging.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Browser debugging in VS Code: Launch configuration attributes."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-browser-debugging.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-browser-debugging-3.md
---

# Browser debugging in VS Code

> Source: https://code.visualstudio.com/docs/nodejs/browser-debugging.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Browser debugging in VS Code: Launch configuration attributes.

## Launch configuration attributes

Debugging configurations are stored in a launch.json file located in your workspace's .vscode folder. An introduction into the creation and use of debugging configuration files is in the general [Debugging](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging-configuration.md) article. You can either "launch" a browser with your application, or "attach" to an existing browser that you started in debug mode.

Below is a reference of common launch.json attributes specific to browser debugging. You can view the complete set of options in the [vscode-js-debug options](https://github.com/microsoft/vscode-js-debug/blob/main/OPTIONS.md) documentation.

* webRoot - The root directory for your source code. Most often, and by default, the webRoot is your workspace folder. This option is used for sourcemap resolution.
* outFiles - An array of [glob patterns](https://code.visualstudio.com/docs/editor/glob-patterns.md) for locating generated JavaScript files. See the section on Source maps.
* smartStep- Try to automatically step over source code that doesn't map to source files. See the section on [Smart stepping](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-nodejs-debugging.md).
* skipFiles - Automatically skip files covered by these [glob patterns](https://code.visualstudio.com/docs/editor/glob-patterns.md). See the section on [Skipping uninteresting code](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-nodejs-debugging.md).
* trace - Enable diagnostic output.

These attributes are only available for launch configurations of request type launch:

* url - The URL to automatically open when the browser is launched.
* runtimeExecutable - Either an absolute path to the browser executable to use, or the version of the browser to use. Valid versions include stable (default), canary, beta, and dev.
* runtimeArgs - Optional arguments passed when launching the browser.

These attributes are only available for launch configurations of request type attach:

## Launch configuration attributes (cont. 1)

* url - If given, VS Code will attach to a tab with this URL. If not provided, it will attach to all browser tabs.
* port - Port to use for remote debugging the browser, matching the --remote-debugging-port used when starting the browser. See the section on Attaching to Browsers.
* address - IP address or hostname the debugged browser is listening on. See the section on Attaching to Browsers.

## WebAssembly Debugging

WebAssembly debugging in browsers is identical to Node.js, [read more about WebAssembly Debugging here](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-nodejs-debugging.md).

## Source Maps

The JavaScript debugger in VS Code supports source maps that allow debugging transformed code. For example, TypeScript code is compiled to JavaScript, and many web applications bundle all their JavaScript files together. The source map helps the debugger figure out how to map between your original code, and the code running in the browser.

Most modern tools used for building web applications will work out of the box. If not, our section on [sourcemaps in Node.js](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-nodejs-debugging.md) contains guidance that applies to browser debugging as well.

### Loading Source Maps

Each JavaScript file may reference a source map, by a URL or relative path. When dealing with web applications, you'll want to make sure that the URL is something the debugger running in VS Code can access. If it can't, you'll see errors in the Debug Console explaining which source maps failed to load, and why.

If it can't access it directly, VS Code will try to use the browser's network stack to request the source map. This provides an opportunity for any authentication state or network settings in the browser to be applied to the request. For example, if your source maps are in a location guarded by cookie authentication, VS Code can load them if and only if the browser session has the necessary cookies.
