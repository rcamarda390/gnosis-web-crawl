---
title: "Inline suggestions from GitHub Copilot in VS Code: Generate suggestions from code comments"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/ai-powered-suggestions.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Inline suggestions from GitHub Copilot in VS Code: Generate suggestions from code comments."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-ai-powered-suggestions.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-ai-powered-suggestions-3.md
---

# Inline suggestions from GitHub Copilot in VS Code

> Source: https://code.visualstudio.com/docs/editing/ai-powered-suggestions.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Inline suggestions from GitHub Copilot in VS Code: Generate suggestions from code comments.

## Generate suggestions from code comments

Instead of relying on Copilot to provide suggestions, you can provide hints about what code you expect by using code comments. For example, you could specify a type of algorithm or concept to use (for example, "use recursion" or "use a singleton pattern"), or which methods and properties to add to a class.

The following example shows how to instruct Copilot to create a class in TypeScript to represent a student, providing information about methods and properties:

Use code comments to let Copilot generate a Student class in TypeScript with properties and methods.

## Next edit suggestions

When one edit leads to another, next edit suggestions help you make the related changes. For example, after you add a parameter to a function, Copilot can suggest updates to code that uses it. Suggestions can appear at your cursor or elsewhere in the file, and can change a symbol, a line, or several lines.

<video src="./images/inline-suggestions/nes-video.mp4" title="Video showing next edit suggestions in action on a Point typescript class." loop controls muted poster="./images/inline-suggestions/point3d.png"></video>

To use next edit suggestions (Copilot NES), verify that setting(github.copilot.nextEditSuggestions.enabled) is enabled.

## Navigate and accept edit suggestions

Press kbstyle(Tab) to navigate to a suggested edit. Review the proposed change, then press kbstyle(Tab) again to accept it or kbstyle(Escape) to dismiss it.

An arrow in the gutter indicates if there is an edit suggestion available. The arrow indicates where the next edit suggestion is located, relative to your current cursor position.

You can hover over the arrow to explore the edit suggestion menu, which includes keyboard shortcuts and settings configuration:

Copilot NES gutter menu expanded

> [!IMPORTANT]
> If you are a [VS Code vim extension](https://marketplace.visualstudio.com/items?itemName=vscodevim.vim) user, please use the latest version of the extension to avoid any conflicts in keybindings with NES.

## Reduce distractions by edit suggestions

By default, edit suggestions are indicated by the gutter arrow and the code changes are shown in the editor. Enable setting(editor.inlineSuggest.edits.showCollapsed) to keep the suggested changes collapsed until you navigate to them. Alternatively, hover over the gutter arrow and select Show Collapsed from the menu.

## Use cases for next edit suggestions

Catching and correcting mistakes

* Copilot helps with simple mistakes like typos. It'll suggest fixes where letters are missing or swapped, like cont x = 5 or conts x = 5, which should've been const x = 5.

NES fixing a typo from "conts" to "const"

* Copilot can also help with more challenging mistakes in logic, like an inverted ternary expression:

NES fixing a ternary logic mistake

    Or a comparison that should've used && instead of ||:

NES fixing an if statement mistake

Changing intent

* Copilot suggests changes to the rest of your code that match a new change in intent. For example, when changing a class from Point to Point3D, Copilot will suggest adding a z variable to the class definition. After accepting the change, Copilot NES next recommends adding z to the distance calculation:

NES gif for updating Point to Point3D

Refactoring

* Rename a variable once in a file, and Copilot will suggest updating it everywhere else. If you use a new name or naming pattern, Copilot suggests updating subsequent code similarly.

Copilot NES suggesting change after updating function name

* Matching code style. After copy-pasting some code, Copilot will suggest how to adjust it to match the current code where the paste happened.
