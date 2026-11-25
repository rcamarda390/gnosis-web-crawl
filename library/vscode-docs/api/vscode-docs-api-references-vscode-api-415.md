---
title: "VS Code API: <a name=\"NotebookCellExecution\"></a><span class=\"code-item\" id=3939>NotebookCellExecution</span> (cont. 4)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"NotebookCellExecution\"></a><span class=\"code-item\" id=3939>NotebookCellExecution</span> (cont. 4)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-414.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-416.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="NotebookCellExecution"></a><span class="code-item" id=3939>NotebookCellExecution</span> (cont. 4).

## <a name="NotebookCellExecution"></a><span class="code-item" id=3939>NotebookCellExecution</span> (cont. 4)

<a name="NotebookCellExecution.clearOutput"></a><span class="ts" id=3951 data-target="#details-3951" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">clearOutput</span><span>(</span><span class="ident">cell</span><span>?</span><span>: </span><a class="type-ref" href="#NotebookCell">NotebookCell</a><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-3951">
<div class="comment"><p>Clears the output of the cell that is executing or of another cell that is affected by this execution.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">cell</span><span>?</span><span>: </span><a class="type-ref" href="#NotebookCell">NotebookCell</a></td><td><div class="comment"><p>Cell for which output is cleared. Defaults to the <a href="#NotebookCellExecution.cell">cell</a> of
this execution.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</td><td><div class="comment"><p>A thenable that resolves when the operation finished.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="NotebookCellExecution"></a><span class="code-item" id=3939>NotebookCellExecution</span> (cont. 5)

<a name="NotebookCellExecution.end"></a><span class="ts" id=3947 data-target="#details-3947" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">end</span><span>(</span><span class="ident">success</span><span>: </span><span class="type-intrinsic">boolean</span>, <span class="ident">endTime</span><span>?</span><span>: </span><span class="type-intrinsic">number</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-3947">
<div class="comment"><p>Signal that execution has ended.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">success</span><span>: </span><span class="type-intrinsic">boolean</span></td><td><div class="comment"><p>If true, a green check is shown on the cell status bar.
If false, a red X is shown.
If undefined, no check or X icon is shown.</p>
</div></td></tr>
<tr><td><span class="ident">endTime</span><span>?</span><span>: </span><span class="type-intrinsic">number</span></td><td><div class="comment"><p>The time that execution finished, in milliseconds in the Unix epoch.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
