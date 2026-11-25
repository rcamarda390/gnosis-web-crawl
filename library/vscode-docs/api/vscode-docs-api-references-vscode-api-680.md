---
title: "VS Code API: <a name=\"TypeHierarchyItem\"></a><span class=\"code-item\" id=1513>TypeHierarchyItem</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TypeHierarchyItem\"></a><span class=\"code-item\" id=1513>TypeHierarchyItem</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-679.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-681.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TypeHierarchyItem"></a><span class="code-item" id=1513>TypeHierarchyItem</span>.

## <a name="TypeHierarchyItem"></a><span class="code-item" id=1513>TypeHierarchyItem</span>

<div class="comment"><p>Represents an item of a type hierarchy, like a class or an interface.</p>
</div>

#### Constructors

<a name="TypeHierarchyItem.TypeHierarchyItem"></a><span class="ts" id=1515 data-target="#details-1515" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">TypeHierarchyItem</span><span>(</span><span class="ident">kind</span><span>: </span><a class="type-ref" href="#SymbolKind">SymbolKind</a>, <span class="ident">name</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">detail</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a>, <span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a>, <span class="ident">selectionRange</span><span>: </span><a class="type-ref" href="#Range">Range</a><span>)</span><span>: </span><a class="type-ref" href="#TypeHierarchyItem">TypeHierarchyItem</a></span>
<div class="details collapse" id="details-1515">
<div class="comment"><p>Creates a new type hierarchy item.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">kind</span><span>: </span><a class="type-ref" href="#SymbolKind">SymbolKind</a></td><td><div class="comment"><p>The kind of the item.</p>
</div></td></tr>
<tr><td><span class="ident">name</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The name of the item.</p>
</div></td></tr>
<tr><td><span class="ident">detail</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The details of the item.</p>
</div></td></tr>
<tr><td><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>The Uri of the item.</p>
</div></td></tr>

## <a name="TypeHierarchyItem"></a><span class="code-item" id=1513>TypeHierarchyItem</span> (cont. 1)

<tr><td><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a></td><td><div class="comment"><p>The whole range of the item.</p>
</div></td></tr>
<tr><td><span class="ident">selectionRange</span><span>: </span><a class="type-ref" href="#Range">Range</a></td><td><div class="comment"><p>The selection range of the item.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#TypeHierarchyItem">TypeHierarchyItem</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

<a name="TypeHierarchyItem.detail"></a><span class="ts" id=1525 data-target="#details-1525" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">detail</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-1525">
<div class="comment"><p>More detail for this item, e.g. the signature of a function.</p>
</div>
</div>

<a name="TypeHierarchyItem.kind"></a><span class="ts" id=1523 data-target="#details-1523" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">kind</span><span>: </span><a class="type-ref" href="#SymbolKind">SymbolKind</a></span>
<div class="details collapse" id="details-1523">
<div class="comment"><p>The kind of this item.</p>
</div>
</div>

<a name="TypeHierarchyItem.name"></a><span class="ts" id=1522 data-target="#details-1522" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">name</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-1522">
<div class="comment"><p>The name of this item.</p>
</div>
</div>
