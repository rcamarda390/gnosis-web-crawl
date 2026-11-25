---
title: "Using React in Visual Studio Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/nodejs/reactjs-tutorial.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Using React in Visual Studio Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-reactjs-tutorial-2.md
---

# Using React in Visual Studio Code

> Source: https://code.visualstudio.com/docs/nodejs/reactjs-tutorial.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Using React in Visual Studio Code.

[React](https://reactjs.org) is a popular JavaScript library developed by Facebook for building user interfaces. The Visual Studio Code editor supports React.js IntelliSense and code navigation out of the box.

Welcome to React

## Welcome to React

> [!IMPORTANT]
> create-react-app [is no longer actively maintained](https://react.dev/blog/2025/02/14/sunsetting-create-react-app). The React team now recommends using a framework like [Vite](https://vite.dev) (npm create vite@latest my-app -- --template react) or [Next.js](https://nextjs.org). The steps in this tutorial still apply to any React project setup.

We'll be using the create-react-app [generator](https://reactjs.org/docs/create-a-new-react-app.html#create-react-app) for this tutorial. To use the generator as well as run the React application server, you'll need [Node.js](https://nodejs.org/) JavaScript runtime and [npm](https://www.npmjs.com/) (Node.js package manager) installed. npm is included with Node.js which you can download and install from [Node.js downloads](https://nodejs.org/en/download/).

> Tip: To test that you have Node.js and npm correctly installed on your machine, you can type node --version and npm --version in a terminal or command prompt.

You can now create a new React application by typing:

```bash
npx create-react-app my-app
```

where my-app is the name of the folder for your application. This may take a few minutes to create the React application and install its dependencies.

>Note: If you've previously installed create-react-app globally via npm install -g create-react-app, we recommend you uninstall the package using npm uninstall -g create-react-app to ensure that npx always uses the latest version.

Let's quickly run our React application by navigating to the new folder and typing npm start to start the web server and open the application in a browser:

```bash
cd my-app
npm start
```

You should see the React logo and a link to "Learn React" on [http://localhost:3000](http://localhost:3000) in your browser. We'll leave the web server running while we look at the application with VS Code.

## Welcome to React (cont. 1)

To open your React application in VS Code, open another terminal or command prompt window, navigate to the my-app folder and type code .:

```bash
cd my-app
code .
```

## Markdown preview

In the File Explorer, one file you'll see is the application README.md Markdown file. This has lots of great information about the application and React in general. A nice way to review the README is by using the VS Code [Markdown Preview](by-subject/vscode-docs/docs/vscode-docs-docs-languages-markdown.md). You can open the preview in either the current editor group (Markdown: Open Preview kb(markdown.togglePreview)) or in a new editor group to the side (Markdown: Open Preview to the Side kb(markdown.showPreviewToSide)). You'll get nice formatting, hyperlink navigation to headers, and syntax highlighting in code blocks.

README Markdown Preview

## Syntax highlighting and bracket matching

Now expand the src folder and select the index.js file. You'll notice that VS Code has syntax highlighting for the various source code elements and, if you put the cursor on a parenthesis, the matching bracket is also selected.

React bracket matching

## IntelliSense

As you start typing in index.js, you'll see smart suggestions or completions.

React IntelliSense suggestions

After you select a suggestion and type ., you see the types and methods on the object through [IntelliSense](by-subject/vscode-docs/docs/vscode-docs-docs-editing-intellisense.md).

React IntelliSense

VS Code uses the TypeScript language service for its JavaScript code intelligence and it has a feature called [Automatic Type Acquisition](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-working-with-javascript.md) (ATA). ATA pulls down the npm Type Declaration files (*.d.ts) for the npm modules referenced in the package.json.

If you select a method, you'll also get parameter help:

React parameter help
