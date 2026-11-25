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
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-666.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-668.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TreeDragAndDropController"></a><span class="code-item" id=2947>TreeDragAndDropController&lt;T&gt;<.

## <a name="TreeDragAndDropController"></a><span class="code-item" id=2947>TreeDragAndDropController&lt;T&gt;</span> (cont. 2)

<a name="TreeDragAndDropController.handleDrag"></a><span class="ts" id=2952 data-target="#details-2952" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">handleDrag</span><span>(</span><span class="ident">source</span><span>: </span>readonly <span class="type-ref">T</span>[], <span class="ident">dataTransfer</span><span>: </span><a class="type-ref" href="#DataTransfer">DataTransfer</a>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><span class="type-intrinsic">void</span> &#124; <span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-2952">
<div class="comment"><p>When the user starts dragging items from this <code>DragAndDropController</code>, <code>handleDrag</code> will be called.
Extensions can use <code>handleDrag</code> to add their <a href="#DataTransferItem"><code>DataTransferItem</code></a> items to the drag and drop.</p>
<p>Mime types added in <code>handleDrag</code> won&#39;t be available outside the application.</p>
<p>When the items are dropped on <strong>another tree item</strong> in <strong>the same tree</strong>, your <code>DataTransferItem</code> objects
will be preserved. Use the recommended mime type for the tree (<code>application/vnd.code.tree.&lt;treeidlowercase&gt;</code>) to add
tree objects in a data transfer. See the documentation for <code>DataTransferItem</code> for how best to take advantage of this.</p>
<p>To add a data transfer item that can be dragged into the editor, use the application specific mime type &quot;text/uri-list&quot;.
The data for &quot;text/uri-list&quot; should be a string with <code>toString()</code>ed Uris separated by <code>\r\n</code>. To specify a cursor position in the file,
set the Uri&#39;s fragment to <code>L3,5</code>, where 3 is the line number and 5 is the column number.</p>
</div>

## <a name="TreeDragAndDropController"></a><span class="code-item" id=2947>TreeDragAndDropController&lt;T&gt;</span> (cont. 3)

<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">source</span><span>: </span>readonly <span class="type-ref">T</span>[]</td><td><div class="comment"><p>The source items for the drag and drop operation.</p>
</div></td></tr>
<tr><td><span class="ident">dataTransfer</span><span>: </span><a class="type-ref" href="#DataTransfer">DataTransfer</a></td><td><div class="comment"><p>The data transfer associated with this drag.</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token indicating that drag has been cancelled.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span> &#124; <span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
