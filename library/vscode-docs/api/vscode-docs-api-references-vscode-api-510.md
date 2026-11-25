---
title: "VS Code API: <a name=\"SemanticTokensBuilder\"></a><span class=\"code-item\" id=1095>SemanticTokensBuilder</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"SemanticTokensBuilder\"></a><span class=\"code-item\" id=1095>SemanticTokensBuilder</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-509.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-511.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="SemanticTokensBuilder"></a><span class="code-item" id=1095>SemanticTokensBuilder</span>.

## <a name="SemanticTokensBuilder"></a><span class="code-item" id=1095>SemanticTokensBuilder</span>

<div class="comment"><p>A semantic tokens builder can help with creating a <code>SemanticTokens</code> instance
which contains delta encoded semantic tokens.</p>
</div>

#### Constructors

<a name="SemanticTokensBuilder.SemanticTokensBuilder"></a><span class="ts" id=1097 data-target="#details-1097" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">SemanticTokensBuilder</span><span>(</span><span class="ident">legend</span><span>?</span><span>: </span><a class="type-ref" href="#SemanticTokensLegend">SemanticTokensLegend</a><span>)</span><span>: </span><a class="type-ref" href="#SemanticTokensBuilder">SemanticTokensBuilder</a></span>
<div class="details collapse" id="details-1097">
<div class="comment"><p>Creates a semantic tokens builder.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">legend</span><span>?</span><span>: </span><a class="type-ref" href="#SemanticTokensLegend">SemanticTokensLegend</a></td><td><div class="comment"><p>A semantic tokens legend.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#SemanticTokensBuilder">SemanticTokensBuilder</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Methods

## <a name="SemanticTokensBuilder"></a><span class="code-item" id=1095>SemanticTokensBuilder</span> (cont. 1)

<a name="SemanticTokensBuilder.build"></a><span class="ts" id=1111 data-target="#details-1111" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">build</span><span>(</span><span class="ident">resultId</span><span>?</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#SemanticTokens">SemanticTokens</a></span>
<div class="details collapse" id="details-1111">
<div class="comment"><p>Finish and create a <code>SemanticTokens</code> instance.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">resultId</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"></div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#SemanticTokens">SemanticTokens</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
