---
title: "VS Code API: <a name=\"TimelineItem\"></a><span class=\"code-item\" id=3345>TimelineItem</span> (cont. 5)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TimelineItem\"></a><span class=\"code-item\" id=3345>TimelineItem</span> (cont. 5)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-660.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-662.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TimelineItem"></a><span class="code-item" id=3345>TimelineItem</span> (cont. 5).

## <a name="TimelineItem"></a><span class="code-item" id=3345>TimelineItem</span> (cont. 5)

<a name="TimelineItem.iconPath"></a><span class="ts" id=3356 data-target="#details-3356" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">iconPath</span><span>?</span><span>: </span><a class="type-ref" href="#IconPath">IconPath</a></span>
<div class="details collapse" id="details-3356">
<div class="comment"><p>The icon path or <a href="#ThemeIcon">ThemeIcon</a> for the timeline item.</p>
<p>When <a href="#TimelineItem.label">label</a> is <code>falsy</code> and <a href="#TimelineItem.resourceUri">resourceUri</a> is set,
the icon is derived from the current file icon theme when <code>iconPath</code> is <code>falsy</code> or set to
<a href="#ThemeIcon.File">ThemeIcon.File</a> or <a href="#ThemeIcon.Folder">ThemeIcon.Folder</a>.</p>
</div>
</div>

<a name="TimelineItem.id"></a><span class="ts" id=3355 data-target="#details-3355" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">id</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-3355">
<div class="comment"><p>Optional id for the timeline item. It must be unique across all the timeline items provided by its provider.</p>
<p>If not provided, the item is identified by its timestamp. Set an id when two items can have the same timestamp.</p>
</div>
</div>

<a name="TimelineItem.label"></a><span class="ts" id=3354 data-target="#details-3354" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">label</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-3354">
<div class="comment"><p>A human-readable string describing the timeline item. When <code>falsy</code>, it is derived from <a href="#TimelineItem.resourceUri">resourceUri</a>.</p>
</div>
</div>

## <a name="TimelineItem"></a><span class="code-item" id=3345>TimelineItem</span> (cont. 6)

<a name="TimelineItem.resourceUri"></a><span class="ts" id=3360 data-target="#details-3360" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">resourceUri</span><span>?</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></span>
<div class="details collapse" id="details-3360">
<div class="comment"><p>The <a href="#Uri">Uri</a> of the resource&#39;s content as of this item, for example a <code>git:</code> uri for a commit
or the uri of a saved version of a file.</p>
<p>When set, two selected items can be compared, including items from different providers.
Leave it <code>undefined</code> when the item does not represent a single version of a resource, for example
a commit in a folder or workspace timeline.</p>
<p>When <a href="#TimelineItem.label">label</a> is <code>falsy</code>, the item represents the resource itself, and all of
the following are derived from this property:</p>
<ul>
<li><strong>Label</strong>: Derived from the resource&#39;s file name.</li>
<li><strong>Icon</strong>: Derived from the current file icon theme when <a href="#TimelineItem.iconPath">iconPath</a> is <code>falsy</code>
or set to <a href="#ThemeIcon.File">ThemeIcon.File</a> or <a href="#ThemeIcon.Folder">ThemeIcon.Folder</a>.</li>
<li><strong>Decorations</strong>: The resource&#39;s <a href="#FileDecoration">file decorations</a> are shown.</li>
</ul>
<p>When <code>label</code> is set, the label, icon, and decorations are not derived from this property.</p>
</div>
</div>

<a name="TimelineItem.timestamp"></a><span class="ts" id=3353 data-target="#details-3353" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">timestamp</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-3353">
<div class="comment"><p>When the item occurred, in milliseconds since 1 January 1970 00:00:00 UTC.</p>
</div>
</div>
