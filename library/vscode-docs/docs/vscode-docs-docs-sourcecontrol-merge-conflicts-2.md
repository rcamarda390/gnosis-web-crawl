---
title: "Resolve merge conflicts in VS Code: Resolve conflicts with inline actions"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/sourcecontrol/merge-conflicts.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Resolve merge conflicts in VS Code: Resolve conflicts with inline actions."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-merge-conflicts.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-merge-conflicts-3.md
---

# Resolve merge conflicts in VS Code

> Source: https://code.visualstudio.com/docs/sourcecontrol/merge-conflicts.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Resolve merge conflicts in VS Code: Resolve conflicts with inline actions.

## Resolve conflicts with inline actions

For simple conflicts, you can resolve them directly in the editor using the CodeLens actions:

1. Open a file under Merge Changes in the Source Control view (kb(workbench.view.scm)).

1. Review the conflicting sections and identify what each side represents.

1. Select one of the CodeLens actions above the conflict:
   * Accept Current Change to keep the current side.
   * Accept Incoming Change to keep the incoming side.
   * Accept Both Changes to keep both versions.

1. Repeat for each conflict, then review the whole file for missing or duplicated code.

1. Save the file and stage it with + (Stage Changes) in the Source Control view.

The file moves from Merge Changes to Staged Changes. After resolving all files, complete the operation.

> [!TIP]
> For more complex conflicts where you need to combine parts of both changes, you can manually edit the file. Delete the conflict markers (<<<<<<<, =======, >>>>>>>) and edit the content to create the desired result.

## Use the 3-way merge editor

For more complex conflicts or when you want a side-by-side view of all changes, use the 3-way merge editor. This editor provides a comprehensive view with three panels:

* Incoming (left): the incoming side of the conflict.
* Current (right): the current side.
* Result (bottom): the resolved file that will be saved.

The side labels depend on the operation in progress.

## Open the merge editor

To open the 3-way merge editor:

1. Right-click a file under Merge Changes in the Source Control view.

1. Select Open in Merge Editor. Alternatively, open the file and select Resolve in Merge Editor when the button is shown.

Screenshot showing the incoming, current, and result panels in the 3-way merge editor.

## Accept changes in the merge editor

Use the controls next to each conflict to choose which changes to include in Result:

1. Review the changes in the Incoming and Current panels.

1. Accept changes from either side or combine both. If neither choice gives the intended code, edit the result manually.

1. Check the Result panel after each choice. Use the unresolved conflict count to find conflicts that still need attention.

1. When all conflicts are resolved, review the resulting file, then select Complete Merge.

Complete Merge stages that file and closes the merge editor. It does not finish the entire repository operation. Resolve any remaining files, then complete the operation.

## Manual edits in the merge editor

Sometimes you need to combine parts of both changes or create a completely new resolution. You can edit the Result panel directly:

1. Select anywhere in the Result panel to place your cursor.

1. Edit the content as needed, combining elements from both changes or writing new code.

Review the final code even when the unresolved conflict count is zero. Resolving a textual conflict does not establish that the code works.

## Alternative layouts

Select More Actions (...) in the merge editor to switch layouts or display the base view. The base is the common version against which Git compares the two sides.

The menus next to Incoming, Current, and Result offer options for each view, such as comparing against the base or resetting the result.
