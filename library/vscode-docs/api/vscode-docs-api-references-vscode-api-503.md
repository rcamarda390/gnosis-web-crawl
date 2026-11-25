---
title: "VS Code API: <a name=\"Selection\"></a><span class=\"code-item\" id=130>Selection</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"Selection\"></a><span class=\"code-item\" id=130>Selection</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-502.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-504.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="Selection"></a><span class="code-item" id=130>Selection</span>.

## <a name="Selection"></a><span class="code-item" id=130>Selection</span>

<div class="comment"><p>Represents a text selection in an editor.</p>
</div>

#### Constructors

<a name="Selection.Selection"></a><span class="ts" id=132 data-target="#details-132" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Selection</span><span>(</span><span class="ident">anchor</span><span>: </span><a class="type-ref" href="#Position">Position</a>, <span class="ident">active</span><span>: </span><a class="type-ref" href="#Position">Position</a><span>)</span><span>: </span><a class="type-ref" href="#Selection">Selection</a></span>
<div class="details collapse" id="details-132">
<div class="comment"><p>Create a selection from two positions.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">anchor</span><span>: </span><a class="type-ref" href="#Position">Position</a></td><td><div class="comment"><p>A position.</p>
</div></td></tr>
<tr><td><span class="ident">active</span><span>: </span><a class="type-ref" href="#Position">Position</a></td><td><div class="comment"><p>A position.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Selection">Selection</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="Selection"></a><span class="code-item" id=130>Selection</span> (cont. 1)

<a name="Selection.Selection"></a><span class="ts" id=135 data-target="#details-135" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Selection</span><span>(</span><span class="ident">anchorLine</span><span>: </span><span class="type-intrinsic">number</span>, <span class="ident">anchorCharacter</span><span>: </span><span class="type-intrinsic">number</span>, <span class="ident">activeLine</span><span>: </span><span class="type-intrinsic">number</span>, <span class="ident">activeCharacter</span><span>: </span><span class="type-intrinsic">number</span><span>)</span><span>: </span><a class="type-ref" href="#Selection">Selection</a></span>
<div class="details collapse" id="details-135">
<div class="comment"><p>Create a selection from four coordinates.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">anchorLine</span><span>: </span><span class="type-intrinsic">number</span></td><td><div class="comment"><p>A zero-based line value.</p>
</div></td></tr>
<tr><td><span class="ident">anchorCharacter</span><span>: </span><span class="type-intrinsic">number</span></td><td><div class="comment"><p>A zero-based character value.</p>
</div></td></tr>
<tr><td><span class="ident">activeLine</span><span>: </span><span class="type-intrinsic">number</span></td><td><div class="comment"><p>A zero-based line value.</p>
</div></td></tr>
<tr><td><span class="ident">activeCharacter</span><span>: </span><span class="type-intrinsic">number</span></td><td><div class="comment"><p>A zero-based character value.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Selection">Selection</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties
