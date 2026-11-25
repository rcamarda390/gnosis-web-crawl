---
title: "VS Code API: <a name=\"QuickInput\"></a><span class=\"code-item\" id=3189>QuickInput</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"QuickInput\"></a><span class=\"code-item\" id=3189>QuickInput</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-478.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-480.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="QuickInput"></a><span class="code-item" id=3189>QuickInput</span>.

## <a name="QuickInput"></a><span class="code-item" id=3189>QuickInput</span>

<div class="comment"><p>The base interface for all quick input types.</p>
<p>Quick input provides a unified way for extensions to interact with users through simple UI elements.
A quick input UI is initially not visible. After configuring it through its properties the extension
can make it visible by calling <a href="#QuickInput.show">show</a>.</p>
<p>There are several reasons why this UI might have to be hidden and the extension will be notified
through <a href="#QuickInput.onDidHide">onDidHide</a>. Examples include: an explicit call to
<a href="#QuickInput.hide">hide</a>, the user pressing Esc, some other input UI opening, etc.</p>
<p>A user pressing Enter or some other gesture implying acceptance of the current state does not
automatically hide this UI component. It is up to the extension to decide whether to accept the
user&#39;s input and if the UI should indeed be hidden through a call to <a href="#QuickInput.hide">hide</a>.</p>
<p>When the extension no longer needs this input UI, it should <a href="#QuickInput.dispose">dispose</a> it
to allow for freeing up any resources associated with it.</p>
<p>See <a href="#QuickPick">QuickPick</a> and <a href="#InputBox">InputBox</a> for concrete UIs.</p>
</div>

#### Events

<a name="QuickInput.onDidHide"></a><span class="ts" id=3200 data-target="#details-3200" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidHide</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-3200">
<div class="comment"><p>An event signaling when this input UI is hidden.</p>
<p>There are several reasons why this UI might have to be hidden and the extension will be notified
through <a href="#QuickInput.onDidHide">onDidHide</a>. Examples include: an explicit call to
<a href="#QuickInput.hide">hide</a>, the user pressing Esc, some other input UI opening, etc.</p>
</div>
</div>

## <a name="QuickInput"></a><span class="code-item" id=3189>QuickInput</span> (cont. 1)

#### Properties

<a name="QuickInput.busy"></a><span class="ts" id=3194 data-target="#details-3194" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">busy</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-3194">
<div class="comment"><p>Determines if the UI should show a progress indicator. Defaults to <code>false</code>.</p>
<p>Change this to <code>true</code>, for example, while loading more data or validating user input.</p>
</div>
</div>

<a name="QuickInput.enabled"></a><span class="ts" id=3193 data-target="#details-3193" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">enabled</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-3193">
<div class="comment"><p>Determines if the UI should allow for user input. Defaults to <code>true</code>.</p>
<p>Change this to <code>false</code>, for example, while validating user input or loading data for the next
step in user input.</p>
</div>
</div>

<a name="QuickInput.ignoreFocusOut"></a><span class="ts" id=3195 data-target="#details-3195" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">ignoreFocusOut</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-3195">
<div class="comment"><p>Determines if the UI should stay open even when losing UI focus. Defaults to <code>false</code>.
This setting is ignored on iPad and is always <code>false</code>.</p>
</div>
</div>
