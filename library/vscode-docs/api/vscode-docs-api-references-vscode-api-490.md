---
title: "VS Code API: <a name=\"QuickPickOptions\"></a><span class=\"code-item\" id=516>QuickPickOptions</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"QuickPickOptions\"></a><span class=\"code-item\" id=516>QuickPickOptions</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-489.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-491.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="QuickPickOptions"></a><span class="code-item" id=516>QuickPickOptions</span>.

## <a name="QuickPickOptions"></a><span class="code-item" id=516>QuickPickOptions</span>

<div class="comment"><p>Options to configure the behavior of the quick pick UI.</p>
</div>

#### Events

<a name="QuickPickOptions.onDidSelectItem"></a><span class="ts" id=525 data-target="#details-525" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidSelectItem</span><span>(</span><span class="ident">item</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#QuickPickItem">QuickPickItem</a><span>)</span><span>: </span><span class="type-intrinsic">any</span></span>
<div class="details collapse" id="details-525">
<div class="comment"><p>An optional function that is invoked whenever an item is selected.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">item</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#QuickPickItem">QuickPickItem</a></td><td><div class="comment"></div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">any</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

<a name="QuickPickOptions.canPickMany"></a><span class="ts" id=523 data-target="#details-523" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">canPickMany</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-523">
<div class="comment"><p>Determines if the picker allows multiple selections. When <code>true</code>, the result is an array of picks.</p>
</div>
</div>

## <a name="QuickPickOptions"></a><span class="code-item" id=516>QuickPickOptions</span> (cont. 1)

<a name="QuickPickOptions.ignoreFocusOut"></a><span class="ts" id=522 data-target="#details-522" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">ignoreFocusOut</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-522">
<div class="comment"><p>Set to <code>true</code> to keep the picker open when focus moves to another part of the editor or to another window.
This setting is ignored on iPad and is always <code>false</code>.</p>
</div>
</div>

<a name="QuickPickOptions.matchOnDescription"></a><span class="ts" id=518 data-target="#details-518" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">matchOnDescription</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-518">
<div class="comment"><p>Determines if the <a href="#QuickPickItem.description">description</a> should be included when filtering items. Defaults to <code>false</code>.</p>
</div>
</div>

<a name="QuickPickOptions.matchOnDetail"></a><span class="ts" id=519 data-target="#details-519" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">matchOnDetail</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-519">
<div class="comment"><p>Determines if the <a href="#QuickPickItem.detail">detail</a> should be included when filtering items. Defaults to <code>false</code>.</p>
</div>
</div>
