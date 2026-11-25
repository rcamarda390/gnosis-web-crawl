---
title: "VS Code API: <a name=\"TextDocument\"></a><span class=\"code-item\" id=15>TextDocument</span> (cont. 11)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TextDocument\"></a><span class=\"code-item\" id=15>TextDocument</span> (cont. 11)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-629.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-631.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TextDocument"></a><span class="code-item" id=15>TextDocument</span> (cont. 11).

## <a name="TextDocument"></a><span class="code-item" id=15>TextDocument</span> (cont. 11)

<a name="TextDocument.validateRange"></a><span class="ts" id=47 data-target="#details-47" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">validateRange</span><span>(</span><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a><span>)</span><span>: </span><a class="type-ref" href="#Range">Range</a></span>
<div class="details collapse" id="details-47">
<div class="comment"><p>Ensure a range is completely contained in this document.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a></td><td><div class="comment"><p>A range.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Range">Range</a></td><td><div class="comment"><p>The given range or a new, adjusted range.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="TextDocumentChangeEvent"></a><span class="code-item" id=3286>TextDocumentChangeEvent</span>

<div class="comment"><p>An event describing a transactional <a href="#TextDocument">document</a> change.</p>
</div>

#### Properties

<a name="TextDocumentChangeEvent.contentChanges"></a><span class="ts" id=3288 data-target="#details-3288" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">contentChanges</span><span>: </span>readonly <a class="type-ref" href="#TextDocumentContentChangeEvent">TextDocumentContentChangeEvent</a>[]</span>
<div class="details collapse" id="details-3288">
<div class="comment"><p>An array of content changes.</p>
</div>
</div>

<a name="TextDocumentChangeEvent.document"></a><span class="ts" id=3287 data-target="#details-3287" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a></span>
<div class="details collapse" id="details-3287">
<div class="comment"><p>The affected document.</p>
</div>
</div>

<a name="TextDocumentChangeEvent.reason"></a><span class="ts" id=3289 data-target="#details-3289" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">reason</span><span>: </span><a class="type-ref" href="#TextDocumentChangeReason">TextDocumentChangeReason</a></span>
<div class="details collapse" id="details-3289">
<div class="comment"><p>The reason why the document was changed.
Is <code>undefined</code> if the reason is not known.</p>
</div>
</div>

## <a name="TextDocumentChangeReason"></a><span class="code-item" id=3283>TextDocumentChangeReason</span>

<div class="comment"><p>Reasons for why a text document has changed.</p>
</div>

#### Enumeration Members

<a name="TextDocumentChangeReason.Undo"></a><span class="ts" id=3284 data-target="#details-3284" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Undo</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-3284">
<div class="comment"><p>The text change is caused by an undo operation.</p>
</div>
</div>

<a name="TextDocumentChangeReason.Redo"></a><span class="ts" id=3285 data-target="#details-3285" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Redo</span><span>: </span><span class="type-literal">2</span></span>
<div class="details collapse" id="details-3285">
<div class="comment"><p>The text change is caused by an redo operation.</p>
</div>
</div>
