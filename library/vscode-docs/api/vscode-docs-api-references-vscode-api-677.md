---
title: "VS Code API: <a name=\"TreeViewOptions\"></a><span class=\"code-item\" id=2897>TreeViewOptions&lt;T&gt;</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TreeViewOptions\"></a><span class=\"code-item\" id=2897>TreeViewOptions&lt;T&gt;</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-676.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-678.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TreeViewOptions"></a><span class="code-item" id=2897>TreeViewOptions&lt;T&gt;</span>.

## <a name="TreeViewOptions"></a><span class="code-item" id=2897>TreeViewOptions&lt;T&gt;</span>

<div class="comment"><p>Options for creating a <a href="#TreeView">TreeView</a></p>
</div>

#### Properties

<a name="TreeViewOptions.canSelectMany"></a><span class="ts" id=2901 data-target="#details-2901" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">canSelectMany</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-2901">
<div class="comment"><p>Whether the tree supports multi-select. When the tree supports multi-select and a command is executed from the tree,
the first argument to the command is the tree item that the command was executed on and the second argument is an
array containing all selected tree items.</p>
</div>
</div>

<a name="TreeViewOptions.dragAndDropController"></a><span class="ts" id=2902 data-target="#details-2902" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">dragAndDropController</span><span>?</span><span>: </span><a class="type-ref" href="#TreeDragAndDropController&amp;lt;T&amp;gt;">TreeDragAndDropController</a>&lt;<span class="type-ref">T</span>&gt;</span>
<div class="details collapse" id="details-2902">
<div class="comment"><p>An optional interface to implement drag and drop in the tree view.</p>
</div>
</div>

## <a name="TreeViewOptions"></a><span class="code-item" id=2897>TreeViewOptions&lt;T&gt;</span> (cont. 1)

<a name="TreeViewOptions.manageCheckboxStateManually"></a><span class="ts" id=2903 data-target="#details-2903" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">manageCheckboxStateManually</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-2903">
<div class="comment"><p>By default, when the children of a tree item have already been fetched, child checkboxes are automatically managed based on the checked state of the parent tree item.
If the tree item is collapsed by default (meaning that the children haven&#39;t yet been fetched) then child checkboxes will not be updated.
To override this behavior and manage child and parent checkbox state in the extension, set this to <code>true</code>.</p>
<p>Examples where <a href="#TreeViewOptions.manageCheckboxStateManually">TreeViewOptions.manageCheckboxStateManually</a> is false, the default behavior:</p>
<ol>
<li><p>A tree item is checked, then its children are fetched. The children will be checked.</p>
</li>
<li><p>A tree item&#39;s parent is checked. The tree item and all of it&#39;s siblings will be checked.</p>
</li>
</ol>
<ul>
<li><input disabled="" type="checkbox"> Parent<ul>
<li><input disabled="" type="checkbox"> Child 1</li>
<li><input disabled="" type="checkbox"> Child 2
When the user checks Parent, the tree will look like this:</li>
</ul>
</li>
<li><input checked="" disabled="" type="checkbox"> Parent<ul>
<li><input checked="" disabled="" type="checkbox"> Child 1</li>
<li><input checked="" disabled="" type="checkbox"> Child 2</li>
</ul>
</li>
</ul>
<ol start="3">
<li>A tree item and all of it&#39;s siblings are checked. The parent will be checked.</li>
</ol>
<ul>
<li><input disabled="" type="checkbox"> Parent<ul>
<li><input disabled="" type="checkbox"> Child 1</li>
<li><input disabled="" type="checkbox"> Child 2
When the user checks Child 1 and Child 2, the tree will look like this:</li>
</ul>
