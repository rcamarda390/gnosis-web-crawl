---
title: "VS Code API: <a name=\"FileSystem\"></a><span class=\"code-item\" id=2383>FileSystem</span> (cont. 5)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"FileSystem\"></a><span class=\"code-item\" id=2383>FileSystem</span> (cont. 5)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-306.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-308.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="FileSystem"></a><span class="code-item" id=2383>FileSystem</span> (cont. 5).

## <a name="FileSystem"></a><span class="code-item" id=2383>FileSystem</span> (cont. 5)

<a name="FileSystem.readDirectory"></a><span class="ts" id=2388 data-target="#details-2388" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">readDirectory</span><span>(</span><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;Array&lt;[<span class="type-intrinsic">string</span>, <a class="type-ref" href="#FileType">FileType</a>]&gt;&gt;</span>
<div class="details collapse" id="details-2388">
<div class="comment"><p>Retrieve all entries of a <a href="#FileType.Directory">directory</a>.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>The uri of the folder.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;Array&lt;[<span class="type-intrinsic">string</span>, <a class="type-ref" href="#FileType">FileType</a>]&gt;&gt;</td><td><div class="comment"><p>An array of name/type-tuples or a thenable that resolves to such.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="FileSystem"></a><span class="code-item" id=2383>FileSystem</span> (cont. 6)

<a name="FileSystem.readFile"></a><span class="ts" id=2394 data-target="#details-2394" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">readFile</span><span>(</span><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-ref-ts">Uint8Array</span>&lt;<span class="type-ref-ts">ArrayBufferLike</span>&gt;&gt;</span>
<div class="details collapse" id="details-2394">
<div class="comment"><p>Read the entire contents of a file.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>The uri of the file.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-ref-ts">Uint8Array</span>&lt;<span class="type-ref-ts">ArrayBufferLike</span>&gt;&gt;</td><td><div class="comment"><p>An array of bytes or a thenable that resolves to such.</p>
</div></td></tr>
</table>
</div>
</div>
