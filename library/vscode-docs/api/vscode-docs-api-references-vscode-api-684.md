---
title: "VS Code API: <a name=\"TypeHierarchyProvider\"></a><span class=\"code-item\" id=1529>TypeHierarchyProvider</span> (cont. 5)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TypeHierarchyProvider\"></a><span class=\"code-item\" id=1529>TypeHierarchyProvider</span> (cont. 5)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-683.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-685.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TypeHierarchyProvider"></a><span class="code-item" id=1529>TypeHierarchyProvider</span> (cont. 5).

## <a name="TypeHierarchyProvider"></a><span class="code-item" id=1529>TypeHierarchyProvider</span> (cont. 5)

<a name="TypeHierarchyProvider.provideTypeHierarchySupertypes"></a><span class="ts" id=1536 data-target="#details-1536" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">provideTypeHierarchySupertypes</span><span>(</span><span class="ident">item</span><span>: </span><a class="type-ref" href="#TypeHierarchyItem">TypeHierarchyItem</a>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#TypeHierarchyItem">TypeHierarchyItem</a>[]&gt;</span>
<div class="details collapse" id="details-1536">
<div class="comment"><p>Provide all supertypes for an item, e.g all types from which a type is derived/inherited. In graph terms this describes directed
and annotated edges inside the type graph, e.g the given item is the starting node and the result is the nodes
that can be reached.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">item</span><span>: </span><a class="type-ref" href="#TypeHierarchyItem">TypeHierarchyItem</a></td><td><div class="comment"><p>The hierarchy item for which super types should be computed.</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#TypeHierarchyItem">TypeHierarchyItem</a>[]&gt;</td><td><div class="comment"><p>A set of direct supertypes or a thenable that resolves to such. The lack of a result can be
signaled by returning <code>undefined</code> or <code>null</code>.</p>

## <a name="TypeHierarchyProvider"></a><span class="code-item" id=1529>TypeHierarchyProvider</span> (cont. 6)

</div></td></tr>
</table>
</div>
</div>

## <a name="UIKind"></a><span class="code-item" id=2572>UIKind</span>

<div class="comment"><p>Possible kinds of UI that can use extensions.</p>
</div>

#### Enumeration Members

<a name="UIKind.Desktop"></a><span class="ts" id=2573 data-target="#details-2573" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Desktop</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-2573">
<div class="comment"><p>Extensions are accessed from a desktop application.</p>
</div>
</div>

<a name="UIKind.Web"></a><span class="ts" id=2574 data-target="#details-2574" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Web</span><span>: </span><span class="type-literal">2</span></span>
<div class="details collapse" id="details-2574">
<div class="comment"><p>Extensions are accessed from a web browser.</p>
</div>
</div>
