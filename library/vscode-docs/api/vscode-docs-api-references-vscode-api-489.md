---
title: "VS Code API: <a name=\"QuickPickItemButtonEvent\"></a><span class=\"code-item\" id=3274>QuickPickItemButtonEvent&lt;T&gt;</s"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"QuickPickItemButtonEvent\"></a><span class=\"code-item\" id=3274>QuickPickItemButtonEvent&lt;T&gt;</s."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-488.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-490.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="QuickPickItemButtonEvent"></a><span class="code-item" id=3274>QuickPickItemButtonEvent&lt;T&gt;</s.

## <a name="QuickPickItemButtonEvent"></a><span class="code-item" id=3274>QuickPickItemButtonEvent&lt;T&gt;</span>

<div class="comment"><p>An event describing a button that was pressed on a <a href="#QuickPickItem">QuickPickItem</a>.</p>
</div>

#### Properties

<a name="QuickPickItemButtonEvent.button"></a><span class="ts" id=3276 data-target="#details-3276" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">button</span><span>: </span><a class="type-ref" href="#QuickInputButton">QuickInputButton</a></span>
<div class="details collapse" id="details-3276">
<div class="comment"><p>The button that was pressed.</p>
</div>
</div>

<a name="QuickPickItemButtonEvent.item"></a><span class="ts" id=3277 data-target="#details-3277" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">item</span><span>: </span><span class="type-ref">T</span></span>
<div class="details collapse" id="details-3277">
<div class="comment"><p>The item that the button belongs to.</p>
</div>
</div>

## <a name="QuickPickItemKind"></a><span class="code-item" id=503>QuickPickItemKind</span>

<div class="comment"><p>Defines the kind of <a href="#QuickPickItem">quick pick item</a>.</p>
</div>

#### Enumeration Members

<a name="QuickPickItemKind.Separator"></a><span class="ts" id=504 data-target="#details-504" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Separator</span><span>: </span><span class="type-literal">-1</span></span>
<div class="details collapse" id="details-504">
<div class="comment"><p>A separator item that provides a visual grouping.</p>
<p>When a <a href="#QuickPickItem">QuickPickItem</a> has a kind of <a href="#QuickPickItemKind.Separator">Separator</a>, the item is just a visual separator
and does not represent a selectable item. The only property that applies is
<a href="#QuickPickItem.label">label</a>. All other properties on <a href="#QuickPickItem">QuickPickItem</a> will be ignored
and have no effect.</p>
</div>
</div>

<a name="QuickPickItemKind.Default"></a><span class="ts" id=505 data-target="#details-505" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Default</span><span>: </span><span class="type-literal">0</span></span>
<div class="details collapse" id="details-505">
<div class="comment"><p>The default kind for an item that can be selected in the quick pick.</p>
</div>
</div>
