---
title: "Using React in Visual Studio Code: Go to Definition, Peek definition"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/nodejs/reactjs-tutorial.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Using React in Visual Studio Code: Go to Definition, Peek definition."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-reactjs-tutorial.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-reactjs-tutorial-3.md
---

# Using React in Visual Studio Code

> Source: https://code.visualstudio.com/docs/nodejs/reactjs-tutorial.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Using React in Visual Studio Code: Go to Definition, Peek definition.

## Go to Definition, Peek definition

Through the TypeScript language service, VS Code can also provide type definition information in the editor through Go to Definition (kb(editor.action.revealDefinition)) or Peek Definition (kb(editor.action.peekDefinition)). Put the cursor over the App, right click and select Peek Definition. A [Peek window](by-subject/vscode-docs/docs/vscode-docs-docs-editing-editingevolved.md) will open showing the App definition from App.js.

React Peek definition

Press kbstyle(Escape) to close the Peek window.

## Hello World

Let's update the sample application to "Hello World!". Create a component inside index.js called HelloWorld that contains an H1 header with "Hello, world!" and replace the <App /> tag in root.render with <HelloWorld />.

```js
import React from 'react';
import ReactDOM from 'react-dom/client';
import './index.css';
import App from './App';
import reportWebVitals from './reportWebVitals';

function HelloWorld() {
  return <h1 className="greeting">Hello, world!</h1>
}

const root = ReactDOM.createRoot(document.getElementById('root'));
root.render(
  <React.StrictMode>
    <HelloWorld />
  </React.StrictMode>
);

// If you want to start measuring performance in your app, pass a function
// to log results (for example: reportWebVitals(console.log))
// or send to an analytics endpoint. Learn more: https://bit.ly/CRA-vitals
reportWebVitals();
```

Once you save the index.js file, the running instance of the server will update the web page and you'll see "Hello World!" when you refresh your browser.

>Tip: VS Code supports Auto Save, which by default saves your files after a delay. Check the Auto Save option in the File menu to turn on Auto Save or directly configure the files.autoSave user [setting](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md).

Hello, world

## Debugging React

To debug the client side React code, we'll use the built-in JavaScript debugger.

>Note: This tutorial assumes you have the Edge browser installed. If you want to debug using Chrome, replace the launch type with chrome. There is also a debugger for the [Firefox](https://marketplace.visualstudio.com/items?itemName=hbenl.vscode-firefox-debug) browser.

## Set a breakpoint

To set a breakpoint in index.js, click on the gutter to the left of the line numbers. This will set a breakpoint which will be visible as a red circle.

Set a breakpoint

## Configure the debugger

We need to initially configure the [debugger](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md). To do so, go to the Run and Debug view (kb(workbench.view.debug)) and select the create a launch.json file link to create a launch.json debugger configuration file. Choose Web App (Edge) from the Select debugger dropdown list. This will create a launch.json file in a new .vscode folder in your project which includes a configuration to launch the website.

We need to make one change for our example: change the port of the url from 8080 to 3000. Your launch.json should look like this:

```json
{
    "version": "0.2.0",
    "configurations": [
        {
            "type": "msedge",
            "request": "launch",
            "name": "Launch Edge against localhost",
            "url": "http://localhost:3000",
            "webRoot": "${workspaceFolder}"
        }
    ]
}
```

Ensure that your development server is running (npm start). Then press kb(workbench.action.debug.start) or the green arrow to launch the debugger and open a new browser instance. The source code where the breakpoint is set runs on startup before the debugger was attached, so we won't hit the breakpoint until we refresh the web page. Refresh the page and you should hit your breakpoint.

Debugger hitting breakpoint

You can step through your source code (kb(workbench.action.debug.stepOver)), inspect variables such as HelloWorld, and see the call stack of the client side React application.

Debug element variable

For more information about the debugger and its available options, check out our documentation on [browser debugging](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-browser-debugging.md).
