---
title: "VS Code API: <a name=\"TreeItem\"></a><span class=\"code-item\" id=3007>TreeItem</span> (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TreeItem\"></a><span class=\"code-item\" id=3007>TreeItem</span> (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-669.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-671.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TreeItem"></a><span class="code-item" id=3007>TreeItem</span> (cont. 2).

## <a name="TreeItem"></a><span class="code-item" id=3007>TreeItem</span> (cont. 2)

<a name="TreeItem.accessibilityInformation"></a><span class="ts" id=3024 data-target="#details-3024" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">accessibilityInformation</span><span>?</span><span>: </span><a class="type-ref" href="#AccessibilityInformation">AccessibilityInformation</a></span>
<div class="details collapse" id="details-3024">
<div class="comment"><p>Accessibility information used when screen reader interacts with this tree item.
Generally, a TreeItem has no need to set the <code>role</code> of the accessibilityInformation;
however, there are cases where a TreeItem is not displayed in a tree-like way where setting the <code>role</code> may make sense.</p>
</div>
</div>

<a name="TreeItem.checkboxState"></a><span class="ts" id=3025 data-target="#details-3025" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">checkboxState</span><span>?</span><span>: </span><a class="type-ref" href="#TreeItemCheckboxState">TreeItemCheckboxState</a> &#124; {accessibilityInformation: <a class="type-ref" href="#AccessibilityInformation">AccessibilityInformation</a>, state: <a class="type-ref" href="#TreeItemCheckboxState">TreeItemCheckboxState</a>, tooltip: <span class="type-intrinsic">string</span>}</span>
<div class="details collapse" id="details-3025">
<div class="comment"><p><a href="#TreeItemCheckboxState">TreeItemCheckboxState</a> of the tree item.
<a href="#TreeDataProvider.onDidChangeTreeData">onDidChangeTreeData</a> should be fired when <a href="#TreeItem.checkboxState">checkboxState</a> changes.</p>
</div>
</div>

## <a name="TreeItem"></a><span class="code-item" id=3007>TreeItem</span> (cont. 3)

<a name="TreeItem.collapsibleState"></a><span class="ts" id=3022 data-target="#details-3022" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">collapsibleState</span><span>?</span><span>: </span><a class="type-ref" href="#TreeItemCollapsibleState">TreeItemCollapsibleState</a></span>
<div class="details collapse" id="details-3022">
<div class="comment"><p><a href="#TreeItemCollapsibleState">TreeItemCollapsibleState</a> of the tree item.</p>
</div>
</div>

<a name="TreeItem.command"></a><span class="ts" id=3021 data-target="#details-3021" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">command</span><span>?</span><span>: </span><a class="type-ref" href="#Command">Command</a></span>
<div class="details collapse" id="details-3021">
<div class="comment"><p>The <a href="#Command">Command</a> that should be executed when the tree item is selected.</p>
<p>Please use <code>vscode.open</code> or <code>vscode.diff</code> as command IDs when the tree item is opening
something in the editor. Using these commands ensures that the resulting editor will
appear consistent with how other built-in trees open editors.</p>
</div>
</div>
