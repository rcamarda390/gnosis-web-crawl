---
title: "Julia in Visual Studio Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/languages/julia.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Julia in Visual Studio Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-julia-2.md
---

# Julia in Visual Studio Code

> Source: https://code.visualstudio.com/docs/languages/julia.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Julia in Visual Studio Code.

The [Julia programming language](https://julialang.org) is a high level and dynamic language built for speed and simplicity. Julia is commonly used in areas such as data science, machine learning, scientific computing, but is still a general purpose language that can handle most programming use cases.

The [Julia extension](https://marketplace.visualstudio.com/items?itemName=julialang.language-julia) for Visual Studio Code includes built-in dynamic autocompletion, inline results, plot pane, integrated REPL, variable view, code navigation, and many other advanced language features.

Julia VS Code overview

Most of these features work out of the box, while some may require basic configuration to get the best experience. This page summarizes the Julia features included in the Julia VS Code extension. For a more in-depth guide on how these features work and can be configured, see the [Julia in VS Code](https://www.julia-vscode.org/docs/stable/) documentation.

## Getting started

1. Install Julia for your platform: [https://julialang.org/install](https://julialang.org/install).
2. Install VS Code for your platform: [https://code.visualstudio.com/download](https://code.visualstudio.com/download).
3. Open the Julia extension on the [Visual Studio Marketplace](https://marketplace.visualstudio.com/items?itemName=julialang.language-julia) and press Install; or manually install by doing the following steps:
    1. Start VS Code.
    2. Inside VS Code, go to the Extensions view by clicking View on the top menu bar and then selecting Extensions.
    3. In the Extensions view, search for the term "julia" in the Marketplace search box, then select the Julia extension (julialang.language-julia) and select the Install button.
    4. Restart VS Code.

If you run into any issues installing the Julia VS Code extension, check out [install an extension](by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-marketplace.md), which should help clarify any issues.

Julia in the Visual Studio Marketplace

## Running code

There are several ways to run Julia code within VS Code. You can run a Julia file (via kb(workbench.action.debug.run), which will run whatever Julia file you have open and active), execute Julia commands via the REPL, or even execute a specific block of code from a file you have open. To learn more about these options, head to [Julia in VS Code - Running Code](https://www.julia-vscode.org/docs/stable/userguide/runningcode/).

## Debugging

You can start debugging by opening the Julia file that you would like to debug. Then, select the Run and Debug view on the Activity bar (as shown below):

Getting started debugging Julia code

Next, you can add a breakpoint by clicking to the left of the line number:

Adding a breakpoint

The red dot will not show up until after you have selected the area next to a line number.

After you have a breakpoint added (or any other type of debug configuration), select the Run and Debug button on the left. It may take a few seconds for the initial run to begin. You should then see the output of running the code with the debug configuration. In this example, since we added a breakpoint, you will see the following:

Run and Debug your Julia file

Notice that the second print command has yet to execute and there is only text from the first print command in the terminal. You can finish the execution of the program by selecting the Continue button:

Finish the code execution in the debugger

To find out more about debugging Julia code with VS Code, you can read [Julia in VS Code - Debugging](https://www.julia-vscode.org/docs/stable/userguide/debugging/).

## Code completion (IntelliSense)

The Julia VS Code extension comes with code completion thanks to IntelliSense. This feature works out of the box and is useful for experienced and beginner Julia developers alike.

<video src="images/julia/code-completion-2.mp4" title="Video showing Code completion with IntelliSense." autoplay loop controls muted></video>

You can learn more in the [VS Code IntelliSense](by-subject/vscode-docs/docs/vscode-docs-docs-editing-intellisense.md) topic.
