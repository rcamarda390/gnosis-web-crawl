---
title: "VS Code API: workspace (cont. 50)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: workspace (cont. 50)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-121.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-123.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: workspace (cont. 50).

## workspace (cont. 50)

<a name="workspace.registerNotebookSerializer"></a><span class="ts" id=3455 data-target="#details-3455" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">registerNotebookSerializer</span><span>(</span><span class="ident">notebookType</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">serializer</span><span>: </span><a class="type-ref" href="#NotebookSerializer">NotebookSerializer</a>, <span class="ident">options</span><span>?</span><span>: </span><a class="type-ref" href="#NotebookDocumentContentOptions">NotebookDocumentContentOptions</a><span>)</span><span>: </span><a class="type-ref" href="#Disposable">Disposable</a></span>
<div class="details collapse" id="details-3455">
<div class="comment"><p>Register a <a href="#NotebookSerializer">notebook serializer</a>.</p>
<p>A notebook serializer must be contributed through the <code>notebooks</code> extension point. When opening a notebook file, the editor will send
the <code>onNotebook:&lt;notebookType&gt;</code> activation event, and extensions must register their serializer in return.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">notebookType</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>A notebook.</p>
</div></td></tr>
<tr><td><span class="ident">serializer</span><span>: </span><a class="type-ref" href="#NotebookSerializer">NotebookSerializer</a></td><td><div class="comment"><p>A notebook serializer.</p>
</div></td></tr>
<tr><td><span class="ident">options</span><span>?</span><span>: </span><a class="type-ref" href="#NotebookDocumentContentOptions">NotebookDocumentContentOptions</a></td><td><div class="comment"><p>Optional context options that define what parts of a notebook should be persisted</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>

## workspace (cont. 51)

<tr><td><a class="type-ref" href="#Disposable">Disposable</a></td><td><div class="comment"><p>A <a href="#Disposable">Disposable</a> that unregisters this serializer when being disposed.</p>
</div></td></tr>
</table>
</div>
</div>

<a name="workspace.registerTaskProvider"></a><span class="ts" id=3464 data-target="#details-3464" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">registerTaskProvider</span><span>(</span><span class="ident">type</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">provider</span><span>: </span><a class="type-ref" href="#TaskProvider&amp;lt;T&amp;gt;">TaskProvider</a><span>)</span><span>: </span><a class="type-ref" href="#Disposable">Disposable</a></span>
<div class="details collapse" id="details-3464">
<div class="comment"><p>Register a task provider.</p>
<ul>
<li><em>deprecated</em> - Use the corresponding function on the <code>tasks</code> namespace instead</li>
</ul>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">type</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The task kind type this provider is registered for.</p>
</div></td></tr>
<tr><td><span class="ident">provider</span><span>: </span><a class="type-ref" href="#TaskProvider&amp;lt;T&amp;gt;">TaskProvider</a></td><td><div class="comment"><p>A task provider.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Disposable">Disposable</a></td><td><div class="comment"><p>A <a href="#Disposable">Disposable</a> that unregisters this provider when being disposed.</p>
</div></td></tr>
</table>
</div>
</div>
