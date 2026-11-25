---
title: "VS Code API: <a name=\"TextDocumentWillSaveEvent\"></a><span class=\"code-item\" id=3294>TextDocumentWillSaveEvent</span> (c"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TextDocumentWillSaveEvent\"></a><span class=\"code-item\" id=3294>TextDocumentWillSaveEvent</span> (c."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-634.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-636.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TextDocumentWillSaveEvent"></a><span class="code-item" id=3294>TextDocumentWillSaveEvent</span> (c.

## <a name="TextDocumentWillSaveEvent"></a><span class="code-item" id=3294>TextDocumentWillSaveEvent</span> (cont. 3)

<a name="TextDocumentWillSaveEvent.waitUntil"></a><span class="ts" id=3300 data-target="#details-3300" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">waitUntil</span><span>(</span><span class="ident">thenable</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">any</span>&gt;<span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-3300">
<div class="comment"><p>Allows to pause the event loop until the provided thenable resolved.</p>
<p><em>Note:</em> This function can only be called during event dispatch.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">thenable</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">any</span>&gt;</td><td><div class="comment"><p>A thenable that delays saving.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="TextEdit"></a><span class="code-item" id=892>TextEdit</span>

<div class="comment"><p>A text edit represents edits that should be applied
to a document.</p>
</div>

#### Static

<a name="TextEdit.delete"></a><span class="ts" id=902 data-target="#details-902" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">delete</span><span>(</span><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a><span>)</span><span>: </span><a class="type-ref" href="#TextEdit">TextEdit</a></span>
<div class="details collapse" id="details-902">
<div class="comment"><p>Utility to create a delete edit.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a></td><td><div class="comment"><p>A range.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#TextEdit">TextEdit</a></td><td><div class="comment"><p>A new text edit object.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="TextEdit"></a><span class="code-item" id=892>TextEdit</span> (cont. 1)

<a name="TextEdit.insert"></a><span class="ts" id=898 data-target="#details-898" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">insert</span><span>(</span><span class="ident">position</span><span>: </span><a class="type-ref" href="#Position">Position</a>, <span class="ident">newText</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#TextEdit">TextEdit</a></span>
<div class="details collapse" id="details-898">
<div class="comment"><p>Utility to create an insert edit.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">position</span><span>: </span><a class="type-ref" href="#Position">Position</a></td><td><div class="comment"><p>A position, will become an empty range.</p>
</div></td></tr>
<tr><td><span class="ident">newText</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>A string.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#TextEdit">TextEdit</a></td><td><div class="comment"><p>A new text edit object.</p>
</div></td></tr>
</table>
</div>
</div>
