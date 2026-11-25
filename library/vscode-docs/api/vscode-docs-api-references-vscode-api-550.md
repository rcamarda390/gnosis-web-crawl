---
title: "VS Code API: <a name=\"TabInputNotebook\"></a><span class=\"code-item\" id=4739>TabInputNotebook</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TabInputNotebook\"></a><span class=\"code-item\" id=4739>TabInputNotebook</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-549.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-551.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TabInputNotebook"></a><span class="code-item" id=4739>TabInputNotebook</span>.

## <a name="TabInputNotebook"></a><span class="code-item" id=4739>TabInputNotebook</span>

<div class="comment"><p>The tab represents a notebook.</p>
</div>

#### Constructors

<a name="TabInputNotebook.TabInputNotebook"></a><span class="ts" id=4741 data-target="#details-4741" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">TabInputNotebook</span><span>(</span><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a>, <span class="ident">notebookType</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#TabInputNotebook">TabInputNotebook</a></span>
<div class="details collapse" id="details-4741">
<div class="comment"><p>Constructs a new tab input for a notebook.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>The uri of the notebook.</p>
</div></td></tr>
<tr><td><span class="ident">notebookType</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The type of notebook. Maps to <a href="#NotebookDocument.notebookType">NotebookDocuments&#39;s notebookType</a></p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#TabInputNotebook">TabInputNotebook</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

<a name="TabInputNotebook.notebookType"></a><span class="ts" id=4745 data-target="#details-4745" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">notebookType</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4745">
<div class="comment"><p>The type of notebook. Maps to <a href="#NotebookDocument.notebookType">NotebookDocuments&#39;s notebookType</a></p>
</div>
</div>

## <a name="TabInputNotebook"></a><span class="code-item" id=4739>TabInputNotebook</span> (cont. 1)

<a name="TabInputNotebook.uri"></a><span class="ts" id=4744 data-target="#details-4744" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></span>
<div class="details collapse" id="details-4744">
<div class="comment"><p>The uri that the tab is representing.</p>
</div>
</div>
