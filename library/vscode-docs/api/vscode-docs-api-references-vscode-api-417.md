---
title: "VS Code API: <a name=\"NotebookCellExecution\"></a><span class=\"code-item\" id=3939>NotebookCellExecution</span> (cont. 8)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"NotebookCellExecution\"></a><span class=\"code-item\" id=3939>NotebookCellExecution</span> (cont. 8)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-416.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-418.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="NotebookCellExecution"></a><span class="code-item" id=3939>NotebookCellExecution</span> (cont. 8).

## <a name="NotebookCellExecution"></a><span class="code-item" id=3939>NotebookCellExecution</span> (cont. 8)

<a name="NotebookCellExecution.start"></a><span class="ts" id=3944 data-target="#details-3944" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">start</span><span>(</span><span class="ident">startTime</span><span>?</span><span>: </span><span class="type-intrinsic">number</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-3944">
<div class="comment"><p>Signal that the execution has begun.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">startTime</span><span>?</span><span>: </span><span class="type-intrinsic">number</span></td><td><div class="comment"><p>The time that execution began, in milliseconds in the Unix epoch. Used to drive the clock
that shows for how long a cell has been running. If not given, the clock won&#39;t be shown.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="NotebookCellExecutionSummary"></a><span class="code-item" id=3804>NotebookCellExecutionSummary</span>

<div class="comment"><p>The summary of a notebook cell execution.</p>
</div>

#### Properties

<a name="NotebookCellExecutionSummary.executionOrder"></a><span class="ts" id=3805 data-target="#details-3805" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">executionOrder</span><span>?</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-3805">
<div class="comment"><p>The order in which the execution happened.</p>
</div>
</div>

<a name="NotebookCellExecutionSummary.success"></a><span class="ts" id=3806 data-target="#details-3806" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">success</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-3806">
<div class="comment"><p>If the execution finished successfully.</p>
</div>
</div>

<a name="NotebookCellExecutionSummary.timing"></a><span class="ts" id=3807 data-target="#details-3807" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">timing</span><span>?</span><span>: </span>{endTime: <span class="type-intrinsic">number</span>, startTime: <span class="type-intrinsic">number</span>}</span>
<div class="details collapse" id="details-3807">
<div class="comment"><p>The times at which execution started and ended, as unix timestamps</p>
</div>
<div class="signature variable-declaration-child">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td>endTime: <span class="type-intrinsic">number</span></td><td><div class="comment"><p>Execution end time.</p>
</div></td></tr>
<tr><td>startTime: <span class="type-intrinsic">number</span></td><td><div class="comment"><p>Execution start time.</p>
</div></td></tr>
</table>
</div>
</div>
