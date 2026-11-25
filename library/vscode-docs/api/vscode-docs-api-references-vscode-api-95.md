---
title: "VS Code API: window (cont. 60)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: window (cont. 60)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-94.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-96.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: window (cont. 60).

## window (cont. 60)

<a name="window.showWarningMessage"></a><span class="ts" id=2684 data-target="#details-2684" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">showWarningMessage</span><span>&lt;</span>T extends <span class="type-intrinsic">string</span><span>&gt;</span><span>(</span><span class="ident">message</span><span>: </span><span class="type-intrinsic">string</span>, <span>...</span><span class="ident">items</span><span>: </span><span class="type-ref">T</span>[]<span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-ref">T</span>&gt;</span>
<div class="details collapse" id="details-2684">
<div class="comment"><p>Show a warning message.</p>
<p><em>See also</em>
<a href="#window.showInformationMessage">showInformationMessage</a></p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">message</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The message to show.</p>
</div></td></tr>
<tr><td><span>...</span><span class="ident">items</span><span>: </span><span class="type-ref">T</span>[]</td><td><div class="comment"><p>A set of items that will be rendered as actions in the message.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-ref">T</span>&gt;</td><td><div class="comment"><p>A thenable that resolves to the selected item or <code>undefined</code> when being dismissed.</p>
</div></td></tr>
</table>
</div>
</div>

## window (cont. 61)

<a name="window.showWarningMessage"></a><span class="ts" id=2688 data-target="#details-2688" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">showWarningMessage</span><span>&lt;</span>T extends <span class="type-intrinsic">string</span><span>&gt;</span><span>(</span><span class="ident">message</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">options</span><span>: </span><a class="type-ref" href="#MessageOptions">MessageOptions</a>, <span>...</span><span class="ident">items</span><span>: </span><span class="type-ref">T</span>[]<span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-ref">T</span>&gt;</span>
<div class="details collapse" id="details-2688">
<div class="comment"><p>Show a warning message.</p>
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
