---
title: "VS Code API: <a name=\"TreeItem\"></a><span class=\"code-item\" id=3007>TreeItem</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TreeItem\"></a><span class=\"code-item\" id=3007>TreeItem</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-668.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-670.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TreeItem"></a><span class="code-item" id=3007>TreeItem</span>.

## <a name="TreeItem"></a><span class="code-item" id=3007>TreeItem</span>

<div class="comment"><p>A tree item is an UI element of the tree. Tree items are created by the <a href="#TreeDataProvider">data provider</a>.</p>
</div>

#### Constructors

<a name="TreeItem.TreeItem"></a><span class="ts" id=3009 data-target="#details-3009" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">TreeItem</span><span>(</span><span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#TreeItemLabel">TreeItemLabel</a>, <span class="ident">collapsibleState</span><span>?</span><span>: </span><a class="type-ref" href="#TreeItemCollapsibleState">TreeItemCollapsibleState</a><span>)</span><span>: </span><a class="type-ref" href="#TreeItem">TreeItem</a></span>
<div class="details collapse" id="details-3009">
<div class="comment"></div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#TreeItemLabel">TreeItemLabel</a></td><td><div class="comment"><p>A human-readable string describing this item</p>
</div></td></tr>
<tr><td><span class="ident">collapsibleState</span><span>?</span><span>: </span><a class="type-ref" href="#TreeItemCollapsibleState">TreeItemCollapsibleState</a></td><td><div class="comment"><p><a href="#TreeItemCollapsibleState">TreeItemCollapsibleState</a> of the tree item. Default is <a href="#TreeItemCollapsibleState.None">TreeItemCollapsibleState.None</a></p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#TreeItem">TreeItem</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="TreeItem"></a><span class="code-item" id=3007>TreeItem</span> (cont. 1)

<a name="TreeItem.TreeItem"></a><span class="ts" id=3012 data-target="#details-3012" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">TreeItem</span><span>(</span><span class="ident">resourceUri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a>, <span class="ident">collapsibleState</span><span>?</span><span>: </span><a class="type-ref" href="#TreeItemCollapsibleState">TreeItemCollapsibleState</a><span>)</span><span>: </span><a class="type-ref" href="#TreeItem">TreeItem</a></span>
<div class="details collapse" id="details-3012">
<div class="comment"></div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">resourceUri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>The <a href="#Uri">Uri</a> of the resource representing this item.</p>
</div></td></tr>
<tr><td><span class="ident">collapsibleState</span><span>?</span><span>: </span><a class="type-ref" href="#TreeItemCollapsibleState">TreeItemCollapsibleState</a></td><td><div class="comment"><p><a href="#TreeItemCollapsibleState">TreeItemCollapsibleState</a> of the tree item. Default is <a href="#TreeItemCollapsibleState.None">TreeItemCollapsibleState.None</a></p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#TreeItem">TreeItem</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties
