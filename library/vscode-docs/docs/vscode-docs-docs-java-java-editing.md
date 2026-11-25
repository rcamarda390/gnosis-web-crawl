---
title: "Navigate and edit Java source code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/java/java-editing.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Navigate and edit Java source code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-java-java-editing-2.md
---

# Navigate and edit Java source code

> Source: https://code.visualstudio.com/docs/java/java-editing.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Navigate and edit Java source code.

Visual Studio Code is a source code editor first and foremost with rich editing [features](by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics.md). In this document, we will go through a few Java-specific features, which are helpful when working with Java.

If you run into any issues when using the features below, you can contact us by entering an [issue](https://github.com/microsoft/vscode-java-pack/issues).

## Code navigation

With the [Outline view](by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-userinterface.md), you can conveniently navigate the members within the current file. [Projects view](by-subject/vscode-docs/docs/vscode-docs-docs-java-java-project.md) also provide a great overview of your project. As a Java editor, it also supports Call Hierarchy, Type Hierarchy, Definition Navigation, Search Types in Workspace, etc.

## Search for symbols

You can search for symbols in the current file or workspace to navigate your code more quickly.

### Search for symbols in the workspace

To search for a symbol in the current workspace, start by pressing kb(workbench.action.showAllSymbols), then enter the name of the symbol. A list of potential matches will appear as before. If you choose a match that was found in a file that's not already open, the file will be opened before navigating to the match's location. Alternatively, you can also use  Quick Open (kb(workbench.action.quickOpen)) then enter the '#' command to search the current workspace. kb(workbench.action.showAllSymbols) is just the shortcut for the '#' commands, so everything works the same.

<video src="images/java-editing/search-in-workspace.mp4" autoplay loop muted playsinline controls title="Search for symbols in the workspace">
</video>

### Search for symbols in current file

To search for a symbol in the current file, use Quick Open (kb(workbench.action.quickOpen)) then enter the '@' command, then enter the name of the symbol you're looking for. A list of potential matches will appear and be filtered as you type. Choose from the list of matches to navigate to its location.

<video src="images/java-editing/search-in-file.mp4" autoplay loop muted playsinline controls title="Search for symbols in current file">
</video>

## Peek Definition

You can take a quick look at how a symbol was defined by using the Peek Definition feature. This feature displays a few lines of code near the definition inside a peek window, so you can take a look without navigating away from your current location.

To peek at a symbol's definition, place your cursor on the symbol anywhere it's used in your source code and then press kb(editor.action.peekDefinition). Alternatively, you can choose Peek Definition from the context menu (right-click, then choose Peek Definition).

## Go to Definition

You can also quickly navigate to where a symbol is defined by using the Go to Definition feature.

To go to a symbol's definition, place your cursor on the symbol anywhere it is used in your source code and then press kb(editor.action.revealDefinition). Alternatively, you can choose Go to Definition from the context menu (right-click, then choose Go to Definition). When there's only one definition of the symbol, you'll navigate directly to its location, otherwise the competing definitions are displayed in a peek window as described in the previous section and you have to choose the definition that you want to go to.

## Go to Super Implementation

You can keep track of class implementations and overriding methods by clicking the Go to Super Implementation link on hover.

Spring Navigation

<video src="images/java-editing/goto-super-implementation.mp4" autoplay loop muted playsinline controls title="Go to super implementation">
</video>

## Call Hierarchy

A Call Hierarchy view shows all calls from or to a function and allows you to drill into callers of callers and call of calls. Right-click on a function and select Peek > Peek Call Hierarchy.

Call Hierarchy Peek

You can also right-click in a function body and pick Show Call Hierarchy.

Call Hierarchy Menu
