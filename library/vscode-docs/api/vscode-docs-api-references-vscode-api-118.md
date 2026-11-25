---
title: "VS Code API: workspace (cont. 42)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: workspace (cont. 42)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-117.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-119.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: workspace (cont. 42).

## workspace (cont. 42)

<a name="workspace.openNotebookDocument"></a><span class="ts" id=3449 data-target="#details-3449" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">openNotebookDocument</span><span>(</span><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#NotebookDocument">NotebookDocument</a>&gt;</span>
<div class="details collapse" id="details-3449">
<div class="comment"><p>Open a notebook. Will return early if this notebook is already <a href="#workspace.notebookDocuments">loaded</a>. Otherwise
the notebook is loaded and the <a href="#workspace.onDidOpenNotebookDocument">onDidOpenNotebookDocument</a>-event fires.</p>
<p><em>Note</em> that the lifecycle of the returned notebook is owned by the editor and not by the extension. That means an
<a href="#workspace.onDidCloseNotebookDocument">onDidCloseNotebookDocument</a>-event can occur at any time after.</p>
<p><em>Note</em> that opening a notebook does not show a notebook editor. This function only returns a notebook document which
can be shown in a notebook editor but it can also be used for other things.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>The resource to open.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#NotebookDocument">NotebookDocument</a>&gt;</td><td><div class="comment"><p>A promise that resolves to a <a href="#NotebookDocument">notebook</a></p>
</div></td></tr>
</table>
</div>
</div>

## workspace (cont. 43)

<a name="workspace.openNotebookDocument"></a><span class="ts" id=3451 data-target="#details-3451" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">openNotebookDocument</span><span>(</span><span class="ident">notebookType</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">content</span><span>?</span><span>: </span><a class="type-ref" href="#NotebookData">NotebookData</a><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#NotebookDocument">NotebookDocument</a>&gt;</span>
<div class="details collapse" id="details-3451">
<div class="comment"><p>Open an untitled notebook. The editor will prompt the user for a file
path when the document is to be saved.</p>
<p><em>See also</em>
<a href="#workspace.openNotebookDocument">workspace.openNotebookDocument</a></p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">notebookType</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The notebook type that should be used.</p>
</div></td></tr>
<tr><td><span class="ident">content</span><span>?</span><span>: </span><a class="type-ref" href="#NotebookData">NotebookData</a></td><td><div class="comment"><p>The initial contents of the notebook.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#NotebookDocument">NotebookDocument</a>&gt;</td><td><div class="comment"><p>A promise that resolves to a <a href="#NotebookDocument">notebook</a>.</p>
</div></td></tr>
</table>
</div>
</div>
