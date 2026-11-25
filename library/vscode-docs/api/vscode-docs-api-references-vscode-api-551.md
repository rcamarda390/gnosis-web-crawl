---
title: "VS Code API: <a name=\"TabInputNotebookDiff\"></a><span class=\"code-item\" id=4746>TabInputNotebookDiff</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TabInputNotebookDiff\"></a><span class=\"code-item\" id=4746>TabInputNotebookDiff</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-550.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-552.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TabInputNotebookDiff"></a><span class="code-item" id=4746>TabInputNotebookDiff</span>.

## <a name="TabInputNotebookDiff"></a><span class="code-item" id=4746>TabInputNotebookDiff</span>

<div class="comment"><p>The tabs represents two notebooks in a diff configuration.</p>
</div>

#### Constructors

<a name="TabInputNotebookDiff.TabInputNotebookDiff"></a><span class="ts" id=4748 data-target="#details-4748" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">TabInputNotebookDiff</span><span>(</span><span class="ident">original</span><span>: </span><a class="type-ref" href="#Uri">Uri</a>, <span class="ident">modified</span><span>: </span><a class="type-ref" href="#Uri">Uri</a>, <span class="ident">notebookType</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#TabInputNotebookDiff">TabInputNotebookDiff</a></span>
<div class="details collapse" id="details-4748">
<div class="comment"><p>Constructs a notebook diff tab input.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">original</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>The uri of the original unmodified notebook.</p>
</div></td></tr>
<tr><td><span class="ident">modified</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>The uri of the modified notebook.</p>
</div></td></tr>
<tr><td><span class="ident">notebookType</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The type of notebook. Maps to <a href="#NotebookDocument.notebookType">NotebookDocuments&#39;s notebookType</a></p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#TabInputNotebookDiff">TabInputNotebookDiff</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

## <a name="TabInputNotebookDiff"></a><span class="code-item" id=4746>TabInputNotebookDiff</span> (cont. 1)

<a name="TabInputNotebookDiff.modified"></a><span class="ts" id=4753 data-target="#details-4753" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">modified</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></span>
<div class="details collapse" id="details-4753">
<div class="comment"><p>The uri of the modified notebook.</p>
</div>
</div>

<a name="TabInputNotebookDiff.notebookType"></a><span class="ts" id=4754 data-target="#details-4754" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">notebookType</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4754">
<div class="comment"><p>The type of notebook. Maps to <a href="#NotebookDocument.notebookType">NotebookDocuments&#39;s notebookType</a></p>
</div>
</div>

<a name="TabInputNotebookDiff.original"></a><span class="ts" id=4752 data-target="#details-4752" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">original</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></span>
<div class="details collapse" id="details-4752">
<div class="comment"><p>The uri of the original notebook.</p>
</div>
</div>
