---
title: "VS Code API: <a name=\"NotebookController\"></a><span class=\"code-item\" id=3908>NotebookController</span> (cont. 9)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"NotebookController\"></a><span class=\"code-item\" id=3908>NotebookController</span> (cont. 9)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-429.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-431.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="NotebookController"></a><span class="code-item" id=3908>NotebookController</span> (cont. 9).

## <a name="NotebookController"></a><span class="code-item" id=3908>NotebookController</span> (cont. 9)

<a name="NotebookController.createNotebookCellExecution"></a><span class="ts" id=3917 data-target="#details-3917" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">createNotebookCellExecution</span><span>(</span><span class="ident">cell</span><span>: </span><a class="type-ref" href="#NotebookCell">NotebookCell</a><span>)</span><span>: </span><a class="type-ref" href="#NotebookCellExecution">NotebookCellExecution</a></span>
<div class="details collapse" id="details-3917">
<div class="comment"><p>Create a cell execution task.</p>
<p><em>Note</em> that there can only be one execution per cell at a time and that an error is thrown if
a cell execution is created while another is still active.</p>
<p>This should be used in response to the <a href="#NotebookController.executeHandler">execution handler</a>
being called or when cell execution has been started else, e.g when a cell was already
executing or when cell execution was triggered from another source.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">cell</span><span>: </span><a class="type-ref" href="#NotebookCell">NotebookCell</a></td><td><div class="comment"><p>The notebook cell for which to create the execution.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#NotebookCellExecution">NotebookCellExecution</a></td><td><div class="comment"><p>A notebook cell execution.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="NotebookController"></a><span class="code-item" id=3908>NotebookController</span> (cont. 10)

<a name="NotebookController.dispose"></a><span class="ts" id=3938 data-target="#details-3938" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">dispose</span><span>(</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-3938">
<div class="comment"><p>Dispose and free associated resources.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="NotebookController"></a><span class="code-item" id=3908>NotebookController</span> (cont. 11)

<a name="NotebookController.updateNotebookAffinity"></a><span class="ts" id=3934 data-target="#details-3934" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">updateNotebookAffinity</span><span>(</span><span class="ident">notebook</span><span>: </span><a class="type-ref" href="#NotebookDocument">NotebookDocument</a>, <span class="ident">affinity</span><span>: </span><a class="type-ref" href="#NotebookControllerAffinity">NotebookControllerAffinity</a><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-3934">
<div class="comment"><p>A controller can set affinities for specific notebook documents. This allows a controller
to be presented more prominent for some notebooks.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">notebook</span><span>: </span><a class="type-ref" href="#NotebookDocument">NotebookDocument</a></td><td><div class="comment"><p>The notebook for which a priority is set.</p>
</div></td></tr>
<tr><td><span class="ident">affinity</span><span>: </span><a class="type-ref" href="#NotebookControllerAffinity">NotebookControllerAffinity</a></td><td><div class="comment"><p>A controller affinity</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
