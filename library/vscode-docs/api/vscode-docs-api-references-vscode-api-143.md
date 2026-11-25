---
title: "VS Code API: <a name=\"CallHierarchyProvider\"></a><span class=\"code-item\" id=1499>CallHierarchyProvider</span> (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"CallHierarchyProvider\"></a><span class=\"code-item\" id=1499>CallHierarchyProvider</span> (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-142.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-144.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="CallHierarchyProvider"></a><span class="code-item" id=1499>CallHierarchyProvider</span> (cont. 2).

## <a name="CallHierarchyProvider"></a><span class="code-item" id=1499>CallHierarchyProvider</span> (cont. 2)

<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#CallHierarchyItem">CallHierarchyItem</a> &#124; <a class="type-ref" href="#CallHierarchyItem">CallHierarchyItem</a>[]&gt;</td><td><div class="comment"><p>One or multiple call hierarchy items or a thenable that resolves to such. The lack of a result can be
signaled by returning <code>undefined</code>, <code>null</code>, or an empty array.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="CallHierarchyProvider"></a><span class="code-item" id=1499>CallHierarchyProvider</span> (cont. 3)

<a name="CallHierarchyProvider.provideCallHierarchyIncomingCalls"></a><span class="ts" id=1506 data-target="#details-1506" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">provideCallHierarchyIncomingCalls</span><span>(</span><span class="ident">item</span><span>: </span><a class="type-ref" href="#CallHierarchyItem">CallHierarchyItem</a>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#CallHierarchyIncomingCall">CallHierarchyIncomingCall</a>[]&gt;</span>
<div class="details collapse" id="details-1506">
<div class="comment"><p>Provide all incoming calls for an item, e.g all callers for a method. In graph terms this describes directed
and annotated edges inside the call graph, e.g the given item is the starting node and the result is the nodes
that can be reached.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">item</span><span>: </span><a class="type-ref" href="#CallHierarchyItem">CallHierarchyItem</a></td><td><div class="comment"><p>The hierarchy item for which incoming calls should be computed.</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#CallHierarchyIncomingCall">CallHierarchyIncomingCall</a>[]&gt;</td><td><div class="comment"><p>A set of incoming calls or a thenable that resolves to such. The lack of a result can be

## <a name="CallHierarchyProvider"></a><span class="code-item" id=1499>CallHierarchyProvider</span> (cont. 4)

signaled by returning <code>undefined</code> or <code>null</code>.</p>
</div></td></tr>
</table>
</div>
</div>
