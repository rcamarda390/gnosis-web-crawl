---
title: "Using Angular in Visual Studio Code: Hello World"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/nodejs/angular-tutorial.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Using Angular in Visual Studio Code: Hello World."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-angular-tutorial.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-angular-tutorial-3.md
---

# Using Angular in Visual Studio Code

> Source: https://code.visualstudio.com/docs/nodejs/angular-tutorial.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Using Angular in Visual Studio Code: Hello World.

## Hello World

Let's update the sample application to "Hello World". Go back to the app.component.ts file and change the title string in AppComponent to "Hello World".

```ts
import { Component } from '@angular/core';

@Component({
  selector: 'app-root',
  templateUrl: './app.component.html',
  styleUrls: ['./app.component.css']
})
export class AppComponent {
  title = 'Hello World';
}
```

Once you save the app.component.ts file, the running instance of the server will update the web page and you'll see "Welcome to Hello World!!".

>Tip: VS Code supports Auto Save, which by default saves your files after a delay. Check the Auto Save option in the File menu to turn on Auto Save or directly configure the files.autoSave user [setting](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md).

hello world

## Debugging Angular

To debug the client side Angular code, we'll use the built-in JavaScript debugger.

>Note: This tutorial assumes you have the Edge browser installed. If you want to debug using Chrome, replace the launch type with chrome. There is also a debugger for the [Firefox](https://marketplace.visualstudio.com/items?itemName=hbenl.vscode-firefox-debug) browser.

## Set a breakpoint

To set a breakpoint in app.component.ts, click on the gutter to the left of the line numbers. This will set a breakpoint which will be visible as a red circle.

set a breakpoint

## Configure the debugger

We need to initially configure the [debugger](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md). To do so, go to the Run and Debug view (kb(workbench.view.debug)) and select the create a launch.json file link to create a launch.json debugger configuration file. Choose Web App (Edge) from the Select debugger dropdown list. This will create a launch.json file in a new .vscode folder in your project which includes a configuration to launch the website.

We need to make one change for our example: change the port of the url from 8080 to 4200. Your launch.json should look like this:

```json
{
    "version": "0.2.0",
    "configurations": [
        {
            "type": "msedge",
            "request": "launch",
            "name": "Launch Edge against localhost",
            "url": "http://localhost:4200",
            "webRoot": "${workspaceFolder}"
        }
    ]
}
```

Press kb(workbench.action.debug.start) or the green arrow to launch the debugger and open a new browser instance. The source code where the breakpoint is set runs on startup before the debugger was attached so we won't hit the breakpoint until we refresh the web page. Refresh the page and you should hit your breakpoint.

hit breakpoint

You can step through your source code (kb(workbench.action.debug.stepOver)), inspect variables such as AppComponent, and see the call stack of the client side Angular application.

debug variable

For more information about the debugger and its available options, check out our documentation on [browser debugging](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-browser-debugging.md).

## Angular profile template

[Profiles](by-subject/vscode-docs/docs/vscode-docs-docs-configure-profiles.md) let you quickly switch your extensions, settings, and UI layout depending on your current project or task. To help you get started with Angular development, you can use the [Angular profile template](by-subject/vscode-docs/docs/vscode-docs-docs-configure-profiles.md), which is a curated profile with useful extensions and settings. You can use the profile template as is or use it as a starting point to customize further for you own workflows.

You select a profile template through the Profiles > Create Profile... dropdown:

Create Profile dropdown with profile templates

Once you select a profile template, you can review the settings and extensions, and remove individual items if you don't want to include them in your new profile. After creating the new profile based on the template, changes made to settings, extensions, or UI are persisted in your profile.
