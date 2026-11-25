---
title: "VS Code API: window (cont. 12)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: window (cont. 12)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-73.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-75.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: window (cont. 12).

## window (cont. 12)

<a name="window.createOutputChannel"></a><span class="ts" id=2766 data-target="#details-2766" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">createOutputChannel</span><span>(</span><span class="ident">name</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">options</span><span>: </span>{log: <span class="type-literal">true</span>}<span>)</span><span>: </span><a class="type-ref" href="#LogOutputChannel">LogOutputChannel</a></span>
<div class="details collapse" id="details-2766">
<div class="comment"><p>Creates a new <a href="#LogOutputChannel">log output channel</a> with the given name.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">name</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>Human-readable string which will be used to represent the channel in the UI.</p>
</div></td></tr>
<tr><td><span class="ident">options</span><span>: </span>{log: <span class="type-literal">true</span>}</td><td><div class="comment"><p>Options for the log output channel.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#LogOutputChannel">LogOutputChannel</a></td><td><div class="comment"><p>A new log output channel.</p>
</div></td></tr>
</table>
</div>
</div>

## window (cont. 13)

<a name="window.createQuickPick"></a><span class="ts" id=2758 data-target="#details-2758" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">createQuickPick</span><span>&lt;</span>T extends <a class="type-ref" href="#QuickPickItem">QuickPickItem</a><span>&gt;</span><span>(</span><span>)</span><span>: </span><a class="type-ref" href="#QuickPick&amp;lt;T&amp;gt;">QuickPick</a>&lt;<span class="type-ref">T</span>&gt;</span>
<div class="details collapse" id="details-2758">
<div class="comment"><p>Creates a <a href="#QuickPick">QuickPick</a> to let the user pick an item from a list of items of type <code>T</code>.</p>
<p>Note that in many cases the more convenient <a href="#window.showQuickPick">window.showQuickPick</a> is easier to use.
<a href="#window.createQuickPick">window.createQuickPick</a> should be used when <a href="#window.showQuickPick">window.showQuickPick</a> does not offer
the required flexibility.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#QuickPick&amp;lt;T&amp;gt;">QuickPick</a>&lt;<span class="type-ref">T</span>&gt;</td><td><div class="comment"><p>A new <a href="#QuickPick">QuickPick</a>.</p>
</div></td></tr>
</table>
</div>
</div>
