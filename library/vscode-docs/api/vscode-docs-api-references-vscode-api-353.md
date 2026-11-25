---
title: "VS Code API: <a name=\"InputBox\"></a><span class=\"code-item\" id=3235>InputBox</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"InputBox\"></a><span class=\"code-item\" id=3235>InputBox</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-352.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-354.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="InputBox"></a><span class="code-item" id=3235>InputBox</span>.

## <a name="InputBox"></a><span class="code-item" id=3235>InputBox</span>

<div class="comment"><p>A concrete <a href="#QuickInput">QuickInput</a> to let the user input a text value.</p>
<p>Note that in many cases the more convenient <a href="#window.showInputBox">window.showInputBox</a> is easier to use.
<a href="#window.createInputBox">window.createInputBox</a> should be used when <a href="#window.showInputBox">window.showInputBox</a> does not offer
the required flexibility.</p>
</div>

#### Events

<a name="InputBox.onDidAccept"></a><span class="ts" id=3241 data-target="#details-3241" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidAccept</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-3241">
<div class="comment"><p>An event signaling when the user indicated acceptance of the input value.</p>
</div>
</div>

<a name="InputBox.onDidChangeValue"></a><span class="ts" id=3240 data-target="#details-3240" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeValue</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<span class="type-intrinsic">string</span>&gt;</span>
<div class="details collapse" id="details-3240">
<div class="comment"><p>An event signaling when the value has changed.</p>
</div>
</div>

## <a name="InputBox"></a><span class="code-item" id=3235>InputBox</span> (cont. 1)

<a name="InputBox.onDidHide"></a><span class="ts" id=3256 data-target="#details-3256" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidHide</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-3256">
<div class="comment"><p>An event signaling when this input UI is hidden.</p>
<p>There are several reasons why this UI might have to be hidden and the extension will be notified
through <a href="#QuickInput.onDidHide">onDidHide</a>. Examples include: an explicit call to
<a href="#QuickInput.hide">hide</a>, the user pressing Esc, some other input UI opening, etc.</p>
</div>
</div>

<a name="InputBox.onDidTriggerButton"></a><span class="ts" id=3243 data-target="#details-3243" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidTriggerButton</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#QuickInputButton">QuickInputButton</a>&gt;</span>
<div class="details collapse" id="details-3243">
<div class="comment"><p>An event signaling when a button was triggered.</p>
</div>
</div>

#### Properties

<a name="InputBox.busy"></a><span class="ts" id=3250 data-target="#details-3250" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">busy</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-3250">
<div class="comment"><p>Determines if the UI should show a progress indicator. Defaults to <code>false</code>.</p>
<p>Change this to <code>true</code>, for example, while loading more data or validating user input.</p>
</div>
</div>
