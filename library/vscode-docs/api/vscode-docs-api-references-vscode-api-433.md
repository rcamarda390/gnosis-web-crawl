---
title: "VS Code API: <a name=\"NotebookDocument\"></a><span class=\"code-item\" id=3754>NotebookDocument</span> (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"NotebookDocument\"></a><span class=\"code-item\" id=3754>NotebookDocument</span> (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-432.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-434.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="NotebookDocument"></a><span class="code-item" id=3754>NotebookDocument</span> (cont. 2).

## <a name="NotebookDocument"></a><span class="code-item" id=3754>NotebookDocument</span> (cont. 2)

#### Methods

<a name="NotebookDocument.cellAt"></a><span class="ts" id=3767 data-target="#details-3767" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">cellAt</span><span>(</span><span class="ident">index</span><span>: </span><span class="type-intrinsic">number</span><span>)</span><span>: </span><a class="type-ref" href="#NotebookCell">NotebookCell</a></span>
<div class="details collapse" id="details-3767">
<div class="comment"><p>Return the cell at the specified index. The index will be adjusted to the notebook.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">index</span><span>: </span><span class="type-intrinsic">number</span></td><td><div class="comment"><p>The index of the cell to retrieve.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#NotebookCell">NotebookCell</a></td><td><div class="comment"><p>A <a href="#NotebookCell">cell</a>.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="NotebookDocument"></a><span class="code-item" id=3754>NotebookDocument</span> (cont. 3)

<a name="NotebookDocument.getCells"></a><span class="ts" id=3770 data-target="#details-3770" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">getCells</span><span>(</span><span class="ident">range</span><span>?</span><span>: </span><a class="type-ref" href="#NotebookRange">NotebookRange</a><span>)</span><span>: </span><a class="type-ref" href="#NotebookCell">NotebookCell</a>[]</span>
<div class="details collapse" id="details-3770">
<div class="comment"><p>Get the cells of this notebook. A subset can be retrieved by providing
a range. The range will be adjusted to the notebook.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">range</span><span>?</span><span>: </span><a class="type-ref" href="#NotebookRange">NotebookRange</a></td><td><div class="comment"><p>A notebook range.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#NotebookCell">NotebookCell</a>[]</td><td><div class="comment"><p>The cells contained by the range or all cells.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="NotebookDocument"></a><span class="code-item" id=3754>NotebookDocument</span> (cont. 4)

<a name="NotebookDocument.save"></a><span class="ts" id=3773 data-target="#details-3773" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">save</span><span>(</span><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">boolean</span>&gt;</span>
<div class="details collapse" id="details-3773">
<div class="comment"><p>Save the document. The saving will be handled by the corresponding <a href="#NotebookSerializer">serializer</a>.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">boolean</span>&gt;</td><td><div class="comment"><p>A promise that will resolve to true when the document
has been saved. Will return false if the file was not dirty or when save failed.</p>
</div></td></tr>
</table>
</div>
</div>
