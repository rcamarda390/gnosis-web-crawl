---
title: "VS Code API: <a name=\"MessageOptions\"></a><span class=\"code-item\" id=552>MessageOptions</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"MessageOptions\"></a><span class=\"code-item\" id=552>MessageOptions</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-409.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-411.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="MessageOptions"></a><span class="code-item" id=552>MessageOptions</span>.

## <a name="MessageOptions"></a><span class="code-item" id=552>MessageOptions</span>

<div class="comment"><p>Options to configure the behavior of the message.</p>
<p><em>See also</em></p>
<ul>
<li><a href="#window.showInformationMessage">showInformationMessage</a></li>
<li><a href="#window.showWarningMessage">showWarningMessage</a></li>
<li><a href="#window.showErrorMessage">showErrorMessage</a></li>
</ul>
</div>

#### Properties

<a name="MessageOptions.detail"></a><span class="ts" id=554 data-target="#details-554" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">detail</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-554">
<div class="comment"><p>Human-readable detail message that is rendered less prominent. <em>Note</em> that detail
is only shown for <a href="#MessageOptions.modal">modal</a> messages.</p>
</div>
</div>

<a name="MessageOptions.modal"></a><span class="ts" id=553 data-target="#details-553" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">modal</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-553">
<div class="comment"><p>Indicates that this message should be modal.</p>
</div>
</div>

## <a name="NotebookCell"></a><span class="code-item" id=3743>NotebookCell</span>

<div class="comment"><p>Represents a cell of a <a href="#NotebookDocument">notebook</a>, either a <a href="#NotebookCellKind.Code">code</a>-cell
or <a href="#NotebookCellKind.Markup">markup</a>-cell.</p>
<p>NotebookCell instances are immutable and are kept in sync for as long as they are part of their notebook.</p>
</div>

#### Properties

<a name="NotebookCell.document"></a><span class="ts" id=3747 data-target="#details-3747" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a></span>
<div class="details collapse" id="details-3747">
<div class="comment"><p>The <a href="#TextDocument">text</a> of this cell, represented as text document.</p>
</div>
</div>

<a name="NotebookCell.executionSummary"></a><span class="ts" id=3753 data-target="#details-3753" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">executionSummary</span><span>: </span><a class="type-ref" href="#NotebookCellExecutionSummary">NotebookCellExecutionSummary</a></span>
<div class="details collapse" id="details-3753">
<div class="comment"><p>The most recent <a href="#NotebookCellExecutionSummary">execution summary</a> for this cell.</p>
</div>
</div>

<a name="NotebookCell.index"></a><span class="ts" id=3744 data-target="#details-3744" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">index</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-3744">
<div class="comment"><p>The index of this cell in its <a href="#NotebookDocument.cellAt">containing notebook</a>. The
index is updated when a cell is moved within its notebook. The index is <code>-1</code>
when the cell has been removed from its notebook.</p>
</div>
</div>
