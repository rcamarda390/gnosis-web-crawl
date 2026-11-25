---
title: "VS Code API: <a name=\"SemanticTokensLegend\"></a><span class=\"code-item\" id=1088>SemanticTokensLegend</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"SemanticTokensLegend\"></a><span class=\"code-item\" id=1088>SemanticTokensLegend</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-513.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-515.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="SemanticTokensLegend"></a><span class="code-item" id=1088>SemanticTokensLegend</span>.

## <a name="SemanticTokensLegend"></a><span class="code-item" id=1088>SemanticTokensLegend</span>

<div class="comment"><p>A semantic tokens legend contains the needed information to decipher
the integer encoded representation of semantic tokens.</p>
</div>

#### Constructors

<a name="SemanticTokensLegend.SemanticTokensLegend"></a><span class="ts" id=1090 data-target="#details-1090" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">SemanticTokensLegend</span><span>(</span><span class="ident">tokenTypes</span><span>: </span><span class="type-intrinsic">string</span>[], <span class="ident">tokenModifiers</span><span>?</span><span>: </span><span class="type-intrinsic">string</span>[]<span>)</span><span>: </span><a class="type-ref" href="#SemanticTokensLegend">SemanticTokensLegend</a></span>
<div class="details collapse" id="details-1090">
<div class="comment"><p>Creates a semantic tokens legend.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">tokenTypes</span><span>: </span><span class="type-intrinsic">string</span>[]</td><td><div class="comment"><p>An array of token types.</p>
</div></td></tr>
<tr><td><span class="ident">tokenModifiers</span><span>?</span><span>: </span><span class="type-intrinsic">string</span>[]</td><td><div class="comment"><p>An array of token modifiers.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#SemanticTokensLegend">SemanticTokensLegend</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

<a name="SemanticTokensLegend.tokenModifiers"></a><span class="ts" id=1094 data-target="#details-1094" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">tokenModifiers</span><span>: </span><span class="type-intrinsic">string</span>[]</span>
<div class="details collapse" id="details-1094">
<div class="comment"><p>The possible token modifiers.</p>
</div>
</div>

## <a name="SemanticTokensLegend"></a><span class="code-item" id=1088>SemanticTokensLegend</span> (cont. 1)

<a name="SemanticTokensLegend.tokenTypes"></a><span class="ts" id=1093 data-target="#details-1093" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">tokenTypes</span><span>: </span><span class="type-intrinsic">string</span>[]</span>
<div class="details collapse" id="details-1093">
<div class="comment"><p>The possible token types.</p>
</div>
</div>
