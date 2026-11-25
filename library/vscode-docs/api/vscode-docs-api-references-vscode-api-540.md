---
title: "VS Code API: <a name=\"SymbolInformation\"></a><span class=\"code-item\" id=833>SymbolInformation</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"SymbolInformation\"></a><span class=\"code-item\" id=833>SymbolInformation</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-539.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-541.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="SymbolInformation"></a><span class="code-item" id=833>SymbolInformation</span> (cont. 1).

## <a name="SymbolInformation"></a><span class="code-item" id=833>SymbolInformation</span> (cont. 1)

<a name="SymbolInformation.SymbolInformation"></a><span class="ts" id=835 data-target="#details-835" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">SymbolInformation</span><span>(</span><span class="ident">name</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">kind</span><span>: </span><a class="type-ref" href="#SymbolKind">SymbolKind</a>, <span class="ident">containerName</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">location</span><span>: </span><a class="type-ref" href="#Location">Location</a><span>)</span><span>: </span><a class="type-ref" href="#SymbolInformation">SymbolInformation</a></span>
<div class="details collapse" id="details-835">
<div class="comment"><p>Creates a new symbol information object.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">name</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The name of the symbol.</p>
</div></td></tr>
<tr><td><span class="ident">kind</span><span>: </span><a class="type-ref" href="#SymbolKind">SymbolKind</a></td><td><div class="comment"><p>The kind of the symbol.</p>
</div></td></tr>
<tr><td><span class="ident">containerName</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The name of the symbol containing the symbol.</p>
</div></td></tr>
<tr><td><span class="ident">location</span><span>: </span><a class="type-ref" href="#Location">Location</a></td><td><div class="comment"><p>The location of the symbol.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#SymbolInformation">SymbolInformation</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="SymbolInformation"></a><span class="code-item" id=833>SymbolInformation</span> (cont. 2)

<a name="SymbolInformation.SymbolInformation"></a><span class="ts" id=840 data-target="#details-840" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">SymbolInformation</span><span>(</span><span class="ident">name</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">kind</span><span>: </span><a class="type-ref" href="#SymbolKind">SymbolKind</a>, <span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a>, <span class="ident">uri</span><span>?</span><span>: </span><a class="type-ref" href="#Uri">Uri</a>, <span class="ident">containerName</span><span>?</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#SymbolInformation">SymbolInformation</a></span>
<div class="details collapse" id="details-840">
<div class="comment"><p>Creates a new symbol information object.</p>
<ul>
<li><em>deprecated</em> - Please use the constructor taking a <a href="#Location">Location</a> object.</li>
</ul>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">name</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The name of the symbol.</p>
</div></td></tr>
<tr><td><span class="ident">kind</span><span>: </span><a class="type-ref" href="#SymbolKind">SymbolKind</a></td><td><div class="comment"><p>The kind of the symbol.</p>
</div></td></tr>
<tr><td><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a></td><td><div class="comment"><p>The range of the location of the symbol.</p>
</div></td></tr>
<tr><td><span class="ident">uri</span><span>?</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>The resource of the location of symbol, defaults to the current document.</p>
</div></td></tr>
