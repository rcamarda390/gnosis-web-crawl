---
title: "VS Code API: <a name=\"SemanticTokensEdit\"></a><span class=\"code-item\" id=1127>SemanticTokensEdit</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"SemanticTokensEdit\"></a><span class=\"code-item\" id=1127>SemanticTokensEdit</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-511.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-513.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="SemanticTokensEdit"></a><span class="code-item" id=1127>SemanticTokensEdit</span>.

## <a name="SemanticTokensEdit"></a><span class="code-item" id=1127>SemanticTokensEdit</span>

<div class="comment"><p>Represents an edit to semantic tokens.</p>
<p><em>See also</em>
<a href="#DocumentSemanticTokensProvider.provideDocumentSemanticTokensEdits">provideDocumentSemanticTokensEdits</a> for an explanation of the format.</p>
</div>

#### Constructors

<a name="SemanticTokensEdit.SemanticTokensEdit"></a><span class="ts" id=1129 data-target="#details-1129" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">SemanticTokensEdit</span><span>(</span><span class="ident">start</span><span>: </span><span class="type-intrinsic">number</span>, <span class="ident">deleteCount</span><span>: </span><span class="type-intrinsic">number</span>, <span class="ident">data</span><span>?</span><span>: </span><span class="type-ref-ts">Uint32Array</span><span>)</span><span>: </span><a class="type-ref" href="#SemanticTokensEdit">SemanticTokensEdit</a></span>
<div class="details collapse" id="details-1129">
<div class="comment"><p>Create a semantic token edit.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">start</span><span>: </span><span class="type-intrinsic">number</span></td><td><div class="comment"><p>Start offset</p>
</div></td></tr>
<tr><td><span class="ident">deleteCount</span><span>: </span><span class="type-intrinsic">number</span></td><td><div class="comment"><p>Number of elements to remove.</p>
</div></td></tr>
<tr><td><span class="ident">data</span><span>?</span><span>: </span><span class="type-ref-ts">Uint32Array</span></td><td><div class="comment"><p>Elements to insert</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#SemanticTokensEdit">SemanticTokensEdit</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

## <a name="SemanticTokensEdit"></a><span class="code-item" id=1127>SemanticTokensEdit</span> (cont. 1)

<a name="SemanticTokensEdit.data"></a><span class="ts" id=1135 data-target="#details-1135" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">data</span><span>: </span><span class="type-ref-ts">Uint32Array</span>&lt;<span class="type-ref-ts">ArrayBufferLike</span>&gt;</span>
<div class="details collapse" id="details-1135">
<div class="comment"><p>The elements to insert.</p>
</div>
</div>

<a name="SemanticTokensEdit.deleteCount"></a><span class="ts" id=1134 data-target="#details-1134" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">deleteCount</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-1134">
<div class="comment"><p>The count of elements to remove.</p>
</div>
</div>

<a name="SemanticTokensEdit.start"></a><span class="ts" id=1133 data-target="#details-1133" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">start</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-1133">
<div class="comment"><p>The start offset of the edit.</p>
</div>
</div>
