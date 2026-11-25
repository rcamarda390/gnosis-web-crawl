---
title: "VS Code API: <a name=\"TreeDragAndDropController\"></a><span class=\"code-item\" id=2947>TreeDragAndDropController&lt;T&gt;<"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TreeDragAndDropController\"></a><span class=\"code-item\" id=2947>TreeDragAndDropController&lt;T&gt;<."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-667.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-669.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TreeDragAndDropController"></a><span class="code-item" id=2947>TreeDragAndDropController&lt;T&gt;<.

## <a name="TreeDragAndDropController"></a><span class="code-item" id=2947>TreeDragAndDropController&lt;T&gt;</span> (cont. 4)

<a name="TreeDragAndDropController.handleDrop"></a><span class="ts" id=2957 data-target="#details-2957" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">handleDrop</span><span>(</span><span class="ident">target</span><span>: </span><span class="type-ref">T</span>, <span class="ident">dataTransfer</span><span>: </span><a class="type-ref" href="#DataTransfer">DataTransfer</a>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><span class="type-intrinsic">void</span> &#124; <span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-2957">
<div class="comment"><p>Called when a drag and drop action results in a drop on the tree that this <code>DragAndDropController</code> belongs to.</p>
<p>Extensions should fire <a href="#TreeDataProvider.onDidChangeTreeData">onDidChangeTreeData</a> for any elements that need to be refreshed.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">target</span><span>: </span><span class="type-ref">T</span></td><td><div class="comment"><p>The target tree element that the drop is occurring on. When undefined, the target is the root.</p>
</div></td></tr>
<tr><td><span class="ident">dataTransfer</span><span>: </span><a class="type-ref" href="#DataTransfer">DataTransfer</a></td><td><div class="comment"><p>The data transfer items of the source of the drag.</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token indicating that the drop has been cancelled.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>

## <a name="TreeDragAndDropController"></a><span class="code-item" id=2947>TreeDragAndDropController&lt;T&gt;</span> (cont. 5)

<tr><td><span class="type-intrinsic">void</span> &#124; <span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
