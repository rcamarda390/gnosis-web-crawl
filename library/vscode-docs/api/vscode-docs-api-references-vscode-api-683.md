---
title: "VS Code API: <a name=\"TypeHierarchyProvider\"></a><span class=\"code-item\" id=1529>TypeHierarchyProvider</span> (cont. 3)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TypeHierarchyProvider\"></a><span class=\"code-item\" id=1529>TypeHierarchyProvider</span> (cont. 3)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-682.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-684.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TypeHierarchyProvider"></a><span class="code-item" id=1529>TypeHierarchyProvider</span> (cont. 3).

## <a name="TypeHierarchyProvider"></a><span class="code-item" id=1529>TypeHierarchyProvider</span> (cont. 3)

<a name="TypeHierarchyProvider.provideTypeHierarchySubtypes"></a><span class="ts" id=1540 data-target="#details-1540" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">provideTypeHierarchySubtypes</span><span>(</span><span class="ident">item</span><span>: </span><a class="type-ref" href="#TypeHierarchyItem">TypeHierarchyItem</a>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#TypeHierarchyItem">TypeHierarchyItem</a>[]&gt;</span>
<div class="details collapse" id="details-1540">
<div class="comment"><p>Provide all subtypes for an item, e.g all types which are derived/inherited from the given item. In
graph terms this describes directed and annotated edges inside the type graph, e.g the given item is the starting
node and the result is the nodes that can be reached.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">item</span><span>: </span><a class="type-ref" href="#TypeHierarchyItem">TypeHierarchyItem</a></td><td><div class="comment"><p>The hierarchy item for which subtypes should be computed.</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#TypeHierarchyItem">TypeHierarchyItem</a>[]&gt;</td><td><div class="comment"><p>A set of direct subtypes or a thenable that resolves to such. The lack of a result can be
signaled by returning <code>undefined</code> or <code>null</code>.</p>

## <a name="TypeHierarchyProvider"></a><span class="code-item" id=1529>TypeHierarchyProvider</span> (cont. 4)

</div></td></tr>
</table>
</div>
</div>
