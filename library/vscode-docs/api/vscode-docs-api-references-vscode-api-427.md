---
title: "VS Code API: <a name=\"NotebookController\"></a><span class=\"code-item\" id=3908>NotebookController</span> (cont. 3)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"NotebookController\"></a><span class=\"code-item\" id=3908>NotebookController</span> (cont. 3)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-426.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-428.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="NotebookController"></a><span class="code-item" id=3908>NotebookController</span> (cont. 3).

## <a name="NotebookController"></a><span class="code-item" id=3908>NotebookController</span> (cont. 3)

<a name="NotebookController.executeHandler"></a><span class="ts" id=3919 data-target="#details-3919" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">executeHandler</span><span>: </span>(cells: <a class="type-ref" href="#NotebookCell">NotebookCell</a>[], notebook: <a class="type-ref" href="#NotebookDocument">NotebookDocument</a>, controller: <a class="type-ref" href="#NotebookController">NotebookController</a>) =&gt; <span class="type-intrinsic">void</span> &#124; <span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-3919">
<div class="comment"><p>The execute handler is invoked when the run gestures in the UI are selected, e.g Run Cell, Run All,
Run Selection etc. The execute handler is responsible for creating and managing <a href="#NotebookCellExecution">execution</a>-objects.</p>
</div>
<div class="comment"></div>
<div class="signature variable-declaration-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">cells</span><span>: </span><a class="type-ref" href="#NotebookCell">NotebookCell</a>[]</td><td><div class="comment"></div></td></tr>
<tr><td><span class="ident">notebook</span><span>: </span><a class="type-ref" href="#NotebookDocument">NotebookDocument</a></td><td><div class="comment"></div></td></tr>
<tr><td><span class="ident">controller</span><span>: </span><a class="type-ref" href="#NotebookController">NotebookController</a></td><td><div class="comment"></div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span> &#124; <span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="NotebookController"></a><span class="code-item" id=3908>NotebookController</span> (cont. 4)

<a name="NotebookController.id"></a><span class="ts" id=3909 data-target="#details-3909" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-3909">
<div class="comment"><p>The identifier of this notebook controller.</p>
<p><em>Note</em> that controllers are remembered by their identifier and that extensions should use
stable identifiers across sessions.</p>
</div>
</div>
