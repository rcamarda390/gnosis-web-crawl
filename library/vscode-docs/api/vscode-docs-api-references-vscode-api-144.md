---
title: "VS Code API: <a name=\"CallHierarchyProvider\"></a><span class=\"code-item\" id=1499>CallHierarchyProvider</span> (cont. 5)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"CallHierarchyProvider\"></a><span class=\"code-item\" id=1499>CallHierarchyProvider</span> (cont. 5)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-143.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-145.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="CallHierarchyProvider"></a><span class="code-item" id=1499>CallHierarchyProvider</span> (cont. 5).

## <a name="CallHierarchyProvider"></a><span class="code-item" id=1499>CallHierarchyProvider</span> (cont. 5)

<a name="CallHierarchyProvider.provideCallHierarchyOutgoingCalls"></a><span class="ts" id=1510 data-target="#details-1510" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">provideCallHierarchyOutgoingCalls</span><span>(</span><span class="ident">item</span><span>: </span><a class="type-ref" href="#CallHierarchyItem">CallHierarchyItem</a>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#CallHierarchyOutgoingCall">CallHierarchyOutgoingCall</a>[]&gt;</span>
<div class="details collapse" id="details-1510">
<div class="comment"><p>Provide all outgoing calls for an item, e.g call calls to functions, methods, or constructors from the given item. In
graph terms this describes directed and annotated edges inside the call graph, e.g the given item is the starting
node and the result is the nodes that can be reached.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">item</span><span>: </span><a class="type-ref" href="#CallHierarchyItem">CallHierarchyItem</a></td><td><div class="comment"><p>The hierarchy item for which outgoing calls should be computed.</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#CallHierarchyOutgoingCall">CallHierarchyOutgoingCall</a>[]&gt;</td><td><div class="comment"><p>A set of outgoing calls or a thenable that resolves to such. The lack of a result can be

## <a name="CallHierarchyProvider"></a><span class="code-item" id=1499>CallHierarchyProvider</span> (cont. 6)

signaled by returning <code>undefined</code> or <code>null</code>.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="CancellationError"></a><span class="code-item" id=450>CancellationError</span>

<div class="comment"><p>An error type that should be used to signal cancellation of an operation.</p>
<p>This type can be used in response to a <a href="#CancellationToken">cancellation token</a>
being cancelled or when an operation is being cancelled by the
executor of that operation.</p>
</div>

#### Constructors

<a name="CancellationError.CancellationError"></a><span class="ts" id=452 data-target="#details-452" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">CancellationError</span><span>(</span><span>)</span><span>: </span><a class="type-ref" href="#CancellationError">CancellationError</a></span>
<div class="details collapse" id="details-452">
<div class="comment"><p>Creates a new cancellation error.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#CancellationError">CancellationError</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
