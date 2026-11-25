---
title: "VS Code API: <a name=\"TreeView\"></a><span class=\"code-item\" id=2967>TreeView&lt;T&gt;</span> (cont. 4)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TreeView\"></a><span class=\"code-item\" id=2967>TreeView&lt;T&gt;</span> (cont. 4)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-675.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-677.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TreeView"></a><span class="code-item" id=2967>TreeView&lt;T&gt;</span> (cont. 4).

## <a name="TreeView"></a><span class="code-item" id=2967>TreeView&lt;T&gt;</span> (cont. 4)

<a name="TreeView.reveal"></a><span class="ts" id=2981 data-target="#details-2981" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">reveal</span><span>(</span><span class="ident">element</span><span>: </span><span class="type-ref">T</span>, <span class="ident">options</span><span>?</span><span>: </span>{expand: <span class="type-intrinsic">number</span> &#124; <span class="type-intrinsic">boolean</span>, focus: <span class="type-intrinsic">boolean</span>, select: <span class="type-intrinsic">boolean</span>}<span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-2981">
<div class="comment"><p>Reveals the given element in the tree view.
If the tree view is not visible then the tree view is shown and element is revealed.</p>
<p>By default revealed element is selected.
In order to not to select, set the option <code>select</code> to <code>false</code>.
In order to focus, set the option <code>focus</code> to <code>true</code>.
In order to expand the revealed element, set the option <code>expand</code> to <code>true</code>. To expand recursively set <code>expand</code> to the number of levels to expand.</p>
<ul>
<li><em>NOTE:</em> You can expand only to 3 levels maximum.</li>
<li><em>NOTE:</em> The <a href="#TreeDataProvider">TreeDataProvider</a> that the <code>TreeView</code> <a href="#window.createTreeView">is registered with</a> with must implement <a href="#TreeDataProvider.getParent">getParent</a> method to access this API.</li>
</ul>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">element</span><span>: </span><span class="type-ref">T</span></td><td><div class="comment"></div></td></tr>

## <a name="TreeView"></a><span class="code-item" id=2967>TreeView&lt;T&gt;</span> (cont. 5)

<tr><td><span class="ident">options</span><span>?</span><span>: </span>{expand: <span class="type-intrinsic">number</span> &#124; <span class="type-intrinsic">boolean</span>, focus: <span class="type-intrinsic">boolean</span>, select: <span class="type-intrinsic">boolean</span>}</td><td><div class="comment"></div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="TreeViewExpansionEvent"></a><span class="code-item" id=2904>TreeViewExpansionEvent&lt;T&gt;</span>

<div class="comment"><p>The event that is fired when an element in the <a href="#TreeView">TreeView</a> is expanded or collapsed</p>
</div>

#### Properties

<a name="TreeViewExpansionEvent.element"></a><span class="ts" id=2906 data-target="#details-2906" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">element</span><span>: </span><span class="type-ref">T</span></span>
<div class="details collapse" id="details-2906">
<div class="comment"><p>Element that is expanded or collapsed.</p>
</div>
</div>
