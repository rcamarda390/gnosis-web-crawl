---
title: "VS Code API: <a name=\"SemanticTokens\"></a><span class=\"code-item\" id=1113>SemanticTokens</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"SemanticTokens\"></a><span class=\"code-item\" id=1113>SemanticTokens</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-508.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-510.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="SemanticTokens"></a><span class="code-item" id=1113>SemanticTokens</span>.

## <a name="SemanticTokens"></a><span class="code-item" id=1113>SemanticTokens</span>

<div class="comment"><p>Represents semantic tokens, either in a range or in an entire document.</p>
<p><em>See also</em></p>
<ul>
<li><a href="#DocumentSemanticTokensProvider.provideDocumentSemanticTokens">provideDocumentSemanticTokens</a> for an explanation of the format.</li>
<li><a href="#SemanticTokensBuilder">SemanticTokensBuilder</a> for a helper to create an instance.</li>
</ul>
</div>

#### Constructors

<a name="SemanticTokens.SemanticTokens"></a><span class="ts" id=1115 data-target="#details-1115" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">SemanticTokens</span><span>(</span><span class="ident">data</span><span>: </span><span class="type-ref-ts">Uint32Array</span>, <span class="ident">resultId</span><span>?</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#SemanticTokens">SemanticTokens</a></span>
<div class="details collapse" id="details-1115">
<div class="comment"><p>Create new semantic tokens.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">data</span><span>: </span><span class="type-ref-ts">Uint32Array</span></td><td><div class="comment"><p>Token data.</p>
</div></td></tr>
<tr><td><span class="ident">resultId</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>Result identifier.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#SemanticTokens">SemanticTokens</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

## <a name="SemanticTokens"></a><span class="code-item" id=1113>SemanticTokens</span> (cont. 1)

<a name="SemanticTokens.data"></a><span class="ts" id=1119 data-target="#details-1119" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">data</span><span>: </span><span class="type-ref-ts">Uint32Array</span></span>
<div class="details collapse" id="details-1119">
<div class="comment"><p>The actual tokens data.</p>
<p><em>See also</em>
<a href="#DocumentSemanticTokensProvider.provideDocumentSemanticTokens">provideDocumentSemanticTokens</a> for an explanation of the format.</p>
</div>
</div>

<a name="SemanticTokens.resultId"></a><span class="ts" id=1118 data-target="#details-1118" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">resultId</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-1118">
<div class="comment"><p>The result id of the tokens.</p>
<p>This is the id that will be passed to <code>DocumentSemanticTokensProvider.provideDocumentSemanticTokensEdits</code> (if implemented).</p>
</div>
</div>
