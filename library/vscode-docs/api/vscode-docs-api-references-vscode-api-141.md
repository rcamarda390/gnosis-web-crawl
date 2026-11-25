---
title: "VS Code API: <a name=\"CallHierarchyItem\"></a><span class=\"code-item\" id=1469>CallHierarchyItem</span> (cont. 3)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"CallHierarchyItem\"></a><span class=\"code-item\" id=1469>CallHierarchyItem</span> (cont. 3)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-140.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-142.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="CallHierarchyItem"></a><span class="code-item" id=1469>CallHierarchyItem</span> (cont. 3).

## <a name="CallHierarchyItem"></a><span class="code-item" id=1469>CallHierarchyItem</span> (cont. 3)

<a name="CallHierarchyItem.range"></a><span class="ts" id=1483 data-target="#details-1483" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a></span>
<div class="details collapse" id="details-1483">
<div class="comment"><p>The range enclosing this symbol not including leading/trailing whitespace but everything else, e.g. comments and code.</p>
</div>
</div>

<a name="CallHierarchyItem.selectionRange"></a><span class="ts" id=1484 data-target="#details-1484" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">selectionRange</span><span>: </span><a class="type-ref" href="#Range">Range</a></span>
<div class="details collapse" id="details-1484">
<div class="comment"><p>The range that should be selected and revealed when this symbol is being picked, e.g. the name of a function.
Must be contained by the <a href="#CallHierarchyItem.range">range</a>.</p>
</div>
</div>

<a name="CallHierarchyItem.tags"></a><span class="ts" id=1480 data-target="#details-1480" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">tags</span><span>?</span><span>: </span>readonly <a class="type-ref" href="#SymbolTag">SymbolTag</a>[]</span>
<div class="details collapse" id="details-1480">
<div class="comment"><p>Tags for this item.</p>
</div>
</div>

<a name="CallHierarchyItem.uri"></a><span class="ts" id=1482 data-target="#details-1482" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></span>
<div class="details collapse" id="details-1482">
<div class="comment"><p>The resource identifier of this item.</p>
</div>
</div>

## <a name="CallHierarchyOutgoingCall"></a><span class="code-item" id=1492>CallHierarchyOutgoingCall</span>

<div class="comment"><p>Represents an outgoing call, e.g. calling a getter from a method or a method from a constructor etc.</p>
</div>

#### Constructors

<a name="CallHierarchyOutgoingCall.CallHierarchyOutgoingCall"></a><span class="ts" id=1494 data-target="#details-1494" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">CallHierarchyOutgoingCall</span><span>(</span><span class="ident">item</span><span>: </span><a class="type-ref" href="#CallHierarchyItem">CallHierarchyItem</a>, <span class="ident">fromRanges</span><span>: </span><a class="type-ref" href="#Range">Range</a>[]<span>)</span><span>: </span><a class="type-ref" href="#CallHierarchyOutgoingCall">CallHierarchyOutgoingCall</a></span>
<div class="details collapse" id="details-1494">
<div class="comment"><p>Create a new call object.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">item</span><span>: </span><a class="type-ref" href="#CallHierarchyItem">CallHierarchyItem</a></td><td><div class="comment"><p>The item being called</p>
</div></td></tr>
<tr><td><span class="ident">fromRanges</span><span>: </span><a class="type-ref" href="#Range">Range</a>[]</td><td><div class="comment"><p>The ranges at which the calls appear.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#CallHierarchyOutgoingCall">CallHierarchyOutgoingCall</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties
