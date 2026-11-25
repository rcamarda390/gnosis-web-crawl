---
title: "Working with JavaScript: Fixing npm not installed warning for Automatic Type Acquisition"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/nodejs/working-with-javascript.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Working with JavaScript: Fixing npm not installed warning for Automatic Type Acquisition."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-working-with-javascript.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-working-with-javascript-3.md
---

# Working with JavaScript

> Source: https://code.visualstudio.com/docs/nodejs/working-with-javascript.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Working with JavaScript: Fixing npm not installed warning for Automatic Type Acquisition.

## Fixing npm not installed warning for Automatic Type Acquisition

Automatic Type Acquisition uses [npm](https://www.npmjs.com), the Node.js package manager, to install and manage Type Declaration (typings) files. To ensure that Automatic Type Acquisition works properly, first ensure that you have npm installed on your machine.

Run npm --version from a terminal or command prompt to quickly check that npm is installed and available.

npm is installed with the Node.js runtime, which is available for download from [Nodejs.org](https://nodejs.org). Install the current LTS (Long Term Support) version and the npm executable will be added by default to your system path.

If you have npm installed but still see a warning message, you can explicitly tell VS Code where npm is installed with the js/ts.tsserver.npm.path [setting](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md). This should be set to the full path of the npm executable on your machine, and this does not have to match the version of npm you are using to manage packages in your workspace. js/ts.tsserver.npm.path requires TypeScript 2.3.4+.

For example, on Windows, you would add a path like this to your settings.json file:

```json
{
  "js/ts.tsserver.npm.path": "C:\\Program Files\\nodejs\\npm.cmd"
}
```

## JavaScript projects (jsconfig.json)

The presence of a [jsconfig.json](https://code.visualstudio.com/docs/languages/jsconfig.md) file in a directory indicates that the directory is the root of a JavaScript project. jsconfig.json specifies the root files and the options for the language features provided by the [JavaScript language service](https://github.com/microsoft/TypeScript/wiki/JavaScript-Language-Service-in-Visual-Studio). For common setups, a jsconfig.json file is not required, however, there are situations when you will want to add a jsconfig.json.

- Not all files should be in your JavaScript project (for example, you want to exclude some files from showing IntelliSense). This situation is common with front-end and back-end code.
- Your workspace contains more than one project context. In this situation, you should add a jsconfig.json file at the root folder for each project.
- You are using the TypeScript compiler to down-level compile JavaScript source code.

## Location of jsconfig.json

To define our code as a JavaScript project, create jsconfig.json at the root of your JavaScript code as shown below. A JavaScript project is the source files of the project and should not include the derived or packaged files (such as a dist directory).

jsconfig setup

In more complex projects, you may have more than one jsconfig.json file defined inside a workspace. You will want to do this so that the source code in one project does not appear in the IntelliSense of another project.

Illustrated below is a project with a client and server folder, showing two separate JavaScript projects:

multiple jsconfigs
