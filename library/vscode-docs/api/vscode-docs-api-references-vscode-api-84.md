---
title: "VS Code API: window (cont. 36)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: window (cont. 36)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-83.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-85.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: window (cont. 36).

## window (cont. 36)

<a name="window.setStatusBarMessage"></a><span class="ts" id=2787 data-target="#details-2787" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">setStatusBarMessage</span><span>(</span><span class="ident">text</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#Disposable">Disposable</a></span>
<div class="details collapse" id="details-2787">
<div class="comment"><p>Set a message to the status bar. This is a short hand for the more powerful
status bar <a href="#window.createStatusBarItem">items</a>.</p>
<p><em>Note</em> that status bar messages stack and that they must be disposed when no
longer used.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">text</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The message to show, supports icon substitution as in status bar <a href="#StatusBarItem.text">items</a>.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Disposable">Disposable</a></td><td><div class="comment"><p>A disposable which hides the status bar message.</p>
</div></td></tr>
</table>
</div>
</div>

## window (cont. 37)

<a name="window.showErrorMessage"></a><span class="ts" id=2703 data-target="#details-2703" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">showErrorMessage</span><span>&lt;</span>T extends <span class="type-intrinsic">string</span><span>&gt;</span><span>(</span><span class="ident">message</span><span>: </span><span class="type-intrinsic">string</span>, <span>...</span><span class="ident">items</span><span>: </span><span class="type-ref">T</span>[]<span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-ref">T</span>&gt;</span>
<div class="details collapse" id="details-2703">
<div class="comment"><p>Show an error message.</p>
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
