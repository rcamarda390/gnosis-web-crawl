---
title: "VS Code API: <a name=\"QuickInputButton\"></a><span class=\"code-item\" id=3263>QuickInputButton</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"QuickInputButton\"></a><span class=\"code-item\" id=3263>QuickInputButton</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-480.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-482.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="QuickInputButton"></a><span class="code-item" id=3263>QuickInputButton</span>.

## <a name="QuickInputButton"></a><span class="code-item" id=3263>QuickInputButton</span>

<div class="comment"><p>A button for an action in a <a href="#QuickPick">QuickPick</a> or <a href="#InputBox">InputBox</a>.</p>
</div>

#### Properties

<a name="QuickInputButton.iconPath"></a><span class="ts" id=3264 data-target="#details-3264" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">iconPath</span><span>: </span><a class="type-ref" href="#IconPath">IconPath</a></span>
<div class="details collapse" id="details-3264">
<div class="comment"><p>The icon for the button.</p>
</div>
</div>

<a name="QuickInputButton.location"></a><span class="ts" id=3266 data-target="#details-3266" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">location</span><span>?</span><span>: </span><a class="type-ref" href="#QuickInputButtonLocation">QuickInputButtonLocation</a></span>
<div class="details collapse" id="details-3266">
<div class="comment"><p>The location where the button should be rendered.</p>
<p>Defaults to <a href="#QuickInputButtonLocation.Title">QuickInputButtonLocation.Title</a>.</p>
<p><strong>Note:</strong> This property is ignored if the button was added to a <a href="#QuickPickItem">QuickPickItem</a>.</p>
</div>
</div>

## <a name="QuickInputButton"></a><span class="code-item" id=3263>QuickInputButton</span> (cont. 1)

<a name="QuickInputButton.toggle"></a><span class="ts" id=3267 data-target="#details-3267" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">toggle</span><span>?</span><span>: </span>{checked: <span class="type-intrinsic">boolean</span>}</span>
<div class="details collapse" id="details-3267">
<div class="comment"><p>When present, indicates that the button is a toggle button that can be checked or unchecked.</p>
</div>
<div class="signature variable-declaration-child">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td>checked: <span class="type-intrinsic">boolean</span></td><td><div class="comment"><p>Indicates whether the toggle button is currently checked.
This property will be updated when the button is toggled.</p>
</div></td></tr>
</table>
</div>
</div>

<a name="QuickInputButton.tooltip"></a><span class="ts" id=3265 data-target="#details-3265" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">tooltip</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-3265">
<div class="comment"><p>An optional tooltip displayed when hovering over the button.</p>
</div>
</div>

## <a name="QuickInputButtonLocation"></a><span class="code-item" id=3259>QuickInputButtonLocation</span>

<div class="comment"><p>Specifies the location where a <a href="#QuickInputButton">QuickInputButton</a> should be rendered.</p>
</div>

#### Enumeration Members

<a name="QuickInputButtonLocation.Title"></a><span class="ts" id=3260 data-target="#details-3260" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Title</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-3260">
<div class="comment"><p>The button is rendered in the title bar.</p>
</div>
</div>

<a name="QuickInputButtonLocation.Inline"></a><span class="ts" id=3261 data-target="#details-3261" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Inline</span><span>: </span><span class="type-literal">2</span></span>
<div class="details collapse" id="details-3261">
<div class="comment"><p>The button is rendered inline to the right of the input box.</p>
</div>
</div>

<a name="QuickInputButtonLocation.Input"></a><span class="ts" id=3262 data-target="#details-3262" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Input</span><span>: </span><span class="type-literal">3</span></span>
<div class="details collapse" id="details-3262">
<div class="comment"><p>The button is rendered at the far end inside the input box.</p>
</div>
</div>
