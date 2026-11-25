---
title: "VS Code API: <a name=\"NotebookSerializer\"></a><span class=\"code-item\" id=3886>NotebookSerializer</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"NotebookSerializer\"></a><span class=\"code-item\" id=3886>NotebookSerializer</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-447.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-449.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="NotebookSerializer"></a><span class="code-item" id=3886>NotebookSerializer</span>.

## <a name="NotebookSerializer"></a><span class="code-item" id=3886>NotebookSerializer</span>

<div class="comment"><p>The notebook serializer enables the editor to open notebook files.</p>
<p>At its core the editor only knows a <a href="#NotebookData">notebook data structure</a> but not
how that data structure is written to a file, nor how it is read from a file. The
notebook serializer bridges this gap by deserializing bytes into notebook data and
vice versa.</p>
</div>

#### Methods

## <a name="NotebookSerializer"></a><span class="code-item" id=3886>NotebookSerializer</span> (cont. 1)

<a name="NotebookSerializer.deserializeNotebook"></a><span class="ts" id=3888 data-target="#details-3888" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">deserializeNotebook</span><span>(</span><span class="ident">content</span><span>: </span><span class="type-ref-ts">Uint8Array</span>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#NotebookData">NotebookData</a> &#124; <span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#NotebookData">NotebookData</a>&gt;</span>
<div class="details collapse" id="details-3888">
<div class="comment"><p>Deserialize contents of a notebook file into the notebook data structure.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">content</span><span>: </span><span class="type-ref-ts">Uint8Array</span></td><td><div class="comment"><p>Contents of a notebook file.</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#NotebookData">NotebookData</a> &#124; <span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#NotebookData">NotebookData</a>&gt;</td><td><div class="comment"><p>Notebook data or a thenable that resolves to such.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="NotebookSerializer"></a><span class="code-item" id=3886>NotebookSerializer</span> (cont. 2)

<a name="NotebookSerializer.serializeNotebook"></a><span class="ts" id=3892 data-target="#details-3892" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">serializeNotebook</span><span>(</span><span class="ident">data</span><span>: </span><a class="type-ref" href="#NotebookData">NotebookData</a>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><span class="type-ref-ts">Uint8Array</span>&lt;<span class="type-ref-ts">ArrayBufferLike</span>&gt; &#124; <span class="type-ref">Thenable</span>&lt;<span class="type-ref-ts">Uint8Array</span>&lt;<span class="type-ref-ts">ArrayBufferLike</span>&gt;&gt;</span>
<div class="details collapse" id="details-3892">
<div class="comment"><p>Serialize notebook data into file contents.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">data</span><span>: </span><a class="type-ref" href="#NotebookData">NotebookData</a></td><td><div class="comment"><p>A notebook data structure.</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref-ts">Uint8Array</span>&lt;<span class="type-ref-ts">ArrayBufferLike</span>&gt; &#124; <span class="type-ref">Thenable</span>&lt;<span class="type-ref-ts">Uint8Array</span>&lt;<span class="type-ref-ts">ArrayBufferLike</span>&gt;&gt;</td><td><div class="comment"><p>An array of bytes or a thenable that resolves to such.</p>
</div></td></tr>
</table>
</div>
</div>
