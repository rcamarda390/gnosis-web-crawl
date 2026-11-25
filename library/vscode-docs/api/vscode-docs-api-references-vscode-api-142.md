---
title: "VS Code API: <a name=\"CallHierarchyOutgoingCall\"></a><span class=\"code-item\" id=1492>CallHierarchyOutgoingCall</span> (c"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"CallHierarchyOutgoingCall\"></a><span class=\"code-item\" id=1492>CallHierarchyOutgoingCall</span> (c."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-141.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-143.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="CallHierarchyOutgoingCall"></a><span class="code-item" id=1492>CallHierarchyOutgoingCall</span> (c.

## <a name="CallHierarchyOutgoingCall"></a><span class="code-item" id=1492>CallHierarchyOutgoingCall</span> (cont. 1)

<a name="CallHierarchyOutgoingCall.fromRanges"></a><span class="ts" id=1498 data-target="#details-1498" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">fromRanges</span><span>: </span><a class="type-ref" href="#Range">Range</a>[]</span>
<div class="details collapse" id="details-1498">
<div class="comment"><p>The range at which this item is called. This is the range relative to the caller, e.g the item
passed to <a href="#CallHierarchyProvider.provideCallHierarchyOutgoingCalls">provideCallHierarchyOutgoingCalls</a>
and not <a href="#CallHierarchyOutgoingCall.to">this.to</a>.</p>
</div>
</div>

<a name="CallHierarchyOutgoingCall.to"></a><span class="ts" id=1497 data-target="#details-1497" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">to</span><span>: </span><a class="type-ref" href="#CallHierarchyItem">CallHierarchyItem</a></span>
<div class="details collapse" id="details-1497">
<div class="comment"><p>The item that is called.</p>
</div>
</div>

## <a name="CallHierarchyProvider"></a><span class="code-item" id=1499>CallHierarchyProvider</span>

<div class="comment"><p>The call hierarchy provider interface describes the contract between extensions
and the call hierarchy feature which allows to browse calls and caller of function,
methods, constructor etc.</p>
</div>

#### Methods

## <a name="CallHierarchyProvider"></a><span class="code-item" id=1499>CallHierarchyProvider</span> (cont. 1)

<a name="CallHierarchyProvider.prepareCallHierarchy"></a><span class="ts" id=1501 data-target="#details-1501" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">prepareCallHierarchy</span><span>(</span><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a>, <span class="ident">position</span><span>: </span><a class="type-ref" href="#Position">Position</a>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#CallHierarchyItem">CallHierarchyItem</a> &#124; <a class="type-ref" href="#CallHierarchyItem">CallHierarchyItem</a>[]&gt;</span>
<div class="details collapse" id="details-1501">
<div class="comment"><p>Bootstraps call hierarchy by returning the item that is denoted by the given document
and position. This item will be used as entry into the call graph. Providers should
return <code>undefined</code> or <code>null</code> when there is no item at the given location.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a></td><td><div class="comment"><p>The document in which the command was invoked.</p>
</div></td></tr>
<tr><td><span class="ident">position</span><span>: </span><a class="type-ref" href="#Position">Position</a></td><td><div class="comment"><p>The position at which the command was invoked.</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
