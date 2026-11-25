---
title: "VS Code API: <a name=\"ViewBadge\"></a><span class=\"code-item\" id=2961>ViewBadge</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"ViewBadge\"></a><span class=\"code-item\" id=2961>ViewBadge</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-692.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-694.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="ViewBadge"></a><span class="code-item" id=2961>ViewBadge</span>.

## <a name="ViewBadge"></a><span class="code-item" id=2961>ViewBadge</span>

<div class="comment"><p>A badge presenting a value for a view</p>
</div>

#### Properties

<a name="ViewBadge.tooltip"></a><span class="ts" id=2962 data-target="#details-2962" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">tooltip</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-2962">
<div class="comment"><p>A label to present in tooltip for the badge.</p>
</div>
</div>

<a name="ViewBadge.value"></a><span class="ts" id=2963 data-target="#details-2963" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">value</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-2963">
<div class="comment"><p>The value to present in the badge.</p>
</div>
</div>

## <a name="ViewColumn"></a><span class="code-item" id=1827>ViewColumn</span>

<div class="comment"><p>Denotes a location of an editor in the window. Editors can be arranged in a grid
and each column represents one editor location in that grid by counting the editors
in order of their appearance.</p>
</div>

#### Enumeration Members

<a name="ViewColumn.Beside"></a><span class="ts" id=1829 data-target="#details-1829" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Beside</span><span>: </span><span class="type-literal">-2</span></span>
<div class="details collapse" id="details-1829">
<div class="comment"><p>A <em>symbolic</em> editor column representing the column to the side of the active one. This value
can be used when opening editors, but the <em>resolved</em> <a href="#TextEditor.viewColumn">viewColumn</a>-value
of editors will always be <code>One</code>, <code>Two</code>, <code>Three</code>,... or <code>undefined</code> but never <code>Beside</code>.</p>
</div>
</div>

<a name="ViewColumn.Active"></a><span class="ts" id=1828 data-target="#details-1828" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Active</span><span>: </span><span class="type-literal">-1</span></span>
<div class="details collapse" id="details-1828">
<div class="comment"><p>A <em>symbolic</em> editor column representing the currently active column. This value
can be used when opening editors, but the <em>resolved</em> <a href="#TextEditor.viewColumn">viewColumn</a>-value
of editors will always be <code>One</code>, <code>Two</code>, <code>Three</code>,... or <code>undefined</code> but never <code>Active</code>.</p>
</div>
</div>

<a name="ViewColumn.One"></a><span class="ts" id=1830 data-target="#details-1830" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">One</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-1830">
<div class="comment"><p>The first editor column.</p>
</div>
</div>
