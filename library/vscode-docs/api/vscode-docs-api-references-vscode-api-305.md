---
title: "VS Code API: <a name=\"FileSystem\"></a><span class=\"code-item\" id=2383>FileSystem</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"FileSystem\"></a><span class=\"code-item\" id=2383>FileSystem</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-304.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-306.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="FileSystem"></a><span class="code-item" id=2383>FileSystem</span> (cont. 1).

## <a name="FileSystem"></a><span class="code-item" id=2383>FileSystem</span> (cont. 1)

<a name="FileSystem.copy"></a><span class="ts" id=2415 data-target="#details-2415" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">copy</span><span>(</span><span class="ident">source</span><span>: </span><a class="type-ref" href="#Uri">Uri</a>, <span class="ident">target</span><span>: </span><a class="type-ref" href="#Uri">Uri</a>, <span class="ident">options</span><span>?</span><span>: </span>{overwrite: <span class="type-intrinsic">boolean</span>}<span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-2415">
<div class="comment"><p>Copy files or folders.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">source</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>The existing file.</p>
</div></td></tr>
<tr><td><span class="ident">target</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>The destination location.</p>
</div></td></tr>
<tr><td><span class="ident">options</span><span>?</span><span>: </span>{overwrite: <span class="type-intrinsic">boolean</span>}</td><td><div class="comment"><p>Defines if existing files should be overwritten.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="FileSystem"></a><span class="code-item" id=2383>FileSystem</span> (cont. 2)

<a name="FileSystem.createDirectory"></a><span class="ts" id=2391 data-target="#details-2391" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">createDirectory</span><span>(</span><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-2391">
<div class="comment"><p>Create a new directory (Note, that new files are created via <code>write</code>-calls).</p>
<p><em>Note</em> that missing directories are created automatically, e.g this call has
<code>mkdirp</code> semantics.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>The uri of the new folder.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
