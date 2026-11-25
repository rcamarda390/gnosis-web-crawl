---
title: "VS Code API: <a name=\"NotebookEdit\"></a><span class=\"code-item\" id=930>NotebookEdit</span> (cont. 5)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"NotebookEdit\"></a><span class=\"code-item\" id=930>NotebookEdit</span> (cont. 5)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-441.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-443.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="NotebookEdit"></a><span class="code-item" id=930>NotebookEdit</span> (cont. 5).

## <a name="NotebookEdit"></a><span class="code-item" id=930>NotebookEdit</span> (cont. 5)

<a name="NotebookEdit.NotebookEdit"></a><span class="ts" id=956 data-target="#details-956" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">NotebookEdit</span><span>(</span><span class="ident">range</span><span>: </span><a class="type-ref" href="#NotebookRange">NotebookRange</a>, <span class="ident">newCells</span><span>: </span><a class="type-ref" href="#NotebookCellData">NotebookCellData</a>[]<span>)</span><span>: </span><a class="type-ref" href="#NotebookEdit">NotebookEdit</a></span>
<div class="details collapse" id="details-956">
<div class="comment"><p>Create a new notebook edit.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">range</span><span>: </span><a class="type-ref" href="#NotebookRange">NotebookRange</a></td><td><div class="comment"><p>A notebook range.</p>
</div></td></tr>
<tr><td><span class="ident">newCells</span><span>: </span><a class="type-ref" href="#NotebookCellData">NotebookCellData</a>[]</td><td><div class="comment"><p>An array of new cell data.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#NotebookEdit">NotebookEdit</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

<a name="NotebookEdit.newCellMetadata"></a><span class="ts" id=961 data-target="#details-961" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">newCellMetadata</span><span>?</span><span>: </span></span>
<div class="details collapse" id="details-961">
<div class="comment"><p>Optional new metadata for the cells.</p>
</div>
</div>

## <a name="NotebookEdit"></a><span class="code-item" id=930>NotebookEdit</span> (cont. 6)

<a name="NotebookEdit.newCells"></a><span class="ts" id=960 data-target="#details-960" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">newCells</span><span>: </span><a class="type-ref" href="#NotebookCellData">NotebookCellData</a>[]</span>
<div class="details collapse" id="details-960">
<div class="comment"><p>New cells being inserted. May be empty.</p>
</div>
</div>

<a name="NotebookEdit.newNotebookMetadata"></a><span class="ts" id=965 data-target="#details-965" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">newNotebookMetadata</span><span>?</span><span>: </span></span>
<div class="details collapse" id="details-965">
<div class="comment"><p>Optional new metadata for the notebook.</p>
</div>
</div>

<a name="NotebookEdit.range"></a><span class="ts" id=959 data-target="#details-959" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">range</span><span>: </span><a class="type-ref" href="#NotebookRange">NotebookRange</a></span>
<div class="details collapse" id="details-959">
<div class="comment"><p>Range of the cells being edited. May be empty.</p>
</div>
</div>
