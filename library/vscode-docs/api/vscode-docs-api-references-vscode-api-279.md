---
title: "VS Code API: <a name=\"DocumentSymbol\"></a><span class=\"code-item\" id=851>DocumentSymbol</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"DocumentSymbol\"></a><span class=\"code-item\" id=851>DocumentSymbol</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-278.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-280.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="DocumentSymbol"></a><span class="code-item" id=851>DocumentSymbol</span> (cont. 1).

## <a name="DocumentSymbol"></a><span class="code-item" id=851>DocumentSymbol</span> (cont. 1)

<a name="DocumentSymbol.DocumentSymbol"></a><span class="ts" id=853 data-target="#details-853" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">DocumentSymbol</span><span>(</span><span class="ident">name</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">detail</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">kind</span><span>: </span><a class="type-ref" href="#SymbolKind">SymbolKind</a>, <span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a>, <span class="ident">selectionRange</span><span>: </span><a class="type-ref" href="#Range">Range</a><span>)</span><span>: </span><a class="type-ref" href="#DocumentSymbol">DocumentSymbol</a></span>
<div class="details collapse" id="details-853">
<div class="comment"><p>Creates a new document symbol.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">name</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The name of the symbol.</p>
</div></td></tr>
<tr><td><span class="ident">detail</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>Details for the symbol.</p>
</div></td></tr>
<tr><td><span class="ident">kind</span><span>: </span><a class="type-ref" href="#SymbolKind">SymbolKind</a></td><td><div class="comment"><p>The kind of the symbol.</p>
</div></td></tr>
<tr><td><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a></td><td><div class="comment"><p>The full range of the symbol.</p>
</div></td></tr>
<tr><td><span class="ident">selectionRange</span><span>: </span><a class="type-ref" href="#Range">Range</a></td><td><div class="comment"><p>The range that should be reveal.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>

## <a name="DocumentSymbol"></a><span class="code-item" id=851>DocumentSymbol</span> (cont. 2)

<tr><td><a class="type-ref" href="#DocumentSymbol">DocumentSymbol</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

<a name="DocumentSymbol.children"></a><span class="ts" id=865 data-target="#details-865" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">children</span><span>: </span><a class="type-ref" href="#DocumentSymbol">DocumentSymbol</a>[]</span>
<div class="details collapse" id="details-865">
<div class="comment"><p>Children of this symbol, e.g. properties of a class.</p>
</div>
</div>

<a name="DocumentSymbol.detail"></a><span class="ts" id=860 data-target="#details-860" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">detail</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-860">
<div class="comment"><p>More detail for this symbol, e.g. the signature of a function.</p>
</div>
</div>

<a name="DocumentSymbol.kind"></a><span class="ts" id=861 data-target="#details-861" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">kind</span><span>: </span><a class="type-ref" href="#SymbolKind">SymbolKind</a></span>
<div class="details collapse" id="details-861">
<div class="comment"><p>The kind of this symbol.</p>
</div>
</div>

<a name="DocumentSymbol.name"></a><span class="ts" id=859 data-target="#details-859" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">name</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-859">
<div class="comment"><p>The name of this symbol.</p>
</div>
</div>
