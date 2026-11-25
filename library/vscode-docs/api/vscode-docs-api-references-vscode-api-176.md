---
title: "VS Code API: <a name=\"ColorInformation\"></a><span class=\"code-item\" id=1372>ColorInformation</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"ColorInformation\"></a><span class=\"code-item\" id=1372>ColorInformation</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-175.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-177.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="ColorInformation"></a><span class="code-item" id=1372>ColorInformation</span>.

## <a name="ColorInformation"></a><span class="code-item" id=1372>ColorInformation</span>

<div class="comment"><p>Represents a color range from a document.</p>
</div>

#### Constructors

<a name="ColorInformation.ColorInformation"></a><span class="ts" id=1374 data-target="#details-1374" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">ColorInformation</span><span>(</span><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a>, <span class="ident">color</span><span>: </span><a class="type-ref" href="#Color">Color</a><span>)</span><span>: </span><a class="type-ref" href="#ColorInformation">ColorInformation</a></span>
<div class="details collapse" id="details-1374">
<div class="comment"><p>Creates a new color range.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a></td><td><div class="comment"><p>The range the color appears in. Must not be empty.</p>
</div></td></tr>
<tr><td><span class="ident">color</span><span>: </span><a class="type-ref" href="#Color">Color</a></td><td><div class="comment"><p>The value of the color.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ColorInformation">ColorInformation</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

<a name="ColorInformation.color"></a><span class="ts" id=1378 data-target="#details-1378" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">color</span><span>: </span><a class="type-ref" href="#Color">Color</a></span>
<div class="details collapse" id="details-1378">
<div class="comment"><p>The actual color value for this color range.</p>
</div>
</div>

## <a name="ColorInformation"></a><span class="code-item" id=1372>ColorInformation</span> (cont. 1)

<a name="ColorInformation.range"></a><span class="ts" id=1377 data-target="#details-1377" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a></span>
<div class="details collapse" id="details-1377">
<div class="comment"><p>The range in the document where this color appears.</p>
</div>
</div>

## <a name="ColorPresentation"></a><span class="code-item" id=1379>ColorPresentation</span>

<div class="comment"><p>A color presentation object describes how a <a href="#Color">Color</a> should be represented as text and what
edits are required to refer to it from source code.</p>
<p>For some languages one color can have multiple presentations, e.g. css can represent the color red with
the constant <code>Red</code>, the hex-value <code>#ff0000</code>, or in rgba and hsla forms. In csharp other representations
apply, e.g. <code>System.Drawing.Color.Red</code>.</p>
</div>

#### Constructors

<a name="ColorPresentation.ColorPresentation"></a><span class="ts" id=1381 data-target="#details-1381" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">ColorPresentation</span><span>(</span><span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#ColorPresentation">ColorPresentation</a></span>
<div class="details collapse" id="details-1381">
<div class="comment"><p>Creates a new color presentation.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The label of this color presentation.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ColorPresentation">ColorPresentation</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties
