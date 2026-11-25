---
title: "VS Code API: <a name=\"NotebookDocumentChangeEvent\"></a><span class=\"code-item\" id=3787>NotebookDocumentChangeEvent</span"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"NotebookDocumentChangeEvent\"></a><span class=\"code-item\" id=3787>NotebookDocumentChangeEvent</span."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-434.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-436.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="NotebookDocumentChangeEvent"></a><span class="code-item" id=3787>NotebookDocumentChangeEvent</span.

## <a name="NotebookDocumentChangeEvent"></a><span class="code-item" id=3787>NotebookDocumentChangeEvent</span>

<div class="comment"><p>An event describing a transactional <a href="#NotebookDocument">notebook</a> change.</p>
</div>

#### Properties

<a name="NotebookDocumentChangeEvent.cellChanges"></a><span class="ts" id=3794 data-target="#details-3794" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">cellChanges</span><span>: </span>readonly <a class="type-ref" href="#NotebookDocumentCellChange">NotebookDocumentCellChange</a>[]</span>
<div class="details collapse" id="details-3794">
<div class="comment"><p>An array of <a href="#NotebookDocumentCellChange">cell changes</a>.</p>
</div>
</div>

<a name="NotebookDocumentChangeEvent.contentChanges"></a><span class="ts" id=3793 data-target="#details-3793" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">contentChanges</span><span>: </span>readonly <a class="type-ref" href="#NotebookDocumentContentChange">NotebookDocumentContentChange</a>[]</span>
<div class="details collapse" id="details-3793">
<div class="comment"><p>An array of content changes describing added or removed <a href="#NotebookCell">cells</a>.</p>
</div>
</div>

<a name="NotebookDocumentChangeEvent.metadata"></a><span class="ts" id=3789 data-target="#details-3789" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">metadata</span><span>: </span></span>
<div class="details collapse" id="details-3789">
<div class="comment"><p>The new metadata of the notebook or <code>undefined</code> when it did not change.</p>
</div>
</div>

<a name="NotebookDocumentChangeEvent.notebook"></a><span class="ts" id=3788 data-target="#details-3788" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">notebook</span><span>: </span><a class="type-ref" href="#NotebookDocument">NotebookDocument</a></span>
<div class="details collapse" id="details-3788">
<div class="comment"><p>The affected notebook.</p>
</div>
</div>

## <a name="NotebookDocumentContentChange"></a><span class="code-item" id=3783>NotebookDocumentContentChange</span>

<div class="comment"><p>Describes a structural change to a notebook document, e.g newly added and removed cells.</p>
<p><em>See also</em>
<a href="#NotebookDocumentChangeEvent">NotebookDocumentChangeEvent</a></p>
</div>

#### Properties

<a name="NotebookDocumentContentChange.addedCells"></a><span class="ts" id=3785 data-target="#details-3785" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">addedCells</span><span>: </span>readonly <a class="type-ref" href="#NotebookCell">NotebookCell</a>[]</span>
<div class="details collapse" id="details-3785">
<div class="comment"><p>Cells that have been added to the document.</p>
</div>
</div>

<a name="NotebookDocumentContentChange.range"></a><span class="ts" id=3784 data-target="#details-3784" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">range</span><span>: </span><a class="type-ref" href="#NotebookRange">NotebookRange</a></span>
<div class="details collapse" id="details-3784">
<div class="comment"><p>The range at which cells have been either added or removed.</p>
<p>Note that no cells have been <a href="#NotebookDocumentContentChange.removedCells">removed</a>
when this range is <a href="#NotebookRange.isEmpty">empty</a>.</p>
</div>
</div>

<a name="NotebookDocumentContentChange.removedCells"></a><span class="ts" id=3786 data-target="#details-3786" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">removedCells</span><span>: </span>readonly <a class="type-ref" href="#NotebookCell">NotebookCell</a>[]</span>
<div class="details collapse" id="details-3786">
<div class="comment"><p>Cells that have been removed from the document.</p>
</div>
</div>
