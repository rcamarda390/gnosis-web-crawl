---
title: "VS Code API: <a name=\"CallHierarchyIncomingCall\"></a><span class=\"code-item\" id=1485>CallHierarchyIncomingCall</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"CallHierarchyIncomingCall\"></a><span class=\"code-item\" id=1485>CallHierarchyIncomingCall</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-138.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-140.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="CallHierarchyIncomingCall"></a><span class="code-item" id=1485>CallHierarchyIncomingCall</span>.

## <a name="CallHierarchyIncomingCall"></a><span class="code-item" id=1485>CallHierarchyIncomingCall</span>

<div class="comment"><p>Represents an incoming call, e.g. a caller of a method or constructor.</p>
</div>

#### Constructors

<a name="CallHierarchyIncomingCall.CallHierarchyIncomingCall"></a><span class="ts" id=1487 data-target="#details-1487" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">CallHierarchyIncomingCall</span><span>(</span><span class="ident">item</span><span>: </span><a class="type-ref" href="#CallHierarchyItem">CallHierarchyItem</a>, <span class="ident">fromRanges</span><span>: </span><a class="type-ref" href="#Range">Range</a>[]<span>)</span><span>: </span><a class="type-ref" href="#CallHierarchyIncomingCall">CallHierarchyIncomingCall</a></span>
<div class="details collapse" id="details-1487">
<div class="comment"><p>Create a new call object.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">item</span><span>: </span><a class="type-ref" href="#CallHierarchyItem">CallHierarchyItem</a></td><td><div class="comment"><p>The item making the call.</p>
</div></td></tr>
<tr><td><span class="ident">fromRanges</span><span>: </span><a class="type-ref" href="#Range">Range</a>[]</td><td><div class="comment"><p>The ranges at which the calls appear.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#CallHierarchyIncomingCall">CallHierarchyIncomingCall</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

<a name="CallHierarchyIncomingCall.from"></a><span class="ts" id=1490 data-target="#details-1490" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">from</span><span>: </span><a class="type-ref" href="#CallHierarchyItem">CallHierarchyItem</a></span>
<div class="details collapse" id="details-1490">
<div class="comment"><p>The item that makes the call.</p>
</div>
</div>

## <a name="CallHierarchyIncomingCall"></a><span class="code-item" id=1485>CallHierarchyIncomingCall</span> (cont. 1)

<a name="CallHierarchyIncomingCall.fromRanges"></a><span class="ts" id=1491 data-target="#details-1491" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">fromRanges</span><span>: </span><a class="type-ref" href="#Range">Range</a>[]</span>
<div class="details collapse" id="details-1491">
<div class="comment"><p>The range at which at which the calls appears. This is relative to the caller
denoted by <a href="#CallHierarchyIncomingCall.from">this.from</a>.</p>
</div>
</div>

## <a name="CallHierarchyItem"></a><span class="code-item" id=1469>CallHierarchyItem</span>

<div class="comment"><p>Represents programming constructs like functions or constructors in the context
of call hierarchy.</p>
</div>

#### Constructors
