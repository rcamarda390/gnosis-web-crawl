---
title: "VS Code API: <a name=\"DocumentDropEdit\"></a><span class=\"code-item\" id=1573>DocumentDropEdit</span> (cont. 3)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"DocumentDropEdit\"></a><span class=\"code-item\" id=1573>DocumentDropEdit</span> (cont. 3)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-254.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-256.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="DocumentDropEdit"></a><span class="code-item" id=1573>DocumentDropEdit</span> (cont. 3).

## <a name="DocumentDropEdit"></a><span class="code-item" id=1573>DocumentDropEdit</span> (cont. 3)

<a name="DocumentDropEdit.yieldTo"></a><span class="ts" id=1581 data-target="#details-1581" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">yieldTo</span><span>?</span><span>: </span>readonly <a class="type-ref" href="#DocumentDropOrPasteEditKind">DocumentDropOrPasteEditKind</a>[]</span>
<div class="details collapse" id="details-1581">
<div class="comment"><p>Controls the ordering or multiple edits. If this provider yield to edits, it will be shown lower in the list.</p>
</div>
</div>

## <a name="DocumentDropEditProvider"></a><span class="code-item" id=1584>DocumentDropEditProvider&lt;T&gt;</span>

<div class="comment"><p>Provider which handles dropping of resources into a text editor.</p>
<p>This allows users to drag and drop resources (including resources from external apps) into the editor. While dragging
and dropping files, users can hold down <code>shift</code> to drop the file into the editor instead of opening it.
Requires <code>editor.dropIntoEditor.enabled</code> to be on.</p>
</div>

#### Methods

## <a name="DocumentDropEditProvider"></a><span class="code-item" id=1584>DocumentDropEditProvider&lt;T&gt;</span> (cont. 1)

<a name="DocumentDropEditProvider.provideDocumentDropEdits"></a><span class="ts" id=1587 data-target="#details-1587" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">provideDocumentDropEdits</span><span>(</span><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a>, <span class="ident">position</span><span>: </span><a class="type-ref" href="#Position">Position</a>, <span class="ident">dataTransfer</span><span>: </span><a class="type-ref" href="#DataTransfer">DataTransfer</a>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<span class="type-ref">T</span> &#124; <span class="type-ref">T</span>[]&gt;</span>
<div class="details collapse" id="details-1587">
<div class="comment"><p>Provide edits which inserts the content being dragged and dropped into the document.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a></td><td><div class="comment"><p>The document in which the drop occurred.</p>
</div></td></tr>
<tr><td><span class="ident">position</span><span>: </span><a class="type-ref" href="#Position">Position</a></td><td><div class="comment"><p>The position in the document where the drop occurred.</p>
</div></td></tr>
<tr><td><span class="ident">dataTransfer</span><span>: </span><a class="type-ref" href="#DataTransfer">DataTransfer</a></td><td><div class="comment"><p>A <a href="#DataTransfer">DataTransfer</a> object that holds data about what is being dragged and dropped.</p>
</div></td></tr>

## <a name="DocumentDropEditProvider"></a><span class="code-item" id=1584>DocumentDropEditProvider&lt;T&gt;</span> (cont. 2)

<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<span class="type-ref">T</span> &#124; <span class="type-ref">T</span>[]&gt;</td><td><div class="comment"><p>A <a href="#DocumentDropEdit">DocumentDropEdit</a> or a thenable that resolves to such. The lack of a result can be
signaled by returning <code>undefined</code> or <code>null</code>.</p>
</div></td></tr>
</table>
</div>
</div>
