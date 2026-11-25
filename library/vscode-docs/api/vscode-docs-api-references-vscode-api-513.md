---
title: "VS Code API: <a name=\"SemanticTokensEdits\"></a><span class=\"code-item\" id=1120>SemanticTokensEdits</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"SemanticTokensEdits\"></a><span class=\"code-item\" id=1120>SemanticTokensEdits</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-512.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-514.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="SemanticTokensEdits"></a><span class="code-item" id=1120>SemanticTokensEdits</span>.

## <a name="SemanticTokensEdits"></a><span class="code-item" id=1120>SemanticTokensEdits</span>

<div class="comment"><p>Represents edits to semantic tokens.</p>
<p><em>See also</em>
<a href="#DocumentSemanticTokensProvider.provideDocumentSemanticTokensEdits">provideDocumentSemanticTokensEdits</a> for an explanation of the format.</p>
</div>

#### Constructors

<a name="SemanticTokensEdits.SemanticTokensEdits"></a><span class="ts" id=1122 data-target="#details-1122" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">SemanticTokensEdits</span><span>(</span><span class="ident">edits</span><span>: </span><a class="type-ref" href="#SemanticTokensEdit">SemanticTokensEdit</a>[], <span class="ident">resultId</span><span>?</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#SemanticTokensEdits">SemanticTokensEdits</a></span>
<div class="details collapse" id="details-1122">
<div class="comment"><p>Create new semantic tokens edits.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">edits</span><span>: </span><a class="type-ref" href="#SemanticTokensEdit">SemanticTokensEdit</a>[]</td><td><div class="comment"><p>An array of semantic token edits</p>
</div></td></tr>
<tr><td><span class="ident">resultId</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>Result identifier.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#SemanticTokensEdits">SemanticTokensEdits</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

## <a name="SemanticTokensEdits"></a><span class="code-item" id=1120>SemanticTokensEdits</span> (cont. 1)

<a name="SemanticTokensEdits.edits"></a><span class="ts" id=1126 data-target="#details-1126" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">edits</span><span>: </span><a class="type-ref" href="#SemanticTokensEdit">SemanticTokensEdit</a>[]</span>
<div class="details collapse" id="details-1126">
<div class="comment"><p>The edits to the tokens data.
All edits refer to the initial data state.</p>
</div>
</div>

<a name="SemanticTokensEdits.resultId"></a><span class="ts" id=1125 data-target="#details-1125" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">resultId</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-1125">
<div class="comment"><p>The result id of the tokens.</p>
<p>This is the id that will be passed to <code>DocumentSemanticTokensProvider.provideDocumentSemanticTokensEdits</code> (if implemented).</p>
</div>
</div>
