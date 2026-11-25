---
title: "What is a VS Code workspace?: Why is VS Code restoring all untitled workspaces on a restart?"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/workspaces/workspaces.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use What is a VS Code workspace?: Why is VS Code restoring all untitled workspaces on a restart?."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-workspaces.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-workspaces-2.md
---

# What is a VS Code workspace?

> Source: https://code.visualstudio.com/docs/editing/workspaces/workspaces.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use What is a VS Code workspace?: Why is VS Code restoring all untitled workspaces on a restart?.

## Why is VS Code restoring all untitled workspaces on a restart?

Untitled workspaces are designed to be something you must explicitly decide to keep or not. The first time an untitled workspace is created, VS Code adds the specified folders into the workspace file and also adds all existing workspace settings. This user data is always restored and displayed in a VS Code window until the untitled workspace is saved or deleted.

## How do I delete an untitled workspace?

You can delete an untitled workspace by closing its window and dismissing the prompt to save the untitled workspace.

## Can I use a multi-root workspace without folders?

It is possible to leave the folders section of a .code-workspace file empty so that you end up with an instance of VS Code that does not show any root folders. You can still store workspace settings and even tasks or launch configurations in this case.

## Does VS Code support projects or solutions?

VS Code doesn't have the concept of a "project" or "solution" as they are sometimes defined in other development tools, such as Visual Studio IDE. You might see the term "project" used in VS Code documentation, but it usually means "the thing you're working on". Depending on your programming language or framework, the toolset itself might support something called a "project" to help define build configurations or enumerate included files.
