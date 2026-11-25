---
title: "VS Code API: <a name=\"NotebookCell\"></a><span class=\"code-item\" id=3743>NotebookCell</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"NotebookCell\"></a><span class=\"code-item\" id=3743>NotebookCell</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-410.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-412.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="NotebookCell"></a><span class="code-item" id=3743>NotebookCell</span> (cont. 1).

## <a name="NotebookCell"></a><span class="code-item" id=3743>NotebookCell</span> (cont. 1)

<a name="NotebookCell.kind"></a><span class="ts" id=3746 data-target="#details-3746" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">kind</span><span>: </span><a class="type-ref" href="#NotebookCellKind">NotebookCellKind</a></span>
<div class="details collapse" id="details-3746">
<div class="comment"><p>The kind of this cell.</p>
</div>
</div>

<a name="NotebookCell.metadata"></a><span class="ts" id=3748 data-target="#details-3748" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">metadata</span><span>: </span></span>
<div class="details collapse" id="details-3748">
<div class="comment"><p>The metadata of this cell. Can be anything but must be JSON-stringifyable.</p>
</div>
</div>

<a name="NotebookCell.notebook"></a><span class="ts" id=3745 data-target="#details-3745" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">notebook</span><span>: </span><a class="type-ref" href="#NotebookDocument">NotebookDocument</a></span>
<div class="details collapse" id="details-3745">
<div class="comment"><p>The <a href="#NotebookDocument">notebook</a> that contains this cell.</p>
</div>
</div>

<a name="NotebookCell.outputs"></a><span class="ts" id=3752 data-target="#details-3752" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">outputs</span><span>: </span>readonly <a class="type-ref" href="#NotebookCellOutput">NotebookCellOutput</a>[]</span>
<div class="details collapse" id="details-3752">
<div class="comment"><p>The outputs of this cell.</p>
</div>
</div>

## <a name="NotebookCellData"></a><span class="code-item" id=3862>NotebookCellData</span>

<div class="comment"><p>NotebookCellData is the raw representation of notebook cells. Its is part of <a href="#NotebookData">NotebookData</a>.</p>
</div>

#### Constructors

<a name="NotebookCellData.NotebookCellData"></a><span class="ts" id=3864 data-target="#details-3864" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">NotebookCellData</span><span>(</span><span class="ident">kind</span><span>: </span><a class="type-ref" href="#NotebookCellKind">NotebookCellKind</a>, <span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">languageId</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#NotebookCellData">NotebookCellData</a></span>
<div class="details collapse" id="details-3864">
<div class="comment"><p>Create new cell data. Minimal cell data specifies its kind, its source value, and the
language identifier of its source.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">kind</span><span>: </span><a class="type-ref" href="#NotebookCellKind">NotebookCellKind</a></td><td><div class="comment"><p>The kind.</p>
</div></td></tr>
<tr><td><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The source value.</p>
</div></td></tr>
<tr><td><span class="ident">languageId</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The language identifier of the source value.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#NotebookCellData">NotebookCellData</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties
