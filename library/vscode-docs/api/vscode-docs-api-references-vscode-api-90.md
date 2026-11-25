---
title: "VS Code API: window (cont. 48)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: window (cont. 48)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-89.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-91.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: window (cont. 48).

## window (cont. 48)

<a name="window.showQuickPick"></a><span class="ts" id=2722 data-target="#details-2722" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">showQuickPick</span><span>(</span><span class="ident">items</span><span>: </span>readonly <span class="type-intrinsic">string</span>[] &#124; <span class="type-ref">Thenable</span>&lt;readonly <span class="type-intrinsic">string</span>[]&gt;, <span class="ident">options</span><span>: </span><a class="type-ref" href="#QuickPickOptions">QuickPickOptions</a> &#38; {canPickMany: <span class="type-literal">true</span>}, <span class="ident">token</span><span>?</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">string</span>[]&gt;</span>
<div class="details collapse" id="details-2722">
<div class="comment"><p>Shows a selection list allowing multiple selections.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">items</span><span>: </span>readonly <span class="type-intrinsic">string</span>[] &#124; <span class="type-ref">Thenable</span>&lt;readonly <span class="type-intrinsic">string</span>[]&gt;</td><td><div class="comment"><p>An array of strings, or a promise that resolves to an array of strings.</p>
</div></td></tr>
<tr><td><span class="ident">options</span><span>: </span><a class="type-ref" href="#QuickPickOptions">QuickPickOptions</a> &#38; {canPickMany: <span class="type-literal">true</span>}</td><td><div class="comment"><p>Configures the behavior of the selection list.</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>?</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A token that can be used to signal cancellation.</p>
</div></td></tr>

## window (cont. 49)

<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">string</span>[]&gt;</td><td><div class="comment"><p>A thenable that resolves to the selected items or <code>undefined</code>.</p>
</div></td></tr>
</table>
</div>
</div>
