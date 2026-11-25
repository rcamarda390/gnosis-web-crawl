---
title: "VS Code API: <a name=\"NotebookEdit\"></a><span class=\"code-item\" id=930>NotebookEdit</span> (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"NotebookEdit\"></a><span class=\"code-item\" id=930>NotebookEdit</span> (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-440.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-442.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="NotebookEdit"></a><span class="code-item" id=930>NotebookEdit</span> (cont. 2).

## <a name="NotebookEdit"></a><span class="code-item" id=930>NotebookEdit</span> (cont. 2)

<a name="NotebookEdit.replaceCells"></a><span class="ts" id=932 data-target="#details-932" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">replaceCells</span><span>(</span><span class="ident">range</span><span>: </span><a class="type-ref" href="#NotebookRange">NotebookRange</a>, <span class="ident">newCells</span><span>: </span><a class="type-ref" href="#NotebookCellData">NotebookCellData</a>[]<span>)</span><span>: </span><a class="type-ref" href="#NotebookEdit">NotebookEdit</a></span>
<div class="details collapse" id="details-932">
<div class="comment"><p>Utility to create a edit that replaces cells in a notebook.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">range</span><span>: </span><a class="type-ref" href="#NotebookRange">NotebookRange</a></td><td><div class="comment"><p>The range of cells to replace</p>
</div></td></tr>
<tr><td><span class="ident">newCells</span><span>: </span><a class="type-ref" href="#NotebookCellData">NotebookCellData</a>[]</td><td><div class="comment"><p>The new notebook cells.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#NotebookEdit">NotebookEdit</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="NotebookEdit"></a><span class="code-item" id=930>NotebookEdit</span> (cont. 3)

<a name="NotebookEdit.updateCellMetadata"></a><span class="ts" id=943 data-target="#details-943" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">updateCellMetadata</span><span>(</span><span class="ident">index</span><span>: </span><span class="type-intrinsic">number</span>, <span class="ident">newCellMetadata</span><span>: </span><span>)</span><span>: </span><a class="type-ref" href="#NotebookEdit">NotebookEdit</a></span>
<div class="details collapse" id="details-943">
<div class="comment"><p>Utility to create an edit that update a cell&#39;s metadata.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">index</span><span>: </span><span class="type-intrinsic">number</span></td><td><div class="comment"><p>The index of the cell to update.</p>
</div></td></tr>
<tr><td><span class="ident">newCellMetadata</span><span>: </span></td><td><div class="comment"><p>The new metadata for the cell.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#NotebookEdit">NotebookEdit</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="NotebookEdit"></a><span class="code-item" id=930>NotebookEdit</span> (cont. 4)

<a name="NotebookEdit.updateNotebookMetadata"></a><span class="ts" id=950 data-target="#details-950" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">updateNotebookMetadata</span><span>(</span><span class="ident">newNotebookMetadata</span><span>: </span><span>)</span><span>: </span><a class="type-ref" href="#NotebookEdit">NotebookEdit</a></span>
<div class="details collapse" id="details-950">
<div class="comment"><p>Utility to create an edit that updates the notebook&#39;s metadata.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">newNotebookMetadata</span><span>: </span></td><td><div class="comment"><p>The new metadata for the notebook.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#NotebookEdit">NotebookEdit</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Constructors
