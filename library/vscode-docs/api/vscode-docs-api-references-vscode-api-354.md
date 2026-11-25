---
title: "VS Code API: <a name=\"InputBox\"></a><span class=\"code-item\" id=3235>InputBox</span> (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"InputBox\"></a><span class=\"code-item\" id=3235>InputBox</span> (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-353.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-355.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="InputBox"></a><span class="code-item" id=3235>InputBox</span> (cont. 2).

## <a name="InputBox"></a><span class="code-item" id=3235>InputBox</span> (cont. 2)

<a name="InputBox.buttons"></a><span class="ts" id=3242 data-target="#details-3242" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">buttons</span><span>: </span>readonly <a class="type-ref" href="#QuickInputButton">QuickInputButton</a>[]</span>
<div class="details collapse" id="details-3242">
<div class="comment"><p>Buttons for actions in the UI.</p>
</div>
</div>

<a name="InputBox.enabled"></a><span class="ts" id=3249 data-target="#details-3249" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">enabled</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-3249">
<div class="comment"><p>Determines if the UI should allow for user input. Defaults to <code>true</code>.</p>
<p>Change this to <code>false</code>, for example, while validating user input or loading data for the next
step in user input.</p>
</div>
</div>

<a name="InputBox.ignoreFocusOut"></a><span class="ts" id=3251 data-target="#details-3251" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">ignoreFocusOut</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-3251">
<div class="comment"><p>Determines if the UI should stay open even when losing UI focus. Defaults to <code>false</code>.
This setting is ignored on iPad and is always <code>false</code>.</p>
</div>
</div>

<a name="InputBox.password"></a><span class="ts" id=3239 data-target="#details-3239" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">password</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-3239">
<div class="comment"><p>Determines if the input value should be hidden. Defaults to <code>false</code>.</p>
</div>
</div>

## <a name="InputBox"></a><span class="code-item" id=3235>InputBox</span> (cont. 3)

<a name="InputBox.placeholder"></a><span class="ts" id=3238 data-target="#details-3238" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">placeholder</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-3238">
<div class="comment"><p>Optional placeholder text shown when no value has been input.</p>
</div>
</div>

<a name="InputBox.prompt"></a><span class="ts" id=3244 data-target="#details-3244" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">prompt</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-3244">
<div class="comment"><p>An optional prompt text providing some ask or explanation to the user.</p>
</div>
</div>

<a name="InputBox.step"></a><span class="ts" id=3247 data-target="#details-3247" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">step</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-3247">
<div class="comment"><p>An optional current step count for multi-step input flows.</p>
</div>
</div>

<a name="InputBox.title"></a><span class="ts" id=3246 data-target="#details-3246" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">title</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-3246">
<div class="comment"><p>An optional title for the input UI.</p>
</div>
</div>
