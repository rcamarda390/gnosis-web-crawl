---
title: "VS Code API: window (cont. 46)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: window (cont. 46)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-88.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-90.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: window (cont. 46).

## window (cont. 46)

<a name="window.showNotebookDocument"></a><span class="ts" id=2658 data-target="#details-2658" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">showNotebookDocument</span><span>(</span><span class="ident">document</span><span>: </span><a class="type-ref" href="#NotebookDocument">NotebookDocument</a>, <span class="ident">options</span><span>?</span><span>: </span><a class="type-ref" href="#NotebookDocumentShowOptions">NotebookDocumentShowOptions</a><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#NotebookEditor">NotebookEditor</a>&gt;</span>
<div class="details collapse" id="details-2658">
<div class="comment"><p>Show the given <a href="#NotebookDocument">NotebookDocument</a> in a <a href="#NotebookEditor">notebook editor</a>.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">document</span><span>: </span><a class="type-ref" href="#NotebookDocument">NotebookDocument</a></td><td><div class="comment"><p>A text document to be shown.</p>
</div></td></tr>
<tr><td><span class="ident">options</span><span>?</span><span>: </span><a class="type-ref" href="#NotebookDocumentShowOptions">NotebookDocumentShowOptions</a></td><td><div class="comment"><p><a href="#NotebookDocumentShowOptions">Editor options</a> to configure the behavior of showing the <a href="#NotebookEditor">notebook editor</a>.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#NotebookEditor">NotebookEditor</a>&gt;</td><td><div class="comment"><p>A promise that resolves to an <a href="#NotebookEditor">notebook editor</a>.</p>
</div></td></tr>
</table>
</div>
</div>

## window (cont. 47)

<a name="window.showOpenDialog"></a><span class="ts" id=2748 data-target="#details-2748" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">showOpenDialog</span><span>(</span><span class="ident">options</span><span>?</span><span>: </span><a class="type-ref" href="#OpenDialogOptions">OpenDialogOptions</a><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#Uri">Uri</a>[]&gt;</span>
<div class="details collapse" id="details-2748">
<div class="comment"><p>Shows a file open dialog to the user which allows to select a file
for opening-purposes.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">options</span><span>?</span><span>: </span><a class="type-ref" href="#OpenDialogOptions">OpenDialogOptions</a></td><td><div class="comment"><p>Options that control the dialog.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#Uri">Uri</a>[]&gt;</td><td><div class="comment"><p>A promise that resolves to the selected resources or <code>undefined</code>.</p>
</div></td></tr>
</table>
</div>
</div>
