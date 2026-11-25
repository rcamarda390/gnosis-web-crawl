---
title: "Node.js debugging in VS Code: Next steps"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/nodejs/nodejs-debugging.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Node.js debugging in VS Code: Next steps."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-nodejs-debugging.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-nodejs-debugging-12.md
---

# Node.js debugging in VS Code

> Source: https://code.visualstudio.com/docs/nodejs/nodejs-debugging.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Node.js debugging in VS Code: Next steps.

## Next steps

In case you didn't already read the Node.js section, take a look at:

* [Node.js](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-nodejs-tutorial.md) - End to end Node scenario with a sample application

To see a tutorial on the basics of debugging in VS Code, check out this video:

* [Getting started with debugging in VS Code](https://www.youtube.com/watch?v=3HiLLByBWkg).

To learn about VS Code's task running support, go to:

* [Tasks](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-tasks.md) - Running tasks with Gulp, Grunt, and Jake.  Showing Errors and Warnings

To write your own debugger extension, visit:

* [Debugger Extension](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-debugger-extension.md) - Steps to create a VS Code debug extension starting from a mock sample

## Common questions

### Can I debug if I'm using symlinks?

Yes, if you've created symlinks for folders inside your project, such as with npm link, you can debug the symlinked sources by telling the Node.js runtime to preserve symlinked paths. Use the node.exe --preserve-symlinks [switch](https://nodejs.org/api/cli.html#cli_preserve_symlinks) in your launch configuration runtimeArgs attribute. runtimeArgs, an array of strings, are passed to the debugging session runtime executable, which defaults to node.exe.

```json
{
    "runtimeArgs": [
        "--preserve-symlinks"
    ]
}
```

If your main script is inside a symlinked path, then you will also need to add the "--preserve-symlinks-main" option. This option is only available in Node 10+.

### How do I debug ECMAScript modules?

If you use esm or pass --experimental-modules to Node.js in order to use ECMAScript modules, you can pass these options through the runtimeArgs attribute of launch.json:

* "runtimeArgs": ["--experimental-modules"] - Use the [experimental ECMAScript modules support](https://nodejs.org/api/esm.html) in Node v8.5.0+
* "runtimeArgs": ["-r", "esm"] - Use the [esm ES module loader](https://github.com/standard-things/esm) (["-r esm"] without a comma won't work)

### How can I set NODE_OPTIONS?

The debugger uses the special NODE_OPTIONS environment variable to set up debugging with your application, and overwriting it will prevent debugging from working correctly. Instead of overwriting it, you should append to it instead. For example, a .bashrc file might have something like this:

```bash
export NODE_OPTIONS="$NODE_OPTIONS --some-other-option=here"
```
