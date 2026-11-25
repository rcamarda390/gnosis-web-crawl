---
title: "VS Code API: <a name=\"TreeItem\"></a><span class=\"code-item\" id=3007>TreeItem</span> (cont. 6)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TreeItem\"></a><span class=\"code-item\" id=3007>TreeItem</span> (cont. 6)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-671.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-673.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TreeItem"></a><span class="code-item" id=3007>TreeItem</span> (cont. 6).

## <a name="TreeItem"></a><span class="code-item" id=3007>TreeItem</span> (cont. 6)

<a name="TreeItem.iconPath"></a><span class="ts" id=3017 data-target="#details-3017" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">iconPath</span><span>?</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#IconPath">IconPath</a></span>
<div class="details collapse" id="details-3017">
<div class="comment"><p>The icon path or <a href="#ThemeIcon">ThemeIcon</a> for the tree item.
When <code>falsy</code>, <a href="#ThemeIcon.Folder">Folder Theme Icon</a> is assigned, if item is collapsible otherwise <a href="#ThemeIcon.File">File Theme Icon</a>.
When a file or folder <a href="#ThemeIcon">ThemeIcon</a> is specified, icon is derived from the current file icon theme for the specified theme icon using <a href="#TreeItem.resourceUri">resourceUri</a> (if provided).</p>
</div>
</div>

<a name="TreeItem.id"></a><span class="ts" id=3016 data-target="#details-3016" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">id</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-3016">
<div class="comment"><p>Optional id for the tree item that has to be unique across tree. The id is used to preserve the selection and expansion state of the tree item.</p>
<p>If not provided, an id is generated using the tree item&#39;s label. <strong>Note</strong> that when labels change, ids will change and that selection and expansion state cannot be kept stable anymore.</p>
</div>
</div>

## <a name="TreeItem"></a><span class="code-item" id=3007>TreeItem</span> (cont. 7)

<a name="TreeItem.label"></a><span class="ts" id=3015 data-target="#details-3015" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">label</span><span>?</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#TreeItemLabel">TreeItemLabel</a></span>
<div class="details collapse" id="details-3015">
<div class="comment"><p>A human-readable string describing this item. When <code>falsy</code>, it is derived from <a href="#TreeItem.resourceUri">resourceUri</a>.</p>
</div>
</div>

<a name="TreeItem.resourceUri"></a><span class="ts" id=3019 data-target="#details-3019" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">resourceUri</span><span>?</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></span>
<div class="details collapse" id="details-3019">
<div class="comment"><p>A <a href="#Uri">Uri</a> representing the resource associated with this item.</p>
<p>When set, this property is used to automatically derive several item properties if they are not explicitly provided:</p>
<ul>
<li><strong>Label</strong>: Derived from the resource&#39;s file name when <a href="#TreeItem.label">label</a> is not provided.</li>
<li><strong>Description</strong>: Derived from the resource&#39;s path when <a href="#TreeItem.description">description</a> is set to <code>true</code>.</li>
<li><strong>Icon</strong>: Derived from the current file icon theme when <a href="#TreeItem.iconPath">iconPath</a> is set to
<a href="#ThemeIcon.File">ThemeIcon.File</a> or <a href="#ThemeIcon.Folder">ThemeIcon.Folder</a>.</li>
</ul>
</div>
</div>

## <a name="TreeItem"></a><span class="code-item" id=3007>TreeItem</span> (cont. 8)

<a name="TreeItem.tooltip"></a><span class="ts" id=3020 data-target="#details-3020" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">tooltip</span><span>?</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#MarkdownString">MarkdownString</a></span>
<div class="details collapse" id="details-3020">
<div class="comment"><p>The tooltip text when you hover over this item.</p>
</div>
</div>
