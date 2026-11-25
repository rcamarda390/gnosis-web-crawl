---
title: "VS Code API: <a name=\"NotebookCellExecution\"></a><span class=\"code-item\" id=3939>NotebookCellExecution</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"NotebookCellExecution\"></a><span class=\"code-item\" id=3939>NotebookCellExecution</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-412.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-414.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="NotebookCellExecution"></a><span class="code-item" id=3939>NotebookCellExecution</span>.

## <a name="NotebookCellExecution"></a><span class="code-item" id=3939>NotebookCellExecution</span>

<div class="comment"><p>A NotebookCellExecution is how <a href="#NotebookController">notebook controller</a> modify a notebook cell as
it is executing.</p>
<p>When a cell execution object is created, the cell enters the [NotebookCellExecutionState.Pending Pending](#NotebookCellExecutionState.Pending Pending) state.
When <a href="#NotebookCellExecution.start">start(...)</a> is called on the execution task, it enters the [NotebookCellExecutionState.Executing Executing](#NotebookCellExecutionState.Executing Executing) state. When
<a href="#NotebookCellExecution.end">end(...)</a> is called, it enters the [NotebookCellExecutionState.Idle Idle](#NotebookCellExecutionState.Idle Idle) state.</p>
</div>

#### Properties

<a name="NotebookCellExecution.cell"></a><span class="ts" id=3940 data-target="#details-3940" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">cell</span><span>: </span><a class="type-ref" href="#NotebookCell">NotebookCell</a></span>
<div class="details collapse" id="details-3940">
<div class="comment"><p>The <a href="#NotebookCell">cell</a> for which this execution has been created.</p>
</div>
</div>

<a name="NotebookCellExecution.executionOrder"></a><span class="ts" id=3942 data-target="#details-3942" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">executionOrder</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-3942">
<div class="comment"><p>Set and unset the order of this cell execution.</p>
</div>
</div>

## <a name="NotebookCellExecution"></a><span class="code-item" id=3939>NotebookCellExecution</span> (cont. 1)

<a name="NotebookCellExecution.token"></a><span class="ts" id=3941 data-target="#details-3941" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></span>
<div class="details collapse" id="details-3941">
<div class="comment"><p>A cancellation token which will be triggered when the cell execution is canceled
from the UI.</p>
<p><em>Note</em> that the cancellation token will not be triggered when the <a href="#NotebookController">controller</a>
that created this execution uses an <a href="#NotebookController.interruptHandler">interrupt-handler</a>.</p>
</div>
</div>

#### Methods
