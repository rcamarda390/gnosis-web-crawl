---
title: "VS Code API: <a name=\"DeclarationCoverage\"></a><span class=\"code-item\" id=4705>DeclarationCoverage</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"DeclarationCoverage\"></a><span class=\"code-item\" id=4705>DeclarationCoverage</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-234.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-236.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="DeclarationCoverage"></a><span class="code-item" id=4705>DeclarationCoverage</span> (cont. 1).

## <a name="DeclarationCoverage"></a><span class="code-item" id=4705>DeclarationCoverage</span> (cont. 1)

<a name="DeclarationCoverage.DeclarationCoverage"></a><span class="ts" id=4707 data-target="#details-4707" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">DeclarationCoverage</span><span>(</span><span class="ident">name</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">executed</span><span>: </span><span class="type-intrinsic">number</span> &#124; <span class="type-intrinsic">boolean</span>, <span class="ident">location</span><span>: </span><a class="type-ref" href="#Range">Range</a> &#124; <a class="type-ref" href="#Position">Position</a><span>)</span><span>: </span><a class="type-ref" href="#DeclarationCoverage">DeclarationCoverage</a></span>
<div class="details collapse" id="details-4707">
<div class="comment"></div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">name</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"></div></td></tr>
<tr><td><span class="ident">executed</span><span>: </span><span class="type-intrinsic">number</span> &#124; <span class="type-intrinsic">boolean</span></td><td><div class="comment"><p>The number of times this declaration was executed, or a
boolean indicating  whether it was executed if the exact count is
unknown. If zero or false, the declaration will be marked as un-covered.</p>
</div></td></tr>
<tr><td><span class="ident">location</span><span>: </span><a class="type-ref" href="#Range">Range</a> &#124; <a class="type-ref" href="#Position">Position</a></td><td><div class="comment"><p>The declaration position.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#DeclarationCoverage">DeclarationCoverage</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

## <a name="DeclarationCoverage"></a><span class="code-item" id=4705>DeclarationCoverage</span> (cont. 2)

<a name="DeclarationCoverage.executed"></a><span class="ts" id=4712 data-target="#details-4712" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">executed</span><span>: </span><span class="type-intrinsic">number</span> &#124; <span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-4712">
<div class="comment"><p>The number of times this declaration was executed, or a boolean
indicating whether it was executed if the exact count is unknown. If
zero or false, the declaration will be marked as un-covered.</p>
</div>
</div>

<a name="DeclarationCoverage.location"></a><span class="ts" id=4713 data-target="#details-4713" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">location</span><span>: </span><a class="type-ref" href="#Range">Range</a> &#124; <a class="type-ref" href="#Position">Position</a></span>
<div class="details collapse" id="details-4713">
<div class="comment"><p>Declaration location.</p>
</div>
</div>

<a name="DeclarationCoverage.name"></a><span class="ts" id=4711 data-target="#details-4711" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">name</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4711">
<div class="comment"><p>Name of the declaration.</p>
</div>
</div>

## <a name="DeclarationProvider"></a><span class="code-item" id=694>DeclarationProvider</span>

<div class="comment"><p>The declaration provider interface defines the contract between extensions and
the go to declaration feature.</p>
</div>

#### Methods
