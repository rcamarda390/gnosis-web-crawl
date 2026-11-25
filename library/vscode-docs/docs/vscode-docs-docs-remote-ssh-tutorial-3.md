---
title: "Remote development over SSH: Install the Express generator"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/remote/ssh-tutorial.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Remote development over SSH: Install the Express generator."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-ssh-tutorial.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-ssh-tutorial-2.md
---

# Remote development over SSH

> Source: https://code.visualstudio.com/docs/remote/ssh-tutorial.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Remote development over SSH: Install the Express generator.

## Install the Express generator

[Express](https://www.expressjs.com) is a popular framework for building and running Node.js applications. You can scaffold (create) a new Express application using the [Express Generator](https://expressjs.com/en/starter/generator.html) tool. The Express Generator is shipped as an npm module and installed by using the npm command-line tool npm.

```bash
sudo npm install -g express-generator
```

The -g switch installs the Express Generator globally on your machine so that you can run it from anywhere.

## Create a new application

You can now create a new Express application called myExpressApp by running:

```bash
express myExpressApp --view pug
```

The --view pug parameters tell the generator to use the [pug](https://pugjs.org/api/getting-started.html) template engine.

To install all of the application's dependencies, go to the new folder and run npm install.

```bash
cd myExpressApp
npm install
```

## Run the application

Last, let's ensure that the application runs. From the terminal, start the application using the npm start command to start the server.

```bash
npm start
```

The Express app by default runs on [http://localhost:3000](http://localhost:3000). You won't see anything in your local browser on localhost:3000 because the web app is running on your virtual machine.

## Port forwarding

To be able to browse to the web app on your local machine, you can leverage another feature called [Port forwarding](by-subject/vscode-docs/docs/vscode-docs-docs-remote-ssh.md).

To be able to access a port on the remote machine that may not be publicly exposed, you need to establish a connection or a tunnel between a port on your local machine and the server. With the app still running, open the SSH Explorer and find the Forwarded Ports view. Click on the Forward a port link and indicate that you want to forward port 3000:

Enter the port to forward

Name the connection "browser":

Name the port

The server will now forward traffic on port 3000 to your local machine. When you browse to [http://localhost:3000](http://localhost:3000), you see the running web app.

Running Express Application

## Edit and debug

From the Visual Studio Code File Explorer (kb(workbench.view.explorer)), navigate to your new myExpressApp folder and double-click the app.js file to open it in the editor.

### IntelliSense

You have syntax highlighting for the JavaScript file as well as IntelliSense with hovers, just like you would see if the source code was on your local machine.

Express app.js hover

When you start typing, you'll get smart completions for the object methods and properties.

Express app.js smart completions

### Debugging

Set a breakpoint on line 10 of app.js by clicking in the gutter to the left of the line number or by putting the cursor on the line and pressing kb(editor.debug.action.toggleBreakpoint). The breakpoint will be displayed as a red circle.

set breakpoint

Now, press kb(workbench.action.debug.start) to run your application. If you are asked how to run the application, choose Node.js.

The app will start, and you'll hit the breakpoint. You can inspect variables, create watches, and navigate the call stack.

Press kb(workbench.action.debug.stepOver) to step or kb(workbench.action.debug.start) again to finish your debugging session.

VS Code debug view

You get the full development experience of Visual Studio Code connected over SSH.

### Ending your SSH connection

You can end your session over SSH and go back to running VS Code locally with File > Close Remote Connection.

### Congratulations

Congratulations, you've successfully completed this tutorial!

Next, check out the other Remote Development extensions.

* [WSL](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-wsl)
* [Dev Containers](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers)

Or get them all by installing the
[Remote Development](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.vscode-remote-extensionpack) Extension Pack.
