---
title: "VS Code API: <a name=\"CallHierarchyItem\"></a><span class=\"code-item\" id=1469>CallHierarchyItem</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"CallHierarchyItem\"></a><span class=\"code-item\" id=1469>CallHierarchyItem</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-139.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-141.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="CallHierarchyItem"></a><span class="code-item" id=1469>CallHierarchyItem</span> (cont. 1).

## <a name="CallHierarchyItem"></a><span class="code-item" id=1469>CallHierarchyItem</span> (cont. 1)

<a name="CallHierarchyItem.CallHierarchyItem"></a><span class="ts" id=1471 data-target="#details-1471" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">CallHierarchyItem</span><span>(</span><span class="ident">kind</span><span>: </span><a class="type-ref" href="#SymbolKind">SymbolKind</a>, <span class="ident">name</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">detail</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a>, <span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a>, <span class="ident">selectionRange</span><span>: </span><a class="type-ref" href="#Range">Range</a><span>)</span><span>: </span><a class="type-ref" href="#CallHierarchyItem">CallHierarchyItem</a></span>
<div class="details collapse" id="details-1471">
<div class="comment"><p>Creates a new call hierarchy item.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">kind</span><span>: </span><a class="type-ref" href="#SymbolKind">SymbolKind</a></td><td><div class="comment"></div></td></tr>
<tr><td><span class="ident">name</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"></div></td></tr>
<tr><td><span class="ident">detail</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"></div></td></tr>
<tr><td><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"></div></td></tr>
<tr><td><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a></td><td><div class="comment"></div></td></tr>

## <a name="CallHierarchyItem"></a><span class="code-item" id=1469>CallHierarchyItem</span> (cont. 2)

<tr><td><span class="ident">selectionRange</span><span>: </span><a class="type-ref" href="#Range">Range</a></td><td><div class="comment"></div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#CallHierarchyItem">CallHierarchyItem</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

<a name="CallHierarchyItem.detail"></a><span class="ts" id=1481 data-target="#details-1481" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">detail</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-1481">
<div class="comment"><p>More detail for this item, e.g. the signature of a function.</p>
</div>
</div>

<a name="CallHierarchyItem.kind"></a><span class="ts" id=1479 data-target="#details-1479" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">kind</span><span>: </span><a class="type-ref" href="#SymbolKind">SymbolKind</a></span>
<div class="details collapse" id="details-1479">
<div class="comment"><p>The kind of this item.</p>
</div>
</div>

<a name="CallHierarchyItem.name"></a><span class="ts" id=1478 data-target="#details-1478" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">name</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-1478">
<div class="comment"><p>The name of this item.</p>
</div>
</div>
