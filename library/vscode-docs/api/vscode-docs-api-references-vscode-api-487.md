---
title: "VS Code API: <a name=\"QuickPickItem\"></a><span class=\"code-item\" id=506>QuickPickItem</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"QuickPickItem\"></a><span class=\"code-item\" id=506>QuickPickItem</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-486.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-488.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="QuickPickItem"></a><span class="code-item" id=506>QuickPickItem</span>.

## <a name="QuickPickItem"></a><span class="code-item" id=506>QuickPickItem</span>

<div class="comment"><p>Represents an item that can be selected from a list of items.</p>
</div>

#### Properties

<a name="QuickPickItem.alwaysShow"></a><span class="ts" id=514 data-target="#details-514" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">alwaysShow</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-514">
<div class="comment"><p>Determines if this item is always shown, even when filtered out by the user&#39;s input.</p>
<p><strong>Note:</strong> This property is ignored when <a href="#QuickPickItem.kind">kind</a> is set to
<a href="#QuickPickItemKind.Separator">QuickPickItemKind.Separator</a>.</p>
</div>
</div>

<a name="QuickPickItem.buttons"></a><span class="ts" id=515 data-target="#details-515" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">buttons</span><span>?</span><span>: </span>readonly <a class="type-ref" href="#QuickInputButton">QuickInputButton</a>[]</span>
<div class="details collapse" id="details-515">
<div class="comment"><p>Optional buttons that will be rendered on this particular item.</p>
<p>These buttons will trigger an <a href="#QuickPickItemButtonEvent">QuickPickItemButtonEvent</a> when pressed. Buttons are only rendered
when using a quick pick created by the <a href="#window.createQuickPick">createQuickPick</a> API. Buttons are
not rendered when using the <a href="#window.showQuickPick">showQuickPick</a> API.</p>
<p><strong>Note:</strong> This property is ignored when <a href="#QuickPickItem.kind">kind</a> is set to
<a href="#QuickPickItemKind.Separator">QuickPickItemKind.Separator</a>.</p>
</div>
</div>

## <a name="QuickPickItem"></a><span class="code-item" id=506>QuickPickItem</span> (cont. 1)

<a name="QuickPickItem.description"></a><span class="ts" id=510 data-target="#details-510" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">description</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-510">
<div class="comment"><p>A human-readable string which is rendered less prominently in the same line.</p>
<p>Supports rendering of <a href="#ThemeIcon">theme icons</a> via the <code>$(&lt;name&gt;)</code>-syntax.</p>
<p><strong>Note:</strong> This property is ignored when <a href="#QuickPickItem.kind">kind</a> is set to
<a href="#QuickPickItemKind.Separator">QuickPickItemKind.Separator</a>.</p>
</div>
</div>

<a name="QuickPickItem.detail"></a><span class="ts" id=511 data-target="#details-511" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">detail</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-511">
<div class="comment"><p>A human-readable string which is rendered less prominently in a separate line.</p>
<p>Supports rendering of <a href="#ThemeIcon">theme icons</a> via the <code>$(&lt;name&gt;)</code>-syntax.</p>
<p><strong>Note:</strong> This property is ignored when <a href="#QuickPickItem.kind">kind</a> is set to
<a href="#QuickPickItemKind.Separator">QuickPickItemKind.Separator</a>.</p>
</div>
</div>

<a name="QuickPickItem.iconPath"></a><span class="ts" id=509 data-target="#details-509" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">iconPath</span><span>?</span><span>: </span><a class="type-ref" href="#IconPath">IconPath</a></span>
<div class="details collapse" id="details-509">
<div class="comment"><p>The icon for the item.</p>
</div>
</div>
