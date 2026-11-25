---
title: "VS Code API: <a name=\"TreeDataProvider\"></a><span class=\"code-item\" id=2990>TreeDataProvider&lt;T&gt;</span> (cont. 5)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TreeDataProvider\"></a><span class=\"code-item\" id=2990>TreeDataProvider&lt;T&gt;</span> (cont. 5)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-665.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-667.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TreeDataProvider"></a><span class="code-item" id=2990>TreeDataProvider&lt;T&gt;</span> (cont. 5).

## <a name="TreeDataProvider"></a><span class="code-item" id=2990>TreeDataProvider&lt;T&gt;</span> (cont. 5)

<tr><td><span class="ident">element</span><span>: </span><span class="type-ref">T</span></td><td><div class="comment"><p>The object associated with the TreeItem.</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#TreeItem">TreeItem</a>&gt;</td><td><div class="comment"><p>The resolved tree item or a thenable that resolves to such. It is OK to return the given
<code>item</code>. When no result is returned, the given <code>item</code> will be used.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="TreeDragAndDropController"></a><span class="code-item" id=2947>TreeDragAndDropController&lt;T&gt;</span>

<div class="comment"><p>Provides support for drag and drop in <code>TreeView</code>.</p>
</div>

#### Properties

<a name="TreeDragAndDropController.dragMimeTypes"></a><span class="ts" id=2950 data-target="#details-2950" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">dragMimeTypes</span><span>: </span>readonly <span class="type-intrinsic">string</span>[]</span>
<div class="details collapse" id="details-2950">
<div class="comment"><p>The mime types that the <a href="#TreeDragAndDropController.handleDrag"><code>handleDrag</code></a> method of this <code>TreeDragAndDropController</code> may add to the tree data transfer.
This could be well-defined, existing, mime types, and also mime types defined by the extension.</p>
<p>The recommended mime type of the tree (<code>application/vnd.code.tree.&lt;treeidlowercase&gt;</code>) will be automatically added.</p>
</div>
</div>

## <a name="TreeDragAndDropController"></a><span class="code-item" id=2947>TreeDragAndDropController&lt;T&gt;</span> (cont. 1)

<a name="TreeDragAndDropController.dropMimeTypes"></a><span class="ts" id=2949 data-target="#details-2949" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">dropMimeTypes</span><span>: </span>readonly <span class="type-intrinsic">string</span>[]</span>
<div class="details collapse" id="details-2949">
<div class="comment"><p>The mime types that the <a href="#TreeDragAndDropController.handleDrop"><code>handleDrop</code></a> method of this <code>DragAndDropController</code> supports.
This could be well-defined, existing, mime types, and also mime types defined by the extension.</p>
<p>To support drops from trees, you will need to add the mime type of that tree.
This includes drops from within the same tree.
The mime type of a tree is recommended to be of the format <code>application/vnd.code.tree.&lt;treeidlowercase&gt;</code>.</p>
<p>Use the special <code>files</code> mime type to support all types of dropped files <a href="#DataTransferFile">files</a>, regardless of the file&#39;s actual mime type.</p>
<p>To learn the mime type of a dragged item:</p>
<ol>
<li>Set up your <code>DragAndDropController</code></li>
<li>Use the Developer: Set Log Level... command to set the level to &quot;Debug&quot;</li>
<li>Open the developer tools and drag the item with unknown mime type over your tree. The mime types will be logged to the developer console</li>
</ol>
<p>Note that mime types that cannot be sent to the extension will be omitted.</p>
</div>
</div>

#### Methods
