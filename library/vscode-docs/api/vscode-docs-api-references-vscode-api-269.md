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
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-268.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-270.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="DocumentPasteEditProvider"></a><span class="code-item" id=1605>DocumentPasteEditProvider&lt;T&gt;<.

## <a name="DocumentPasteEditProvider"></a><span class="code-item" id=1605>DocumentPasteEditProvider&lt;T&gt;</span> (cont. 3)

<a name="DocumentPasteEditProvider.provideDocumentPasteEdits"></a><span class="ts" id=1614 data-target="#details-1614" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">provideDocumentPasteEdits</span><span>(</span><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a>, <span class="ident">ranges</span><span>: </span>readonly <a class="type-ref" href="#Range">Range</a>[], <span class="ident">dataTransfer</span><span>: </span><a class="type-ref" href="#DataTransfer">DataTransfer</a>, <span class="ident">context</span><span>: </span><a class="type-ref" href="#DocumentPasteEditContext">DocumentPasteEditContext</a>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<span class="type-ref">T</span>[]&gt;</span>
<div class="details collapse" id="details-1614">
<div class="comment"><p>Invoked before the user pastes into a <a href="#TextEditor">text editor</a>.</p>
<p>Returned edits can replace the standard pasting behavior.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a></td><td><div class="comment"><p>Document being pasted into</p>
</div></td></tr>
<tr><td><span class="ident">ranges</span><span>: </span>readonly <a class="type-ref" href="#Range">Range</a>[]</td><td><div class="comment"><p>Range in the <a href="#DocumentPasteEditProvider.provideDocumentPasteEdits.document">document</a> to paste into.</p>
</div></td></tr>

## <a name="DocumentPasteEditProvider"></a><span class="code-item" id=1605>DocumentPasteEditProvider&lt;T&gt;</span> (cont. 4)

<tr><td><span class="ident">dataTransfer</span><span>: </span><a class="type-ref" href="#DataTransfer">DataTransfer</a></td><td><div class="comment"><p>The <a href="#DataTransfer">data transfer</a> associated with the paste. This object is only
valid for the duration of the paste operation.</p>
</div></td></tr>
<tr><td><span class="ident">context</span><span>: </span><a class="type-ref" href="#DocumentPasteEditContext">DocumentPasteEditContext</a></td><td><div class="comment"><p>Additional context for the paste.</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<span class="type-ref">T</span>[]&gt;</td><td><div class="comment"><p>Set of potential <a href="#DocumentPasteEdit">edits</a> that can apply the paste. Only a single returned
<a href="#DocumentPasteEdit">DocumentPasteEdit</a> is applied at a time. If multiple edits are returned from all providers, then
the first is automatically applied and a widget is shown that lets the user switch to the other edits.</p>
</div></td></tr>
</table>
</div>
</div>
