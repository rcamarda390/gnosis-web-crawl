---
title: "VS Code API: <a name=\"TreeItemCheckboxState\"></a><span class=\"code-item\" id=3037>TreeItemCheckboxState</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TreeItemCheckboxState\"></a><span class=\"code-item\" id=3037>TreeItemCheckboxState</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-672.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-674.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TreeItemCheckboxState"></a><span class="code-item" id=3037>TreeItemCheckboxState</span>.

## <a name="TreeItemCheckboxState"></a><span class="code-item" id=3037>TreeItemCheckboxState</span>

<div class="comment"><p>Checkbox state of the tree item</p>
</div>

#### Enumeration Members

<a name="TreeItemCheckboxState.Unchecked"></a><span class="ts" id=3038 data-target="#details-3038" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Unchecked</span><span>: </span><span class="type-literal">0</span></span>
<div class="details collapse" id="details-3038">
<div class="comment"><p>Determines an item is unchecked</p>
</div>
</div>

<a name="TreeItemCheckboxState.Checked"></a><span class="ts" id=3039 data-target="#details-3039" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Checked</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-3039">
<div class="comment"><p>Determines an item is checked</p>
</div>
</div>

## <a name="TreeItemCollapsibleState"></a><span class="code-item" id=3030>TreeItemCollapsibleState</span>

<div class="comment"><p>Collapsible state of the tree item</p>
</div>

#### Enumeration Members

<a name="TreeItemCollapsibleState.None"></a><span class="ts" id=3031 data-target="#details-3031" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">None</span><span>: </span><span class="type-literal">0</span></span>
<div class="details collapse" id="details-3031">
<div class="comment"><p>Determines an item can be neither collapsed nor expanded. Implies it has no children.</p>
</div>
</div>

<a name="TreeItemCollapsibleState.Collapsed"></a><span class="ts" id=3032 data-target="#details-3032" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Collapsed</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-3032">
<div class="comment"><p>Determines an item is collapsed</p>
</div>
</div>

<a name="TreeItemCollapsibleState.Expanded"></a><span class="ts" id=3033 data-target="#details-3033" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Expanded</span><span>: </span><span class="type-literal">2</span></span>
<div class="details collapse" id="details-3033">
<div class="comment"><p>Determines an item is expanded</p>
</div>
</div>

## <a name="TreeItemLabel"></a><span class="code-item" id=3034>TreeItemLabel</span>

<div class="comment"><p>Label describing the <a href="#TreeItem">Tree item</a></p>
</div>

#### Properties

<a name="TreeItemLabel.highlights"></a><span class="ts" id=3036 data-target="#details-3036" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">highlights</span><span>?</span><span>: </span>Array&lt;[<span class="type-intrinsic">number</span>, <span class="type-intrinsic">number</span>]&gt;</span>
<div class="details collapse" id="details-3036">
<div class="comment"><p>Ranges in the label to highlight. A range is defined as a tuple of two number where the
first is the inclusive start index and the second the exclusive end index</p>
</div>
</div>

<a name="TreeItemLabel.label"></a><span class="ts" id=3035 data-target="#details-3035" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-3035">
<div class="comment"><p>A human-readable string describing the <a href="#TreeItem">Tree item</a>.</p>
</div>
</div>
