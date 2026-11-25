---
title: "VS Code API: <a name=\"QuickPickItem\"></a><span class=\"code-item\" id=506>QuickPickItem</span> (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"QuickPickItem\"></a><span class=\"code-item\" id=506>QuickPickItem</span> (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-487.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-489.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="QuickPickItem"></a><span class="code-item" id=506>QuickPickItem</span> (cont. 2).

## <a name="QuickPickItem"></a><span class="code-item" id=506>QuickPickItem</span> (cont. 2)

<a name="QuickPickItem.kind"></a><span class="ts" id=508 data-target="#details-508" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">kind</span><span>?</span><span>: </span><a class="type-ref" href="#QuickPickItemKind">QuickPickItemKind</a></span>
<div class="details collapse" id="details-508">
<div class="comment"><p>The kind of this item that determines how it is rendered in the quick pick.</p>
<p>When not specified, the default is <a href="#QuickPickItemKind.Default">QuickPickItemKind.Default</a>.</p>
</div>
</div>

<a name="QuickPickItem.label"></a><span class="ts" id=507 data-target="#details-507" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-507">
<div class="comment"><p>A human-readable string which is rendered prominently.</p>
<p>Supports rendering of <a href="#ThemeIcon">theme icons</a> via the <code>$(&lt;name&gt;)</code>-syntax.</p>
<p><strong>Note:</strong> When <a href="#QuickPickItem.kind">kind</a> is set to <a href="#QuickPickItemKind.Default">QuickPickItemKind.Default</a> (so a regular
item instead of a separator), it supports rendering of <a href="#ThemeIcon">theme icons</a> via the
<code>$(&lt;name&gt;)</code>-syntax.</p>
</div>
</div>

## <a name="QuickPickItem"></a><span class="code-item" id=506>QuickPickItem</span> (cont. 3)

<a name="QuickPickItem.picked"></a><span class="ts" id=513 data-target="#details-513" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">picked</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-513">
<div class="comment"><p>Optional flag indicating if this item is initially selected.</p>
<p>This is only honored when using the <a href="#window.showQuickPick">showQuickPick</a> API. To do the same
thing with the <a href="#window.createQuickPick">createQuickPick</a> API, simply set the
<a href="#QuickPick.selectedItems">selectedItems</a> to the items you want selected initially.</p>
<p><strong>Note:</strong> This is only honored when the picker allows multiple selections.</p>
<p><em>See also</em>
<a href="#QuickPickOptions.canPickMany">QuickPickOptions.canPickMany</a></p>
<p><strong>Note:</strong> This property is ignored when <a href="#QuickPickItem.kind">kind</a> is set to
<a href="#QuickPickItemKind.Separator">QuickPickItemKind.Separator</a>.</p>
</div>
</div>

## <a name="QuickPickItem"></a><span class="code-item" id=506>QuickPickItem</span> (cont. 4)

<a name="QuickPickItem.resourceUri"></a><span class="ts" id=512 data-target="#details-512" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">resourceUri</span><span>?</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></span>
<div class="details collapse" id="details-512">
<div class="comment"><p>A <a href="#Uri">Uri</a> representing the resource associated with this item.</p>
<p>When set, this property is used to automatically derive several item properties if they are not explicitly provided:</p>
<ul>
<li><strong>Label</strong>: Derived from the resource&#39;s file name when <a href="#QuickPickItem.label">label</a> is not provided or is empty.</li>
<li><strong>Description</strong>: Derived from the resource&#39;s path when <a href="#QuickPickItem.description">description</a> is not provided or is empty.</li>
<li><strong>Icon</strong>: Derived from the current file icon theme when <a href="#QuickPickItem.iconPath">iconPath</a> is set to
<a href="#ThemeIcon.File">ThemeIcon.File</a> or <a href="#ThemeIcon.Folder">ThemeIcon.Folder</a>.</li>
</ul>
</div>
</div>
