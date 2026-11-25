---
title: "VS Code API: <a name=\"QuickInputButtons\"></a><span class=\"code-item\" id=3270>QuickInputButtons</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"QuickInputButtons\"></a><span class=\"code-item\" id=3270>QuickInputButtons</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-481.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-483.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="QuickInputButtons"></a><span class="code-item" id=3270>QuickInputButtons</span>.

## <a name="QuickInputButtons"></a><span class="code-item" id=3270>QuickInputButtons</span>

<div class="comment"><p>Predefined buttons for <a href="#QuickPick">QuickPick</a> and <a href="#InputBox">InputBox</a>.</p>
</div>

#### Static

<a name="QuickInputButtons.Back"></a><span class="ts" id=3271 data-target="#details-3271" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Back</span><span>: </span><a class="type-ref" href="#QuickInputButton">QuickInputButton</a></span>
<div class="details collapse" id="details-3271">
<div class="comment"><p>A predefined back button for <a href="#QuickPick">QuickPick</a> and <a href="#InputBox">InputBox</a>.</p>
<p>This button should be used for consistency when a navigation back button is needed. It comes
with a predefined icon, tooltip, and location.</p>
</div>
</div>

## <a name="QuickPick"></a><span class="code-item" id=3203>QuickPick&lt;T&gt;</span>

<div class="comment"><p>A concrete <a href="#QuickInput">QuickInput</a> to let the user pick an item from a list of items of type <code>T</code>.</p>
<p>The items can be filtered through a filter text field and there is an option
<a href="#QuickPick.canSelectMany">canSelectMany</a> to allow for selecting multiple items.</p>
<p>Note that in many cases the more convenient <a href="#window.showQuickPick">window.showQuickPick</a> is easier to use.
<a href="#window.createQuickPick">window.createQuickPick</a> should be used when <a href="#window.showQuickPick">window.showQuickPick</a> does not offer
the required flexibility.</p>
</div>

#### Events

<a name="QuickPick.onDidAccept"></a><span class="ts" id=3209 data-target="#details-3209" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidAccept</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-3209">
<div class="comment"><p>An event signaling when the user indicated acceptance of the selected item(s).</p>
</div>
</div>

<a name="QuickPick.onDidChangeActive"></a><span class="ts" id=3219 data-target="#details-3219" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeActive</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;readonly <span class="type-ref">T</span>[]&gt;</span>
<div class="details collapse" id="details-3219">
<div class="comment"><p>An event signaling when the active items have changed.</p>
</div>
</div>
