---
title: "VS Code API: <a name=\"DocumentPasteEditProvider\"></a><span class=\"code-item\" id=1605>DocumentPasteEditProvider&lt;T&gt;<"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"DocumentPasteEditProvider\"></a><span class=\"code-item\" id=1605>DocumentPasteEditProvider&lt;T&gt;<."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-267.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-269.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="DocumentPasteEditProvider"></a><span class="code-item" id=1605>DocumentPasteEditProvider&lt;T&gt;<.

## <a name="DocumentPasteEditProvider"></a><span class="code-item" id=1605>DocumentPasteEditProvider&lt;T&gt;</span> (cont. 1)

<a name="DocumentPasteEditProvider.prepareDocumentPaste"></a><span class="ts" id=1608 data-target="#details-1608" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">prepareDocumentPaste</span><span>(</span><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a>, <span class="ident">ranges</span><span>: </span>readonly <a class="type-ref" href="#Range">Range</a>[], <span class="ident">dataTransfer</span><span>: </span><a class="type-ref" href="#DataTransfer">DataTransfer</a>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><span class="type-intrinsic">void</span> &#124; <span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-1608">
<div class="comment"><p>Optional method invoked after the user copies from a <a href="#TextEditor">text editor</a>.</p>
<p>This allows the provider to attach metadata about the copied text to the <a href="#DataTransfer">DataTransfer</a>. This data
transfer is then passed back to providers in <a href="#DocumentPasteEditProvider.provideDocumentPasteEdits">provideDocumentPasteEdits</a>.</p>
<p>Note that currently any changes to the <a href="#DataTransfer">DataTransfer</a> are isolated to the current editor window.
This means that any added metadata cannot be seen by other editor windows or by other applications.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a></td><td><div class="comment"><p>Text document where the copy took place.</p>
</div></td></tr>

## <a name="DocumentPasteEditProvider"></a><span class="code-item" id=1605>DocumentPasteEditProvider&lt;T&gt;</span> (cont. 2)

<tr><td><span class="ident">ranges</span><span>: </span>readonly <a class="type-ref" href="#Range">Range</a>[]</td><td><div class="comment"><p>Ranges being copied in <a href="#DocumentPasteEditProvider.prepareDocumentPaste.document">document</a>.</p>
</div></td></tr>
<tr><td><span class="ident">dataTransfer</span><span>: </span><a class="type-ref" href="#DataTransfer">DataTransfer</a></td><td><div class="comment"><p>The data transfer associated with the copy. You can store additional values on this for
later use in <a href="#DocumentPasteEditProvider.provideDocumentPasteEdits">provideDocumentPasteEdits</a>. This object is only valid for the duration of this method.</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span> &#124; <span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</td><td><div class="comment"><p>Optional thenable that resolves when all changes to the <code>dataTransfer</code> are complete.</p>
</div></td></tr>
</table>
</div>
</div>
