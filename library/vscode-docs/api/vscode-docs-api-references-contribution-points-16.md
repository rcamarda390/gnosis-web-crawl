---
title: "Contribution Points: Menu command arguments"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/contribution-points.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Contribution Points: Menu command arguments."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points-15.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points-17.md
---

# Contribution Points

> Source: https://code.visualstudio.com/api/references/contribution-points.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Contribution Points: Menu command arguments.

## Menu command arguments

When you invoke an extension command from a menu, VS Code passes context from that menu to the handler registered with vscode.commands.registerCommand. The arguments depend on the menu location:

| Menu location | Arguments passed to the handler, in order |
| --- | --- |
| editor/context | The Uri of the document in which you opened the context menu. |
| editor/context/copy | The Uri of the document in which you opened the context menu. |
| explorer/context | The Uri of the file or folder on which you opened the context menu, followed by an array of selected resource URIs. If the target is part of a multiple selection, the array contains that selection. Otherwise, it contains only the target resource. |
| editor/title | The editor's resource Uri, followed by an editor context object containing groupId. |
| editor/title/context | The target editor's resource Uri, followed by an editor context object containing groupId and editorIndex. |
| timeline/title | The Uri of the file or folder whose timeline is shown, or undefined for the workspace timeline. |
| timeline/item/context | The TimelineItem, the timeline's resource Uri (or undefined for the workspace timeline), the provider ID, and the selected items from that provider when the target belongs to a multi-selection. Otherwise, the fourth argument is undefined. |

The editor context identifies an editor group and, for a tab context menu, the editor's index in that group. A groupId is an internal group identifier, not a ViewColumn. Prefer the resource URI when your command operates on a document. For editors without a resource URI, the context object is the first argument.

If you open the Explorer context menu on empty space, the first argument is the workspace folder URI when there is only one workspace folder, or an empty object otherwise. The selected resources array is empty. Check that the argument is a URI before using it as a resource.

## Menu command arguments (cont. 1)

Commands contributed to editor/lineNumber/context receive an object with uri and lineNumber properties. The uri is the document URI and lineNumber is the one-based line number. These menu items can also reference the editorLineNumber context key in their when clauses, for example by using the in or not in operators with an array-valued context key managed by the extension.

Other menus supply context specific to their feature. For example, view/item/context in an extension's [Tree View](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-tree-view.md) passes the tree element supplied by its TreeDataProvider. If the target belongs to a multiple selection, a second argument contains the selected elements. Otherwise, the second argument is undefined. For Source Control menu arguments, see [Source Control menus](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-scm-provider.md).

Timeline item commands receive the provider extension's original items when handled by that extension. Other extensions receive read-only copies without the command property. See [Timeline actions](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-timeline.md) for examples and selection context keys.

These menu arguments are not automatically supplied when you invoke the same command from the Command Palette or a keyboard shortcut. See [Command handler arguments](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-command.md) for the other invocation methods and an example that handles a missing resource.
