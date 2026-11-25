---
title: "VS Code API: <a name=\"NotebookEdit\"></a><span class=\"code-item\" id=930>NotebookEdit</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"NotebookEdit\"></a><span class=\"code-item\" id=930>NotebookEdit</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-439.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-441.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="NotebookEdit"></a><span class="code-item" id=930>NotebookEdit</span>.

## <a name="NotebookEdit"></a><span class="code-item" id=930>NotebookEdit</span>

<div class="comment"><p>A notebook edit represents edits that should be applied to the contents of a notebook.</p>
</div>

#### Static

<a name="NotebookEdit.deleteCells"></a><span class="ts" id=940 data-target="#details-940" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">deleteCells</span><span>(</span><span class="ident">range</span><span>: </span><a class="type-ref" href="#NotebookRange">NotebookRange</a><span>)</span><span>: </span><a class="type-ref" href="#NotebookEdit">NotebookEdit</a></span>
<div class="details collapse" id="details-940">
<div class="comment"><p>Utility to create an edit that deletes cells in a notebook.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">range</span><span>: </span><a class="type-ref" href="#NotebookRange">NotebookRange</a></td><td><div class="comment"><p>The range of cells to delete.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#NotebookEdit">NotebookEdit</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="NotebookEdit"></a><span class="code-item" id=930>NotebookEdit</span> (cont. 1)

<a name="NotebookEdit.insertCells"></a><span class="ts" id=936 data-target="#details-936" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">insertCells</span><span>(</span><span class="ident">index</span><span>: </span><span class="type-intrinsic">number</span>, <span class="ident">newCells</span><span>: </span><a class="type-ref" href="#NotebookCellData">NotebookCellData</a>[]<span>)</span><span>: </span><a class="type-ref" href="#NotebookEdit">NotebookEdit</a></span>
<div class="details collapse" id="details-936">
<div class="comment"><p>Utility to create an edit that replaces cells in a notebook.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">index</span><span>: </span><span class="type-intrinsic">number</span></td><td><div class="comment"><p>The index to insert cells at.</p>
</div></td></tr>
<tr><td><span class="ident">newCells</span><span>: </span><a class="type-ref" href="#NotebookCellData">NotebookCellData</a>[]</td><td><div class="comment"><p>The new notebook cells.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#NotebookEdit">NotebookEdit</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
