---
title: "VS Code API: window (cont. 10)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: window (cont. 10)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-72.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-74.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: window (cont. 10).

## window (cont. 10)

<a name="window.createInputBox"></a><span class="ts" id=2761 data-target="#details-2761" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">createInputBox</span><span>(</span><span>)</span><span>: </span><a class="type-ref" href="#InputBox">InputBox</a></span>
<div class="details collapse" id="details-2761">
<div class="comment"><p>Creates a <a href="#InputBox">InputBox</a> to let the user enter some text input.</p>
<p>Note that in many cases the more convenient <a href="#window.showInputBox">window.showInputBox</a> is easier to use.
<a href="#window.createInputBox">window.createInputBox</a> should be used when <a href="#window.showInputBox">window.showInputBox</a> does not offer
the required flexibility.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#InputBox">InputBox</a></td><td><div class="comment"><p>A new <a href="#InputBox">InputBox</a>.</p>
</div></td></tr>
</table>
</div>
</div>

## window (cont. 11)

<a name="window.createOutputChannel"></a><span class="ts" id=2763 data-target="#details-2763" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">createOutputChannel</span><span>(</span><span class="ident">name</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">languageId</span><span>?</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#OutputChannel">OutputChannel</a></span>
<div class="details collapse" id="details-2763">
<div class="comment"><p>Creates a new <a href="#OutputChannel">output channel</a> with the given name and language id
If language id is not provided, then <strong>Log</strong> is used as default language id.</p>
<p>You can access the visible or active output channel as a <a href="#TextDocument">text document</a> from <a href="#window.visibleTextEditors">visible editors</a> or <a href="#window.activeTextEditor">active editor</a>
and use the language id to contribute language features like syntax coloring, code lens etc.,</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">name</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>Human-readable string which will be used to represent the channel in the UI.</p>
</div></td></tr>
<tr><td><span class="ident">languageId</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The identifier of the language associated with the channel.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#OutputChannel">OutputChannel</a></td><td><div class="comment"><p>A new output channel.</p>
</div></td></tr>
</table>
</div>
</div>
