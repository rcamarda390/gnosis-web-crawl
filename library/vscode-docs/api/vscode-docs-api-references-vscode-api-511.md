---
title: "VS Code API: <a name=\"SemanticTokensBuilder\"></a><span class=\"code-item\" id=1095>SemanticTokensBuilder</span> (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"SemanticTokensBuilder\"></a><span class=\"code-item\" id=1095>SemanticTokensBuilder</span> (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-510.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-512.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="SemanticTokensBuilder"></a><span class="code-item" id=1095>SemanticTokensBuilder</span> (cont. 2).

## <a name="SemanticTokensBuilder"></a><span class="code-item" id=1095>SemanticTokensBuilder</span> (cont. 2)

<a name="SemanticTokensBuilder.push"></a><span class="ts" id=1100 data-target="#details-1100" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">push</span><span>(</span><span class="ident">line</span><span>: </span><span class="type-intrinsic">number</span>, <span class="ident">char</span><span>: </span><span class="type-intrinsic">number</span>, <span class="ident">length</span><span>: </span><span class="type-intrinsic">number</span>, <span class="ident">tokenType</span><span>: </span><span class="type-intrinsic">number</span>, <span class="ident">tokenModifiers</span><span>?</span><span>: </span><span class="type-intrinsic">number</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-1100">
<div class="comment"><p>Add another token.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">line</span><span>: </span><span class="type-intrinsic">number</span></td><td><div class="comment"><p>The token start line number (absolute value).</p>
</div></td></tr>
<tr><td><span class="ident">char</span><span>: </span><span class="type-intrinsic">number</span></td><td><div class="comment"><p>The token start character (absolute value).</p>
</div></td></tr>
<tr><td><span class="ident">length</span><span>: </span><span class="type-intrinsic">number</span></td><td><div class="comment"><p>The token length in characters.</p>
</div></td></tr>
<tr><td><span class="ident">tokenType</span><span>: </span><span class="type-intrinsic">number</span></td><td><div class="comment"><p>The encoded token type.</p>
</div></td></tr>
<tr><td><span class="ident">tokenModifiers</span><span>?</span><span>: </span><span class="type-intrinsic">number</span></td><td><div class="comment"><p>The encoded token modifiers.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>

## <a name="SemanticTokensBuilder"></a><span class="code-item" id=1095>SemanticTokensBuilder</span> (cont. 3)

<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

<a name="SemanticTokensBuilder.push"></a><span class="ts" id=1106 data-target="#details-1106" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">push</span><span>(</span><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a>, <span class="ident">tokenType</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">tokenModifiers</span><span>?</span><span>: </span>readonly <span class="type-intrinsic">string</span>[]<span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-1106">
<div class="comment"><p>Add another token. Use only when providing a legend.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a></td><td><div class="comment"><p>The range of the token. Must be single-line.</p>
</div></td></tr>
<tr><td><span class="ident">tokenType</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The token type.</p>
</div></td></tr>
<tr><td><span class="ident">tokenModifiers</span><span>?</span><span>: </span>readonly <span class="type-intrinsic">string</span>[]</td><td><div class="comment"><p>The token modifiers.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
