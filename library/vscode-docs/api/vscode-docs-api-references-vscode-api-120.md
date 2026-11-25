---
title: "VS Code API: workspace (cont. 46)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: workspace (cont. 46)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-119.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-121.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: workspace (cont. 46).

## workspace (cont. 46)

<a name="workspace.openTextDocument"></a><span class="ts" id=3433 data-target="#details-3433" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">openTextDocument</span><span>(</span><span class="ident">path</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">options</span><span>?</span><span>: </span>{encoding: <span class="type-intrinsic">string</span>}<span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#TextDocument">TextDocument</a>&gt;</span>
<div class="details collapse" id="details-3433">
<div class="comment"><p>A short-hand for <code>openTextDocument(Uri.file(path))</code>.</p>
<p><em>See also</em>
<a href="#workspace.openTextDocument">workspace.openTextDocument</a></p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">path</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>A path of a file on disk.</p>
</div></td></tr>
<tr><td><span class="ident">options</span><span>?</span><span>: </span>{encoding: <span class="type-intrinsic">string</span>}</td><td><div class="comment"></div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#TextDocument">TextDocument</a>&gt;</td><td><div class="comment"><p>A promise that resolves to a <a href="#TextDocument">document</a>.</p>
</div></td></tr>
</table>
</div>
</div>

## workspace (cont. 47)

<a name="workspace.openTextDocument"></a><span class="ts" id=3438 data-target="#details-3438" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">openTextDocument</span><span>(</span><span class="ident">options</span><span>?</span><span>: </span>{content: <span class="type-intrinsic">string</span>, encoding: <span class="type-intrinsic">string</span>, language: <span class="type-intrinsic">string</span>}<span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#TextDocument">TextDocument</a>&gt;</span>
<div class="details collapse" id="details-3438">
<div class="comment"><p>Opens an untitled text document. The editor will prompt the user for a file
path when the document is to be saved. The <code>options</code> parameter allows to
specify the <em>language</em> and/or the <em>content</em> of the document.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">options</span><span>?</span><span>: </span>{content: <span class="type-intrinsic">string</span>, encoding: <span class="type-intrinsic">string</span>, language: <span class="type-intrinsic">string</span>}</td><td><div class="comment"><p>Options to control how the document will be created.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#TextDocument">TextDocument</a>&gt;</td><td><div class="comment"><p>A promise that resolves to a <a href="#TextDocument">document</a>.</p>
</div></td></tr>
</table>
</div>
</div>
