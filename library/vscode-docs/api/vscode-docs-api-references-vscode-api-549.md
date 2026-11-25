---
title: "VS Code API: <a name=\"TabGroups\"></a><span class=\"code-item\" id=4779>TabGroups</span> (cont. 3)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TabGroups\"></a><span class=\"code-item\" id=4779>TabGroups</span> (cont. 3)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-548.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-550.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TabGroups"></a><span class="code-item" id=4779>TabGroups</span> (cont. 3).

## <a name="TabGroups"></a><span class="code-item" id=4779>TabGroups</span> (cont. 3)

<a name="TabGroups.close"></a><span class="ts" id=4788 data-target="#details-4788" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">close</span><span>(</span><span class="ident">tabGroup</span><span>: </span><a class="type-ref" href="#TabGroup">TabGroup</a> &#124; readonly <a class="type-ref" href="#TabGroup">TabGroup</a>[], <span class="ident">preserveFocus</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">boolean</span>&gt;</span>
<div class="details collapse" id="details-4788">
<div class="comment"><p>Closes the tab group. This makes the tab group object invalid and the tab group
should no longer be used for further actions.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">tabGroup</span><span>: </span><a class="type-ref" href="#TabGroup">TabGroup</a> &#124; readonly <a class="type-ref" href="#TabGroup">TabGroup</a>[]</td><td><div class="comment"><p>The tab group to close.</p>
</div></td></tr>
<tr><td><span class="ident">preserveFocus</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></td><td><div class="comment"><p>When <code>true</code> focus will remain in its current position.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">boolean</span>&gt;</td><td><div class="comment"><p>A promise that resolves to <code>true</code> when all tab groups have been closed.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="TabInputCustom"></a><span class="code-item" id=4727>TabInputCustom</span>

<div class="comment"><p>The tab represents a custom editor.</p>
</div>

#### Constructors

<a name="TabInputCustom.TabInputCustom"></a><span class="ts" id=4729 data-target="#details-4729" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">TabInputCustom</span><span>(</span><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a>, <span class="ident">viewType</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#TabInputCustom">TabInputCustom</a></span>
<div class="details collapse" id="details-4729">
<div class="comment"><p>Constructs a custom editor tab input.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>The uri of the tab.</p>
</div></td></tr>
<tr><td><span class="ident">viewType</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The viewtype of the custom editor.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#TabInputCustom">TabInputCustom</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

<a name="TabInputCustom.uri"></a><span class="ts" id=4732 data-target="#details-4732" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></span>
<div class="details collapse" id="details-4732">
<div class="comment"><p>The uri that the tab is representing.</p>
</div>
</div>

## <a name="TabInputCustom"></a><span class="code-item" id=4727>TabInputCustom</span> (cont. 1)

<a name="TabInputCustom.viewType"></a><span class="ts" id=4733 data-target="#details-4733" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">viewType</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4733">
<div class="comment"><p>The type of custom editor.</p>
</div>
</div>
