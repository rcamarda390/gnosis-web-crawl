---
title: "VS Code API: <a name=\"TreeDataProvider\"></a><span class=\"code-item\" id=2990>TreeDataProvider&lt;T&gt;</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TreeDataProvider\"></a><span class=\"code-item\" id=2990>TreeDataProvider&lt;T&gt;</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-663.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-665.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TreeDataProvider"></a><span class="code-item" id=2990>TreeDataProvider&lt;T&gt;</span>.

## <a name="TreeDataProvider"></a><span class="code-item" id=2990>TreeDataProvider&lt;T&gt;</span>

<div class="comment"><p>A data provider that provides tree data</p>
</div>

#### Events

<a name="TreeDataProvider.onDidChangeTreeData"></a><span class="ts" id=2992 data-target="#details-2992" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeTreeData</span><span>?</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<span class="type-intrinsic">void</span> &#124; <span class="type-ref">T</span> &#124; <span class="type-ref">T</span>[]&gt;</span>
<div class="details collapse" id="details-2992">
<div class="comment"><p>An optional event to signal that an element or root has changed.
This will trigger the view to update the changed element/root and its children recursively (if shown).
To signal that root has changed, do not pass any argument or pass <code>undefined</code> or <code>null</code>.</p>
</div>
</div>

#### Methods

## <a name="TreeDataProvider"></a><span class="code-item" id=2990>TreeDataProvider&lt;T&gt;</span> (cont. 1)

<a name="TreeDataProvider.getChildren"></a><span class="ts" id=2997 data-target="#details-2997" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">getChildren</span><span>(</span><span class="ident">element</span><span>?</span><span>: </span><span class="type-ref">T</span><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<span class="type-ref">T</span>[]&gt;</span>
<div class="details collapse" id="details-2997">
<div class="comment"><p>Get the children of <code>element</code> or root if no element is passed.</p>
<p><em>Note:</em> The result is not mutated by the API consumer; readonly arrays may be cast to <code>T[]</code>.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">element</span><span>?</span><span>: </span><span class="type-ref">T</span></td><td><div class="comment"><p>The element from which the provider gets children. Can be <code>undefined</code>.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<span class="type-ref">T</span>[]&gt;</td><td><div class="comment"><p>Children of <code>element</code> or root if no element is passed.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="TreeDataProvider"></a><span class="code-item" id=2990>TreeDataProvider&lt;T&gt;</span> (cont. 2)

<a name="TreeDataProvider.getParent"></a><span class="ts" id=3000 data-target="#details-3000" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">getParent</span><span>(</span><span class="ident">element</span><span>: </span><span class="type-ref">T</span><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<span class="type-ref">T</span>&gt;</span>
<div class="details collapse" id="details-3000">
<div class="comment"><p>Optional method to return the parent of <code>element</code>.
Return <code>null</code> or <code>undefined</code> if <code>element</code> is a child of root.</p>
<p><strong>NOTE:</strong> This method should be implemented in order to access <a href="#TreeView.reveal">reveal</a> API.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">element</span><span>: </span><span class="type-ref">T</span></td><td><div class="comment"><p>The element for which the parent has to be returned.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<span class="type-ref">T</span>&gt;</td><td><div class="comment"><p>Parent of <code>element</code>.</p>
</div></td></tr>
</table>
</div>
</div>
