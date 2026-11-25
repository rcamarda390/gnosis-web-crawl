---
title: "VS Code API: <a name=\"TypeHierarchyProvider\"></a><span class=\"code-item\" id=1529>TypeHierarchyProvider</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TypeHierarchyProvider\"></a><span class=\"code-item\" id=1529>TypeHierarchyProvider</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-681.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-683.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TypeHierarchyProvider"></a><span class="code-item" id=1529>TypeHierarchyProvider</span> (cont. 1).

## <a name="TypeHierarchyProvider"></a><span class="code-item" id=1529>TypeHierarchyProvider</span> (cont. 1)

<a name="TypeHierarchyProvider.prepareTypeHierarchy"></a><span class="ts" id=1531 data-target="#details-1531" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">prepareTypeHierarchy</span><span>(</span><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a>, <span class="ident">position</span><span>: </span><a class="type-ref" href="#Position">Position</a>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#TypeHierarchyItem">TypeHierarchyItem</a> &#124; <a class="type-ref" href="#TypeHierarchyItem">TypeHierarchyItem</a>[]&gt;</span>
<div class="details collapse" id="details-1531">
<div class="comment"><p>Bootstraps type hierarchy by returning the item that is denoted by the given document
and position. This item will be used as entry into the type graph. Providers should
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

## <a name="TypeHierarchyProvider"></a><span class="code-item" id=1529>TypeHierarchyProvider</span> (cont. 2)

<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#TypeHierarchyItem">TypeHierarchyItem</a> &#124; <a class="type-ref" href="#TypeHierarchyItem">TypeHierarchyItem</a>[]&gt;</td><td><div class="comment"><p>One or multiple type hierarchy items or a thenable that resolves to such. The lack of a result can be
signaled by returning <code>undefined</code>, <code>null</code>, or an empty array.</p>
</div></td></tr>
</table>
</div>
</div>
