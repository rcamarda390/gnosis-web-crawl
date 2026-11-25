---
title: "User interface: Modal editors"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/getting-started/userinterface.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use User interface: Modal editors."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-userinterface.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-userinterface-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-userinterface-4.md
---

# User interface

> Source: https://code.visualstudio.com/docs/editing/getting-started/userinterface.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use User interface: Modal editors.

## Modal editors

Certain configuration editors in VS Code open in a centered modal overlay on top of the editor area, rather than as a regular editor tab. These modal editors include:

* Settings editor
* Keyboard Shortcuts editor
* Profiles editor
* Workspace Trust editor
* Language Models editor
* Extensions editor

You can dismiss a modal editor by clicking outside of it, pressing kbstyle(Escape), or selecting the close button. You can also maximize it to fill the editor area, or move it back into the main window as a regular editor tab.

> [!NOTE]
> You can control this behavior with the setting(workbench.editor.useModal) setting. Set it to off to always open editors as regular tabs, some to open only configuration editors as modal overlays (default), or all to open all editors in a modal overlay.

## Minimap

A Minimap (code outline) gives you a high-level overview of your source code, which is useful for quick navigation and code understanding. A file's minimap is shown on the right side of the editor. You can select or drag the shaded area to quickly jump to different sections in your file.

If you have [folding markers](by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics.md) in the editor, such as //#region comments, then the minimap shows the folding marker names. Folding markers are language-specific, so check which markers apply to your language.

minimap

> [!TIP]
> You can move the minimap to the left hand side or disable it completely by respectively setting "editor.minimap.side": "left" or "editor.minimap.enabled": false in the user or workspace [settings](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md).

## Sticky Scroll

Sticky Scroll shows the starting lines of currently visible nested scopes at the top of the editor. It facilitates navigation by indicating where you are in a file and lets you quickly jump back to the top of the current scope.

stickyScroll

> [!TIP]
> You can enable/disable Sticky Scroll with the setting(editor.stickyScroll.enabled) setting.

Sticky Scroll uses several different content models to create its headings. It is possible to choose between the outline provider model, the folding provider model, and the indentation model to determine which lines to display in the Sticky Scroll area. If a model is not available for the current language, VS Code falls back to the next model in the  order given above. The default model initially used comes from the setting(editor.stickyScroll.defaultModel) setting.

### Indent guides

The editor shows indentation guides (vertical lines) which help you quickly see matching indent levels. If you would like to disable indent guides, you can set setting(editor.guides.indentation) to false in your user or workspace [settings](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md).

## Breadcrumbs

The editor has a navigation bar at the top, also called [breadcrumbs](https://en.wikipedia.org/wiki/Breadcrumb_(navigation)). Breadcrumbs always show the file path and, if the current file type has language support for symbols, the symbol path up to the cursor position. The breadcrumbs enable you to quickly navigate between folders, files, and symbols.

Breadcrumbs

You can disable breadcrumbs with the View > Appearance > Toggle Breadcrumbs menu item or the View: Toggle Breadcrumbs command. For more information about the breadcrumbs feature, such as how to customize their appearance, see the [Breadcrumbs](by-subject/vscode-docs/docs/vscode-docs-docs-editing-editingevolved.md) section of the [Code Navigation](by-subject/vscode-docs/docs/vscode-docs-docs-editing-editingevolved.md) article.
