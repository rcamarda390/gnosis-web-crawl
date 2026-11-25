---
title: "VS Code API: <a name=\"NotebookCellExecution\"></a><span class=\"code-item\" id=3939>NotebookCellExecution</span> (cont. 6)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"NotebookCellExecution\"></a><span class=\"code-item\" id=3939>NotebookCellExecution</span> (cont. 6)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-415.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-417.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="NotebookCellExecution"></a><span class="code-item" id=3939>NotebookCellExecution</span> (cont. 6).

## <a name="NotebookCellExecution"></a><span class="code-item" id=3939>NotebookCellExecution</span> (cont. 6)

<a name="NotebookCellExecution.replaceOutput"></a><span class="ts" id=3954 data-target="#details-3954" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">replaceOutput</span><span>(</span><span class="ident">out</span><span>: </span><a class="type-ref" href="#NotebookCellOutput">NotebookCellOutput</a> &#124; readonly <a class="type-ref" href="#NotebookCellOutput">NotebookCellOutput</a>[], <span class="ident">cell</span><span>?</span><span>: </span><a class="type-ref" href="#NotebookCell">NotebookCell</a><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-3954">
<div class="comment"><p>Replace the output of the cell that is executing or of another cell that is affected by this execution.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">out</span><span>: </span><a class="type-ref" href="#NotebookCellOutput">NotebookCellOutput</a> &#124; readonly <a class="type-ref" href="#NotebookCellOutput">NotebookCellOutput</a>[]</td><td><div class="comment"><p>Output that replaces the current output.</p>
</div></td></tr>
<tr><td><span class="ident">cell</span><span>?</span><span>: </span><a class="type-ref" href="#NotebookCell">NotebookCell</a></td><td><div class="comment"><p>Cell for which output is cleared. Defaults to the <a href="#NotebookCellExecution.cell">cell</a> of
this execution.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</td><td><div class="comment"><p>A thenable that resolves when the operation finished.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="NotebookCellExecution"></a><span class="code-item" id=3939>NotebookCellExecution</span> (cont. 7)

<a name="NotebookCellExecution.replaceOutputItems"></a><span class="ts" id=3962 data-target="#details-3962" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">replaceOutputItems</span><span>(</span><span class="ident">items</span><span>: </span><a class="type-ref" href="#NotebookCellOutputItem">NotebookCellOutputItem</a> &#124; readonly <a class="type-ref" href="#NotebookCellOutputItem">NotebookCellOutputItem</a>[], <span class="ident">output</span><span>: </span><a class="type-ref" href="#NotebookCellOutput">NotebookCellOutput</a><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-3962">
<div class="comment"><p>Replace all output items of existing cell output.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">items</span><span>: </span><a class="type-ref" href="#NotebookCellOutputItem">NotebookCellOutputItem</a> &#124; readonly <a class="type-ref" href="#NotebookCellOutputItem">NotebookCellOutputItem</a>[]</td><td><div class="comment"><p>Output items that replace the items of existing output.</p>
</div></td></tr>
<tr><td><span class="ident">output</span><span>: </span><a class="type-ref" href="#NotebookCellOutput">NotebookCellOutput</a></td><td><div class="comment"><p>Output object that already exists.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</td><td><div class="comment"><p>A thenable that resolves when the operation finished.</p>
</div></td></tr>
</table>
</div>
</div>
