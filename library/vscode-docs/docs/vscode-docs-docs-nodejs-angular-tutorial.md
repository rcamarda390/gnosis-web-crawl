---
title: "Using Angular in Visual Studio Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/nodejs/angular-tutorial.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Using Angular in Visual Studio Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-angular-tutorial-2.md
---

# Using Angular in Visual Studio Code

> Source: https://code.visualstudio.com/docs/nodejs/angular-tutorial.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Using Angular in Visual Studio Code.

[Angular](https://angular.io/) is a popular web development platform developed and maintained by Google. Angular uses [TypeScript](by-subject/vscode-docs/docs/vscode-docs-docs-languages-typescript.md) as its main programming language. The Visual Studio Code editor supports TypeScript IntelliSense and code navigation out of the box, so you can do Angular development without installing any other extension.

Welcome to app

>Note: To help get you started with Angular development, you can use the [Angular profile template](by-subject/vscode-docs/docs/vscode-docs-docs-configure-profiles.md) that includes useful extensions,  settings, and code snippets.

## Welcome to Angular

We'll be using the [Angular CLI](https://cli.angular.io/) for this tutorial. To install and use the command line interface as well as run the Angular application server, you'll need the [Node.js](https://nodejs.org/) JavaScript runtime and [npm](https://www.npmjs.com/) (the Node.js package manager) installed. npm is included with Node.js which you can install from [Node.js downloads](https://nodejs.org/en/download/).

>Tip: To test that you have Node.js and npm correctly installed on your machine, you can type node --version and npm --version.

To install the Angular CLI, in a terminal or command prompt type:

```bash
npm install -g @angular/cli
```

This may take a few minutes to install. You can now create a new Angular application by typing:

```bash
ng new my-app
```

my-app is the name of the folder for your application. The ng new command prompts you with options for the generated application. Accept the defaults by pressing the kbstyle(Enter) key. This may take a few minutes to create the Angular application in [TypeScript](by-subject/vscode-docs/docs/vscode-docs-docs-languages-typescript.md) and install its dependencies.

Let's quickly run our Angular application by navigating to the new folder and typing ng serve to start the web server and open the application in a browser:

```bash
cd my-app
ng serve
```

You should see "Welcome to app!!" on [http://localhost:4200](http://localhost:4200) in your browser. We'll leave the web server running while we look at the application with VS Code.

To open your Angular application in VS Code, open another terminal (or command prompt) and navigate to the my-app folder and type code .:

```bash
cd my-app
code .
```

## Syntax highlighting and bracket matching

Now expand the src\app folder and select the app.component.ts file. You'll notice that VS Code has syntax highlighting for the various source code elements and, if you put the cursor on a parenthesis, the matching bracket is also selected.

angular bracket matching

## IntelliSense

As you hover your mouse over text in the file, you'll see that VS Code gives you information about key items in your source code. Items such as variables, classes and Angular decorators are a few examples where you'll be presented with this information.

angular decorator hover

As you start typing in app.component.ts, you'll see smart suggestions and code snippets.

angular suggestions

You can click the information button (i) to see a flyout with more documentation.

angular intellisense

VS Code uses the TypeScript language service for code intelligence ([IntelliSense](by-subject/vscode-docs/docs/vscode-docs-docs-editing-intellisense.md)) and it has a feature called [Automatic Type Acquisition](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-working-with-javascript.md) (ATA). ATA pulls down the npm Type Declaration files (*.d.ts) for the npm modules referenced in the package.json.

## Go to Definition, Peek definition

Through the TypeScript language service, VS Code can also provide type definition information in the editor through Go to Definition (kb(editor.action.revealDefinition)) or Peek Definition (kb(editor.action.peekDefinition)). Open the app.module.ts file and put the cursor over AppComponent in the bootstrap property declaration, right click and select Peek Definition. A [Peek window](by-subject/vscode-docs/docs/vscode-docs-docs-editing-editingevolved.md) will open showing the AppComponent definition from app.component.ts.

angular peek definition

Press kbstyle(Escape) to close the Peek window.
