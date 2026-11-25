---
title: "VS Code API: <a name=\"QuickPick\"></a><span class=\"code-item\" id=3203>QuickPick&lt;T&gt;</span> (cont. 3)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"QuickPick\"></a><span class=\"code-item\" id=3203>QuickPick&lt;T&gt;</span> (cont. 3)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-483.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-485.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="QuickPick"></a><span class="code-item" id=3203>QuickPick&lt;T&gt;</span> (cont. 3).

## <a name="QuickPick"></a><span class="code-item" id=3203>QuickPick&lt;T&gt;</span> (cont. 3)

<a name="QuickPick.busy"></a><span class="ts" id=3226 data-target="#details-3226" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">busy</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-3226">
<div class="comment"><p>Determines if the UI should show a progress indicator. Defaults to <code>false</code>.</p>
<p>Change this to <code>true</code>, for example, while loading more data or validating user input.</p>
</div>
</div>

<a name="QuickPick.buttons"></a><span class="ts" id=3210 data-target="#details-3210" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">buttons</span><span>: </span>readonly <a class="type-ref" href="#QuickInputButton">QuickInputButton</a>[]</span>
<div class="details collapse" id="details-3210">
<div class="comment"><p>Buttons for actions in the UI.</p>
</div>
</div>

<a name="QuickPick.canSelectMany"></a><span class="ts" id=3214 data-target="#details-3214" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">canSelectMany</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-3214">
<div class="comment"><p>Determines if multiple items can be selected at the same time. Defaults to <code>false</code>.</p>
</div>
</div>

<a name="QuickPick.enabled"></a><span class="ts" id=3225 data-target="#details-3225" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">enabled</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-3225">
<div class="comment"><p>Determines if the UI should allow for user input. Defaults to <code>true</code>.</p>
<p>Change this to <code>false</code>, for example, while validating user input or loading data for the next
step in user input.</p>
</div>
</div>

## <a name="QuickPick"></a><span class="code-item" id=3203>QuickPick&lt;T&gt;</span> (cont. 4)

<a name="QuickPick.ignoreFocusOut"></a><span class="ts" id=3227 data-target="#details-3227" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">ignoreFocusOut</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-3227">
<div class="comment"><p>Determines if the UI should stay open even when losing UI focus. Defaults to <code>false</code>.
This setting is ignored on iPad and is always <code>false</code>.</p>
</div>
</div>

<a name="QuickPick.items"></a><span class="ts" id=3213 data-target="#details-3213" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">items</span><span>: </span>readonly <span class="type-ref">T</span>[]</span>
<div class="details collapse" id="details-3213">
<div class="comment"><p>Items to pick from. This can be read and updated by the extension.</p>
</div>
</div>

<a name="QuickPick.keepScrollPosition"></a><span class="ts" id=3217 data-target="#details-3217" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">keepScrollPosition</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-3217">
<div class="comment"><p>Determines if the scroll position is maintained when the quick pick items are updated. Defaults to <code>false</code>.</p>
</div>
</div>

<a name="QuickPick.matchOnDescription"></a><span class="ts" id=3215 data-target="#details-3215" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">matchOnDescription</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-3215">
<div class="comment"><p>Determines if the filter text should also be matched against the <a href="#QuickPickItem.description">description</a> of the items. Defaults to <code>false</code>.</p>
</div>
</div>
