---
title: "VS Code API: <a name=\"NotebookControllerAffinity\"></a><span class=\"code-item\" id=3905>NotebookControllerAffinity</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"NotebookControllerAffinity\"></a><span class=\"code-item\" id=3905>NotebookControllerAffinity</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-430.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-432.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="NotebookControllerAffinity"></a><span class="code-item" id=3905>NotebookControllerAffinity</span>.

## <a name="NotebookControllerAffinity"></a><span class="code-item" id=3905>NotebookControllerAffinity</span>

<div class="comment"><p>Notebook controller affinity for notebook documents.</p>
<p><em>See also</em>
<a href="#NotebookController.updateNotebookAffinity">NotebookController.updateNotebookAffinity</a></p>
</div>

#### Enumeration Members

<a name="NotebookControllerAffinity.Default"></a><span class="ts" id=3906 data-target="#details-3906" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Default</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-3906">
<div class="comment"><p>Default affinity.</p>
</div>
</div>

<a name="NotebookControllerAffinity.Preferred"></a><span class="ts" id=3907 data-target="#details-3907" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Preferred</span><span>: </span><span class="type-literal">2</span></span>
<div class="details collapse" id="details-3907">
<div class="comment"><p>A controller is preferred for a notebook.</p>
</div>
</div>

## <a name="NotebookData"></a><span class="code-item" id=3877>NotebookData</span>

<div class="comment"><p>Raw representation of a notebook.</p>
<p>Extensions are responsible for creating <a href="#NotebookData">NotebookData</a> so that the editor
can create a <a href="#NotebookDocument">NotebookDocument</a>.</p>
<p><em>See also</em>
<a href="#NotebookSerializer">NotebookSerializer</a></p>
</div>

#### Constructors

<a name="NotebookData.NotebookData"></a><span class="ts" id=3879 data-target="#details-3879" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">NotebookData</span><span>(</span><span class="ident">cells</span><span>: </span><a class="type-ref" href="#NotebookCellData">NotebookCellData</a>[]<span>)</span><span>: </span><a class="type-ref" href="#NotebookData">NotebookData</a></span>
<div class="details collapse" id="details-3879">
<div class="comment"><p>Create new notebook data.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">cells</span><span>: </span><a class="type-ref" href="#NotebookCellData">NotebookCellData</a>[]</td><td><div class="comment"><p>An array of cell data.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#NotebookData">NotebookData</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

<a name="NotebookData.cells"></a><span class="ts" id=3881 data-target="#details-3881" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">cells</span><span>: </span><a class="type-ref" href="#NotebookCellData">NotebookCellData</a>[]</span>
<div class="details collapse" id="details-3881">
<div class="comment"><p>The cell data of this notebook data.</p>
</div>
</div>

## <a name="NotebookData"></a><span class="code-item" id=3877>NotebookData</span> (cont. 1)

<a name="NotebookData.metadata"></a><span class="ts" id=3882 data-target="#details-3882" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">metadata</span><span>?</span><span>: </span></span>
<div class="details collapse" id="details-3882">
<div class="comment"><p>Arbitrary metadata of notebook data.</p>
</div>
</div>
