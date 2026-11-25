---
title: "VS Code API: window (cont. 53)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: window (cont. 53)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-91.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-93.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: window (cont. 53).

## window (cont. 53)

<tr><td><span class="ident">token</span><span>?</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A token that can be used to signal cancellation.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-ref">T</span>[]&gt;</td><td><div class="comment"><p>A thenable that resolves to the selected items or <code>undefined</code>.</p>
</div></td></tr>
</table>
</div>
</div>

## window (cont. 54)

<a name="window.showQuickPick"></a><span class="ts" id=2739 data-target="#details-2739" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">showQuickPick</span><span>&lt;</span>T extends <a class="type-ref" href="#QuickPickItem">QuickPickItem</a><span>&gt;</span><span>(</span><span class="ident">items</span><span>: </span>readonly <span class="type-ref">T</span>[] &#124; <span class="type-ref">Thenable</span>&lt;readonly <span class="type-ref">T</span>[]&gt;, <span class="ident">options</span><span>?</span><span>: </span><a class="type-ref" href="#QuickPickOptions">QuickPickOptions</a>, <span class="ident">token</span><span>?</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-ref">T</span>&gt;</span>
<div class="details collapse" id="details-2739">
<div class="comment"><p>Shows a selection list.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">items</span><span>: </span>readonly <span class="type-ref">T</span>[] &#124; <span class="type-ref">Thenable</span>&lt;readonly <span class="type-ref">T</span>[]&gt;</td><td><div class="comment"><p>An array of items, or a promise that resolves to an array of items.</p>
</div></td></tr>
<tr><td><span class="ident">options</span><span>?</span><span>: </span><a class="type-ref" href="#QuickPickOptions">QuickPickOptions</a></td><td><div class="comment"><p>Configures the behavior of the selection list.</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>?</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A token that can be used to signal cancellation.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>

## window (cont. 55)

<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-ref">T</span>&gt;</td><td><div class="comment"><p>A thenable that resolves to the selected item or <code>undefined</code>.</p>
</div></td></tr>
</table>
</div>
</div>

<a name="window.showSaveDialog"></a><span class="ts" id=2751 data-target="#details-2751" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">showSaveDialog</span><span>(</span><span class="ident">options</span><span>?</span><span>: </span><a class="type-ref" href="#SaveDialogOptions">SaveDialogOptions</a><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#Uri">Uri</a>&gt;</span>
<div class="details collapse" id="details-2751">
<div class="comment"><p>Shows a file save dialog to the user which allows to select a file
for saving-purposes.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">options</span><span>?</span><span>: </span><a class="type-ref" href="#SaveDialogOptions">SaveDialogOptions</a></td><td><div class="comment"><p>Options that control the dialog.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#Uri">Uri</a>&gt;</td><td><div class="comment"><p>A promise that resolves to the selected resource or <code>undefined</code>.</p>
</div></td></tr>
</table>
</div>
</div>
