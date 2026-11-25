---
title: "VS Code API: <a name=\"TreeView\"></a><span class=\"code-item\" id=2967>TreeView&lt;T&gt;</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TreeView\"></a><span class=\"code-item\" id=2967>TreeView&lt;T&gt;</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-673.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-675.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TreeView"></a><span class="code-item" id=2967>TreeView&lt;T&gt;</span>.

## <a name="TreeView"></a><span class="code-item" id=2967>TreeView&lt;T&gt;</span>

<div class="comment"><p>Represents a Tree view</p>
</div>

#### Events

<a name="TreeView.onDidChangeCheckboxState"></a><span class="ts" id=2975 data-target="#details-2975" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeCheckboxState</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#TreeCheckboxChangeEvent&amp;lt;T&amp;gt;">TreeCheckboxChangeEvent</a>&lt;<span class="type-ref">T</span>&gt;&gt;</span>
<div class="details collapse" id="details-2975">
<div class="comment"><p>An event to signal that an element or root has either been checked or unchecked.</p>
</div>
</div>

<a name="TreeView.onDidChangeSelection"></a><span class="ts" id=2972 data-target="#details-2972" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeSelection</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#TreeViewSelectionChangeEvent&amp;lt;T&amp;gt;">TreeViewSelectionChangeEvent</a>&lt;<span class="type-ref">T</span>&gt;&gt;</span>
<div class="details collapse" id="details-2972">
<div class="comment"><p>Event that is fired when the <a href="#TreeView.selection">selection</a> has changed</p>
</div>
</div>

<a name="TreeView.onDidChangeVisibility"></a><span class="ts" id=2974 data-target="#details-2974" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeVisibility</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#TreeViewVisibilityChangeEvent">TreeViewVisibilityChangeEvent</a>&gt;</span>
<div class="details collapse" id="details-2974">
<div class="comment"><p>Event that is fired when <a href="#TreeView.visible">visibility</a> has changed</p>
</div>
</div>

## <a name="TreeView"></a><span class="code-item" id=2967>TreeView&lt;T&gt;</span> (cont. 1)

<a name="TreeView.onDidCollapseElement"></a><span class="ts" id=2970 data-target="#details-2970" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidCollapseElement</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#TreeViewExpansionEvent&amp;lt;T&amp;gt;">TreeViewExpansionEvent</a>&lt;<span class="type-ref">T</span>&gt;&gt;</span>
<div class="details collapse" id="details-2970">
<div class="comment"><p>Event that is fired when an element is collapsed</p>
</div>
</div>

<a name="TreeView.onDidExpandElement"></a><span class="ts" id=2969 data-target="#details-2969" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidExpandElement</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#TreeViewExpansionEvent&amp;lt;T&amp;gt;">TreeViewExpansionEvent</a>&lt;<span class="type-ref">T</span>&gt;&gt;</span>
<div class="details collapse" id="details-2969">
<div class="comment"><p>Event that is fired when an element is expanded</p>
</div>
</div>

#### Properties

<a name="TreeView.badge"></a><span class="ts" id=2979 data-target="#details-2979" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">badge</span><span>?</span><span>: </span><a class="type-ref" href="#ViewBadge">ViewBadge</a></span>
<div class="details collapse" id="details-2979">
<div class="comment"><p>The badge to display for this TreeView.
To remove the badge, set to undefined.</p>
</div>
</div>
