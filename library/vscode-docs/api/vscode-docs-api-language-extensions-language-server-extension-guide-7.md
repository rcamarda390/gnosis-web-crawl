---
title: "Language Server Extension Guide: Diagnostics Tips and Tricks"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/language-extensions/language-server-extension-guide.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Language Server Extension Guide: Diagnostics Tips and Tricks."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-language-extensions-language-server-extension-guide.md
  - by-subject/vscode-docs/api/vscode-docs-api-language-extensions-language-server-extension-guide-6.md
  - by-subject/vscode-docs/api/vscode-docs-api-language-extensions-language-server-extension-guide-8.md
---

# Language Server Extension Guide

> Source: https://code.visualstudio.com/api/language-extensions/language-server-extension-guide.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Language Server Extension Guide: Diagnostics Tips and Tricks.

## Diagnostics Tips and Tricks

- If the start and end positions are the same, VS Code will underline with a squiggle the word at that position.
- If you want to underline with a squiggle until the end of the line, then set the character of the end position to Number.MAX_VALUE.

To run the Language Server, do the following steps:

- Press kb(workbench.action.tasks.build) to start the build task. The task compiles both the client and the server.
- Open the Run view, select the Launch Client launch configuration, and press the Start Debugging button to launch an additional Extension Development Host instance of VS Code that executes the extension code.
- Create a test.txt file in the root folder and paste the following content:

```
TypeScript lets you write JavaScript the way you really want to.
TypeScript is a typed superset of JavaScript that compiles to plain JavaScript.
ANY browser. ANY host. ANY OS. Open Source.
```

The Extension Development Host instance will then look like this:

Validating a text file

## Debugging both Client and Server

Debugging the client code is as easy as debugging a normal extension. Set a breakpoint in the client code and debug the extension by pressing kb(workbench.action.debug.start).

Debugging the client

The sample's Launch Client configuration enables autoAttachChildProcesses, so VS Code also attaches to the server started by LanguageClient. To debug validation, set a breakpoint in validateTextDocument in server/src/server.ts, then start Launch Client from the Run and Debug view. Open or edit a plain text file in the Extension Development Host to trigger the breakpoint.

Screenshot showing the automatically attached language server paused at a breakpoint in validateTextDocument.

## Logging Support for Language Server

If you are using vscode-languageclient, set [clientId].trace.server to log client/server communications, where clientId is the ID passed to LanguageClient. The output channel uses the client's name.

For lsp-sample, you can set this setting: "languageServerExample.trace.server": "verbose". Open the Language Server Example channel in the Output panel. The trace shows the client sending a textDocument/diagnostic request and receiving a full diagnostic report:

Screenshot showing a pull diagnostics request and the server's response in the Output panel.

## Using Configuration Settings in the Server

When writing the client part of the extension, we already defined a setting to control the maximum numbers of problems reported. We also wrote code on the server side to read these settings from the client:

```typescript
function getDocumentSettings(resource: string): Thenable<ExampleSettings> {
  if (!hasConfigurationCapability) {
    return Promise.resolve(globalSettings);
  }
  let result = documentSettings.get(resource);
  if (!result) {
    result = connection.workspace.getConfiguration({
      scopeUri: resource,
      section: 'languageServerExample'
    });
    documentSettings.set(resource, result);
  }
  return result;
}
```

The validation logic in validateTextDocument reads the maxNumberOfProblems setting and limits the returned diagnostics:
