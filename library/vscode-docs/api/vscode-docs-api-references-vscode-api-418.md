---
title: "VS Code API: <a name=\"NotebookCellKind\"></a><span class=\"code-item\" id=3740>NotebookCellKind</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"NotebookCellKind\"></a><span class=\"code-item\" id=3740>NotebookCellKind</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-417.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-419.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="NotebookCellKind"></a><span class="code-item" id=3740>NotebookCellKind</span>.

## <a name="NotebookCellKind"></a><span class="code-item" id=3740>NotebookCellKind</span>

<div class="comment"><p>A notebook cell kind.</p>
</div>

#### Enumeration Members

<a name="NotebookCellKind.Markup"></a><span class="ts" id=3741 data-target="#details-3741" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Markup</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-3741">
<div class="comment"><p>A markup-cell is formatted source that is used for display.</p>
</div>
</div>

<a name="NotebookCellKind.Code"></a><span class="ts" id=3742 data-target="#details-3742" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Code</span><span>: </span><span class="type-literal">2</span></span>
<div class="details collapse" id="details-3742">
<div class="comment"><p>A code-cell is source that can be <a href="#NotebookController">executed</a> and that
produces <a href="#NotebookCellOutput">output</a>.</p>
</div>
</div>

## <a name="NotebookCellOutput"></a><span class="code-item" id=3849>NotebookCellOutput</span>

<div class="comment"><p>Notebook cell output represents a result of executing a cell. It is a container type for multiple
<a href="#NotebookCellOutputItem">output items</a> where contained items represent the same result but
use different MIME types.</p>
</div>

#### Constructors

<a name="NotebookCellOutput.NotebookCellOutput"></a><span class="ts" id=3851 data-target="#details-3851" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">NotebookCellOutput</span><span>(</span><span class="ident">items</span><span>: </span><a class="type-ref" href="#NotebookCellOutputItem">NotebookCellOutputItem</a>[], <span class="ident">metadata</span><span>?</span><span>: </span><span>)</span><span>: </span><a class="type-ref" href="#NotebookCellOutput">NotebookCellOutput</a></span>
<div class="details collapse" id="details-3851">
<div class="comment"><p>Create new notebook output.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">items</span><span>: </span><a class="type-ref" href="#NotebookCellOutputItem">NotebookCellOutputItem</a>[]</td><td><div class="comment"><p>Notebook output items.</p>
</div></td></tr>
<tr><td><span class="ident">metadata</span><span>?</span><span>: </span></td><td><div class="comment"><p>Optional metadata.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#NotebookCellOutput">NotebookCellOutput</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties
