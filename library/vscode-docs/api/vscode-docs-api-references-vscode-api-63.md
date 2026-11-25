---
title: "VS Code API: notebooks (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: notebooks (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-62.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-64.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: notebooks (cont. 1).

## notebooks (cont. 1)

<a name="notebooks.createNotebookController"></a><span class="ts" id=3991 data-target="#details-3991" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">createNotebookController</span><span>(</span><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">notebookType</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">handler</span><span>?</span><span>: </span>(cells: <a class="type-ref" href="#NotebookCell">NotebookCell</a>[], notebook: <a class="type-ref" href="#NotebookDocument">NotebookDocument</a>, controller: <a class="type-ref" href="#NotebookController">NotebookController</a>) =&gt; <span class="type-intrinsic">void</span> &#124; <span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;<span>)</span><span>: </span><a class="type-ref" href="#NotebookController">NotebookController</a></span>
<div class="details collapse" id="details-3991">
<div class="comment"><p>Creates a new notebook controller.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>Identifier of the controller. Must be unique per extension.</p>
</div></td></tr>
<tr><td><span class="ident">notebookType</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>A notebook type for which this controller is for.</p>
</div></td></tr>
<tr><td><span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The label of the controller.</p>
</div></td></tr>

## notebooks (cont. 2)

<tr><td><span class="ident">handler</span><span>?</span><span>: </span>(cells: <a class="type-ref" href="#NotebookCell">NotebookCell</a>[], notebook: <a class="type-ref" href="#NotebookDocument">NotebookDocument</a>, controller: <a class="type-ref" href="#NotebookController">NotebookController</a>) =&gt; <span class="type-intrinsic">void</span> &#124; <span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</td><td><div class="comment"><p>The execute-handler of the controller.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#NotebookController">NotebookController</a></td><td><div class="comment"><p>A new notebook controller.</p>
</div></td></tr>
</table>
</div>
</div>
