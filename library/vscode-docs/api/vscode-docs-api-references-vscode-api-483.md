---
title: "VS Code API: <a name=\"QuickPick\"></a><span class=\"code-item\" id=3203>QuickPick&lt;T&gt;</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"QuickPick\"></a><span class=\"code-item\" id=3203>QuickPick&lt;T&gt;</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-482.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-484.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="QuickPick"></a><span class="code-item" id=3203>QuickPick&lt;T&gt;</span> (cont. 1).

## <a name="QuickPick"></a><span class="code-item" id=3203>QuickPick&lt;T&gt;</span> (cont. 1)

<a name="QuickPick.onDidChangeSelection"></a><span class="ts" id=3221 data-target="#details-3221" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeSelection</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;readonly <span class="type-ref">T</span>[]&gt;</span>
<div class="details collapse" id="details-3221">
<div class="comment"><p>An event signaling when the selected items have changed.</p>
</div>
</div>

<a name="QuickPick.onDidChangeValue"></a><span class="ts" id=3208 data-target="#details-3208" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeValue</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<span class="type-intrinsic">string</span>&gt;</span>
<div class="details collapse" id="details-3208">
<div class="comment"><p>An event signaling when the value of the filter text has changed.</p>
</div>
</div>

<a name="QuickPick.onDidHide"></a><span class="ts" id=3232 data-target="#details-3232" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidHide</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-3232">
<div class="comment"><p>An event signaling when this input UI is hidden.</p>
<p>There are several reasons why this UI might have to be hidden and the extension will be notified
through <a href="#QuickInput.onDidHide">onDidHide</a>. Examples include: an explicit call to
<a href="#QuickInput.hide">hide</a>, the user pressing Esc, some other input UI opening, etc.</p>
</div>
</div>

## <a name="QuickPick"></a><span class="code-item" id=3203>QuickPick&lt;T&gt;</span> (cont. 2)

<a name="QuickPick.onDidTriggerButton"></a><span class="ts" id=3211 data-target="#details-3211" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidTriggerButton</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#QuickInputButton">QuickInputButton</a>&gt;</span>
<div class="details collapse" id="details-3211">
<div class="comment"><p>An event signaling when a button was triggered.</p>
<p>This event fires for buttons stored in the <a href="#QuickPick.buttons">buttons</a> array. This event does
not fire for buttons on a <a href="#QuickPickItem">QuickPickItem</a>.</p>
</div>
</div>

<a name="QuickPick.onDidTriggerItemButton"></a><span class="ts" id=3212 data-target="#details-3212" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidTriggerItemButton</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#QuickPickItemButtonEvent&amp;lt;T&amp;gt;">QuickPickItemButtonEvent</a>&lt;<span class="type-ref">T</span>&gt;&gt;</span>
<div class="details collapse" id="details-3212">
<div class="comment"><p>An event signaling when a button in a particular <a href="#QuickPickItem">QuickPickItem</a> was triggered.</p>
<p>This event does not fire for buttons in the title bar which are part of <a href="#QuickPick.buttons">buttons</a>.</p>
</div>
</div>

#### Properties

<a name="QuickPick.activeItems"></a><span class="ts" id=3218 data-target="#details-3218" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">activeItems</span><span>: </span>readonly <span class="type-ref">T</span>[]</span>
<div class="details collapse" id="details-3218">
<div class="comment"><p>Active items. This can be read and updated by the extension.</p>
</div>
</div>
