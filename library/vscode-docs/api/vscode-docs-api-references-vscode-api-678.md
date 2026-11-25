---
title: "VS Code API: <a name=\"TreeViewOptions\"></a><span class=\"code-item\" id=2897>TreeViewOptions&lt;T&gt;</span> (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TreeViewOptions\"></a><span class=\"code-item\" id=2897>TreeViewOptions&lt;T&gt;</span> (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-677.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-679.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TreeViewOptions"></a><span class="code-item" id=2897>TreeViewOptions&lt;T&gt;</span> (cont. 2).

## <a name="TreeViewOptions"></a><span class="code-item" id=2897>TreeViewOptions&lt;T&gt;</span> (cont. 2)

</li>
<li><input checked="" disabled="" type="checkbox"> Parent<ul>
<li><input checked="" disabled="" type="checkbox"> Child 1</li>
<li><input checked="" disabled="" type="checkbox"> Child 2</li>
</ul>
</li>
</ul>
<ol start="4">
<li>A tree item is unchecked. The parent will be unchecked.</li>
</ol>
<ul>
<li><input checked="" disabled="" type="checkbox"> Parent<ul>
<li><input checked="" disabled="" type="checkbox"> Child 1</li>
<li><input checked="" disabled="" type="checkbox"> Child 2
When the user unchecks Child 1, the tree will look like this:</li>
</ul>
</li>
<li><input disabled="" type="checkbox"> Parent<ul>
<li><input disabled="" type="checkbox"> Child 1</li>
<li><input checked="" disabled="" type="checkbox"> Child 2</li>
</ul>
</li>
</ul>
</div>
</div>

<a name="TreeViewOptions.showCollapseAll"></a><span class="ts" id=2900 data-target="#details-2900" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">showCollapseAll</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-2900">
<div class="comment"><p>Whether to show collapse all action or not.</p>
</div>
</div>

<a name="TreeViewOptions.treeDataProvider"></a><span class="ts" id=2899 data-target="#details-2899" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">treeDataProvider</span><span>: </span><a class="type-ref" href="#TreeDataProvider&amp;lt;T&amp;gt;">TreeDataProvider</a>&lt;<span class="type-ref">T</span>&gt;</span>
<div class="details collapse" id="details-2899">
<div class="comment"><p>A data provider that provides tree data.</p>
</div>
</div>

## <a name="TreeViewSelectionChangeEvent"></a><span class="code-item" id=2907>TreeViewSelectionChangeEvent&lt;T&gt;</span>

<div class="comment"><p>The event that is fired when there is a change in <a href="#TreeView.selection">tree view&#39;s selection</a></p>
</div>

#### Properties

<a name="TreeViewSelectionChangeEvent.selection"></a><span class="ts" id=2909 data-target="#details-2909" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">selection</span><span>: </span>readonly <span class="type-ref">T</span>[]</span>
<div class="details collapse" id="details-2909">
<div class="comment"><p>Selected elements.</p>
</div>
</div>

## <a name="TreeViewVisibilityChangeEvent"></a><span class="code-item" id=2910>TreeViewVisibilityChangeEvent</span>

<div class="comment"><p>The event that is fired when there is a change in <a href="#TreeView.visible">tree view&#39;s visibility</a></p>
</div>

#### Properties

<a name="TreeViewVisibilityChangeEvent.visible"></a><span class="ts" id=2911 data-target="#details-2911" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">visible</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-2911">
<div class="comment"><p><code>true</code> if the <a href="#TreeView">tree view</a> is visible otherwise <code>false</code>.</p>
</div>
</div>
