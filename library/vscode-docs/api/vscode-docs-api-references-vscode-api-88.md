---
title: "VS Code API: window (cont. 44)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: window (cont. 44)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-87.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-89.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: window (cont. 44).

## window (cont. 44)

<a name="window.showInformationMessage"></a><span class="ts" id=2678 data-target="#details-2678" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">showInformationMessage</span><span>&lt;</span>T extends <a class="type-ref" href="#MessageItem">MessageItem</a><span>&gt;</span><span>(</span><span class="ident">message</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">options</span><span>: </span><a class="type-ref" href="#MessageOptions">MessageOptions</a>, <span>...</span><span class="ident">items</span><span>: </span><span class="type-ref">T</span>[]<span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-ref">T</span>&gt;</span>
<div class="details collapse" id="details-2678">
<div class="comment"><p>Show an information message.</p>
<p><em>See also</em>
<a href="#window.showInformationMessage">showInformationMessage</a></p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">message</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The message to show.</p>
</div></td></tr>
<tr><td><span class="ident">options</span><span>: </span><a class="type-ref" href="#MessageOptions">MessageOptions</a></td><td><div class="comment"><p>Configures the behaviour of the message.</p>
</div></td></tr>
<tr><td><span>...</span><span class="ident">items</span><span>: </span><span class="type-ref">T</span>[]</td><td><div class="comment"><p>A set of items that will be rendered as actions in the message.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-ref">T</span>&gt;</td><td><div class="comment"><p>A thenable that resolves to the selected item or <code>undefined</code> when being dismissed.</p>
</div></td></tr>
</table>
</div>
</div>

## window (cont. 45)

<a name="window.showInputBox"></a><span class="ts" id=2754 data-target="#details-2754" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">showInputBox</span><span>(</span><span class="ident">options</span><span>?</span><span>: </span><a class="type-ref" href="#InputBoxOptions">InputBoxOptions</a>, <span class="ident">token</span><span>?</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">string</span>&gt;</span>
<div class="details collapse" id="details-2754">
<div class="comment"><p>Opens an input box to ask the user for input.</p>
<p>The returned value will be <code>undefined</code> if the input box was canceled (e.g., pressing ESC). Otherwise the
returned value will be the string typed by the user or an empty string if the user did not type
anything but dismissed the input box with OK.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">options</span><span>?</span><span>: </span><a class="type-ref" href="#InputBoxOptions">InputBoxOptions</a></td><td><div class="comment"><p>Configures the behavior of the input box.</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>?</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A token that can be used to signal cancellation.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">string</span>&gt;</td><td><div class="comment"><p>A thenable that resolves to a string the user provided or to <code>undefined</code> in case of dismissal.</p>
</div></td></tr>
</table>
</div>
</div>
