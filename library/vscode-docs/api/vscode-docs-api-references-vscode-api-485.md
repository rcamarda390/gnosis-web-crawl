---
title: "VS Code API: <a name=\"QuickPick\"></a><span class=\"code-item\" id=3203>QuickPick&lt;T&gt;</span> (cont. 5)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"QuickPick\"></a><span class=\"code-item\" id=3203>QuickPick&lt;T&gt;</span> (cont. 5)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-484.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-486.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="QuickPick"></a><span class="code-item" id=3203>QuickPick&lt;T&gt;</span> (cont. 5).

## <a name="QuickPick"></a><span class="code-item" id=3203>QuickPick&lt;T&gt;</span> (cont. 5)

<a name="QuickPick.matchOnDetail"></a><span class="ts" id=3216 data-target="#details-3216" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">matchOnDetail</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-3216">
<div class="comment"><p>Determines if the filter text should also be matched against the <a href="#QuickPickItem.detail">detail</a> of the items. Defaults to <code>false</code>.</p>
</div>
</div>

<a name="QuickPick.placeholder"></a><span class="ts" id=3206 data-target="#details-3206" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">placeholder</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-3206">
<div class="comment"><p>Optional placeholder text displayed in the filter text box when no value has been entered.</p>
</div>
</div>

<a name="QuickPick.prompt"></a><span class="ts" id=3207 data-target="#details-3207" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">prompt</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-3207">
<div class="comment"><p>Optional text that provides instructions or context to the user.</p>
<p>The prompt is displayed below the input box and above the list of items.</p>
</div>
</div>

<a name="QuickPick.selectedItems"></a><span class="ts" id=3220 data-target="#details-3220" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">selectedItems</span><span>: </span>readonly <span class="type-ref">T</span>[]</span>
<div class="details collapse" id="details-3220">
<div class="comment"><p>Selected items. This can be read and updated by the extension.</p>
</div>
</div>

## <a name="QuickPick"></a><span class="code-item" id=3203>QuickPick&lt;T&gt;</span> (cont. 6)

<a name="QuickPick.step"></a><span class="ts" id=3223 data-target="#details-3223" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">step</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-3223">
<div class="comment"><p>An optional current step count for multi-step input flows.</p>
</div>
</div>

<a name="QuickPick.title"></a><span class="ts" id=3222 data-target="#details-3222" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">title</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-3222">
<div class="comment"><p>An optional title for the input UI.</p>
</div>
</div>

<a name="QuickPick.totalSteps"></a><span class="ts" id=3224 data-target="#details-3224" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">totalSteps</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-3224">
<div class="comment"><p>An optional total step count for multi-step input flows.</p>
</div>
</div>

<a name="QuickPick.value"></a><span class="ts" id=3205 data-target="#details-3205" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-3205">
<div class="comment"><p>The current value of the filter text.</p>
</div>
</div>

#### Methods
