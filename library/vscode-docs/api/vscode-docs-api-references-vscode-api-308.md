---
title: "VS Code API: <a name=\"FileSystem\"></a><span class=\"code-item\" id=2383>FileSystem</span> (cont. 7)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"FileSystem\"></a><span class=\"code-item\" id=2383>FileSystem</span> (cont. 7)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-307.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-309.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="FileSystem"></a><span class="code-item" id=2383>FileSystem</span> (cont. 7).

## <a name="FileSystem"></a><span class="code-item" id=2383>FileSystem</span> (cont. 7)

<a name="FileSystem.rename"></a><span class="ts" id=2408 data-target="#details-2408" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">rename</span><span>(</span><span class="ident">source</span><span>: </span><a class="type-ref" href="#Uri">Uri</a>, <span class="ident">target</span><span>: </span><a class="type-ref" href="#Uri">Uri</a>, <span class="ident">options</span><span>?</span><span>: </span>{overwrite: <span class="type-intrinsic">boolean</span>}<span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-2408">
<div class="comment"><p>Rename a file or folder.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">source</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>The existing file.</p>
</div></td></tr>
<tr><td><span class="ident">target</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>The new location.</p>
</div></td></tr>
<tr><td><span class="ident">options</span><span>?</span><span>: </span>{overwrite: <span class="type-intrinsic">boolean</span>}</td><td><div class="comment"><p>Defines if existing files should be overwritten.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="FileSystem"></a><span class="code-item" id=2383>FileSystem</span> (cont. 8)

<a name="FileSystem.stat"></a><span class="ts" id=2385 data-target="#details-2385" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">stat</span><span>(</span><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#FileStat">FileStat</a>&gt;</span>
<div class="details collapse" id="details-2385">
<div class="comment"><p>Retrieve metadata about a file.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>The uri of the file to retrieve metadata about.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#FileStat">FileStat</a>&gt;</td><td><div class="comment"><p>The file metadata about the file.</p>
</div></td></tr>
</table>
</div>
</div>
