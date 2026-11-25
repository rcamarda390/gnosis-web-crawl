---
title: "VS Code API: <a name=\"TreeDataProvider\"></a><span class=\"code-item\" id=2990>TreeDataProvider&lt;T&gt;</span> (cont. 3)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TreeDataProvider\"></a><span class=\"code-item\" id=2990>TreeDataProvider&lt;T&gt;</span> (cont. 3)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-664.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-666.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TreeDataProvider"></a><span class="code-item" id=2990>TreeDataProvider&lt;T&gt;</span> (cont. 3).

## <a name="TreeDataProvider"></a><span class="code-item" id=2990>TreeDataProvider&lt;T&gt;</span> (cont. 3)

<a name="TreeDataProvider.getTreeItem"></a><span class="ts" id=2994 data-target="#details-2994" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">getTreeItem</span><span>(</span><span class="ident">element</span><span>: </span><span class="type-ref">T</span><span>)</span><span>: </span><a class="type-ref" href="#TreeItem">TreeItem</a> &#124; <span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#TreeItem">TreeItem</a>&gt;</span>
<div class="details collapse" id="details-2994">
<div class="comment"><p>Get <a href="#TreeItem">TreeItem</a> representation of the <code>element</code></p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">element</span><span>: </span><span class="type-ref">T</span></td><td><div class="comment"><p>The element for which <a href="#TreeItem">TreeItem</a> representation is asked for.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#TreeItem">TreeItem</a> &#124; <span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#TreeItem">TreeItem</a>&gt;</td><td><div class="comment"><p>TreeItem representation of the element.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="TreeDataProvider"></a><span class="code-item" id=2990>TreeDataProvider&lt;T&gt;</span> (cont. 4)

<a name="TreeDataProvider.resolveTreeItem"></a><span class="ts" id=3003 data-target="#details-3003" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">resolveTreeItem</span><span>(</span><span class="ident">item</span><span>: </span><a class="type-ref" href="#TreeItem">TreeItem</a>, <span class="ident">element</span><span>: </span><span class="type-ref">T</span>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#TreeItem">TreeItem</a>&gt;</span>
<div class="details collapse" id="details-3003">
<div class="comment"><p>Called on hover to resolve the <a href="#TreeItem.tooltip">TreeItem</a> property if it is undefined.
Called on tree item click/open to resolve the <a href="#TreeItem.command">TreeItem</a> property if it is undefined.
Only properties that were undefined can be resolved in <code>resolveTreeItem</code>.
Functionality may be expanded later to include being called to resolve other missing
properties on selection and/or on open.</p>
<p>Will only ever be called once per TreeItem.</p>
<p>onDidChangeTreeData should not be triggered from within resolveTreeItem.</p>
<p><em>Note</em> that this function is called when tree items are already showing in the UI.
Because of that, no property that changes the presentation (label, description, etc.)
can be changed.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">item</span><span>: </span><a class="type-ref" href="#TreeItem">TreeItem</a></td><td><div class="comment"><p>Undefined properties of <code>item</code> should be set then <code>item</code> should be returned.</p>
</div></td></tr>
