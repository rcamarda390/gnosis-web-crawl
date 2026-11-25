---
title: "VS Code API: <a name=\"TabInputTextDiff\"></a><span class=\"code-item\" id=4720>TabInputTextDiff</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TabInputTextDiff\"></a><span class=\"code-item\" id=4720>TabInputTextDiff</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-552.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-554.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TabInputTextDiff"></a><span class="code-item" id=4720>TabInputTextDiff</span>.

## <a name="TabInputTextDiff"></a><span class="code-item" id=4720>TabInputTextDiff</span>

<div class="comment"><p>The tab represents two text based resources
being rendered as a diff.</p>
</div>

#### Constructors

<a name="TabInputTextDiff.TabInputTextDiff"></a><span class="ts" id=4722 data-target="#details-4722" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">TabInputTextDiff</span><span>(</span><span class="ident">original</span><span>: </span><a class="type-ref" href="#Uri">Uri</a>, <span class="ident">modified</span><span>: </span><a class="type-ref" href="#Uri">Uri</a><span>)</span><span>: </span><a class="type-ref" href="#TabInputTextDiff">TabInputTextDiff</a></span>
<div class="details collapse" id="details-4722">
<div class="comment"><p>Constructs a new text diff tab input with the given URIs.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">original</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>The uri of the original text resource.</p>
</div></td></tr>
<tr><td><span class="ident">modified</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>The uri of the modified text resource.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#TabInputTextDiff">TabInputTextDiff</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

<a name="TabInputTextDiff.modified"></a><span class="ts" id=4726 data-target="#details-4726" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">modified</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></span>
<div class="details collapse" id="details-4726">
<div class="comment"><p>The uri of the modified text resource.</p>
</div>
</div>

## <a name="TabInputTextDiff"></a><span class="code-item" id=4720>TabInputTextDiff</span> (cont. 1)

<a name="TabInputTextDiff.original"></a><span class="ts" id=4725 data-target="#details-4725" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">original</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></span>
<div class="details collapse" id="details-4725">
<div class="comment"><p>The uri of the original text resource.</p>
</div>
</div>
