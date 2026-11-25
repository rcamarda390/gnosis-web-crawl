---
title: "VS Code API: <a name=\"NotebookDocumentCellChange\"></a><span class=\"code-item\" id=3774>NotebookDocumentCellChange</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"NotebookDocumentCellChange\"></a><span class=\"code-item\" id=3774>NotebookDocumentCellChange</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-433.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-435.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="NotebookDocumentCellChange"></a><span class="code-item" id=3774>NotebookDocumentCellChange</span>.

## <a name="NotebookDocumentCellChange"></a><span class="code-item" id=3774>NotebookDocumentCellChange</span>

<div class="comment"><p>Describes a change to a notebook cell.</p>
<p><em>See also</em>
<a href="#NotebookDocumentChangeEvent">NotebookDocumentChangeEvent</a></p>
</div>

#### Properties

<a name="NotebookDocumentCellChange.cell"></a><span class="ts" id=3775 data-target="#details-3775" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">cell</span><span>: </span><a class="type-ref" href="#NotebookCell">NotebookCell</a></span>
<div class="details collapse" id="details-3775">
<div class="comment"><p>The affected cell.</p>
</div>
</div>

<a name="NotebookDocumentCellChange.document"></a><span class="ts" id=3776 data-target="#details-3776" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a></span>
<div class="details collapse" id="details-3776">
<div class="comment"><p>The document of the cell or <code>undefined</code> when it did not change.</p>
<p><em>Note</em> that you should use the <a href="#workspace.onDidChangeTextDocument">onDidChangeTextDocument</a>-event
for detailed change information, like what edits have been performed.</p>
</div>
</div>

<a name="NotebookDocumentCellChange.executionSummary"></a><span class="ts" id=3782 data-target="#details-3782" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">executionSummary</span><span>: </span><a class="type-ref" href="#NotebookCellExecutionSummary">NotebookCellExecutionSummary</a></span>
<div class="details collapse" id="details-3782">
<div class="comment"><p>The new execution summary of the cell or <code>undefined</code> when it did not change.</p>
</div>
</div>

## <a name="NotebookDocumentCellChange"></a><span class="code-item" id=3774>NotebookDocumentCellChange</span> (cont. 1)

<a name="NotebookDocumentCellChange.metadata"></a><span class="ts" id=3777 data-target="#details-3777" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">metadata</span><span>: </span></span>
<div class="details collapse" id="details-3777">
<div class="comment"><p>The new metadata of the cell or <code>undefined</code> when it did not change.</p>
</div>
</div>

<a name="NotebookDocumentCellChange.outputs"></a><span class="ts" id=3781 data-target="#details-3781" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">outputs</span><span>: </span>readonly <a class="type-ref" href="#NotebookCellOutput">NotebookCellOutput</a>[]</span>
<div class="details collapse" id="details-3781">
<div class="comment"><p>The new outputs of the cell or <code>undefined</code> when they did not change.</p>
</div>
</div>
