---
title: "VS Code API: <a name=\"DocumentFormattingEditProvider\"></a><span class=\"code-item\" id=1159>DocumentFormattingEditProvider"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"DocumentFormattingEditProvider\"></a><span class=\"code-item\" id=1159>DocumentFormattingEditProvider."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-260.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-262.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="DocumentFormattingEditProvider"></a><span class="code-item" id=1159>DocumentFormattingEditProvider.

## <a name="DocumentFormattingEditProvider"></a><span class="code-item" id=1159>DocumentFormattingEditProvider</span> (cont. 1)

<a name="DocumentFormattingEditProvider.provideDocumentFormattingEdits"></a><span class="ts" id=1161 data-target="#details-1161" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">provideDocumentFormattingEdits</span><span>(</span><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a>, <span class="ident">options</span><span>: </span><a class="type-ref" href="#FormattingOptions">FormattingOptions</a>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#TextEdit">TextEdit</a>[]&gt;</span>
<div class="details collapse" id="details-1161">
<div class="comment"><p>Provide formatting edits for a whole document.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a></td><td><div class="comment"><p>The document in which the command was invoked.</p>
</div></td></tr>
<tr><td><span class="ident">options</span><span>: </span><a class="type-ref" href="#FormattingOptions">FormattingOptions</a></td><td><div class="comment"><p>Options controlling formatting.</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#TextEdit">TextEdit</a>[]&gt;</td><td><div class="comment"><p>A set of text edits or a thenable that resolves to such. The lack of a result can be

## <a name="DocumentFormattingEditProvider"></a><span class="code-item" id=1159>DocumentFormattingEditProvider</span> (cont. 2)

signaled by returning <code>undefined</code>, <code>null</code>, or an empty array.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="DocumentHighlight"></a><span class="code-item" id=791>DocumentHighlight</span>

<div class="comment"><p>A document highlight is a range inside a text document which deserves
special attention. Usually a document highlight is visualized by changing
the background color of its range.</p>
</div>

#### Constructors

<a name="DocumentHighlight.DocumentHighlight"></a><span class="ts" id=793 data-target="#details-793" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">DocumentHighlight</span><span>(</span><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a>, <span class="ident">kind</span><span>?</span><span>: </span><a class="type-ref" href="#DocumentHighlightKind">DocumentHighlightKind</a><span>)</span><span>: </span><a class="type-ref" href="#DocumentHighlight">DocumentHighlight</a></span>
<div class="details collapse" id="details-793">
<div class="comment"><p>Creates a new document highlight object.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a></td><td><div class="comment"><p>The range the highlight applies to.</p>
</div></td></tr>
<tr><td><span class="ident">kind</span><span>?</span><span>: </span><a class="type-ref" href="#DocumentHighlightKind">DocumentHighlightKind</a></td><td><div class="comment"><p>The highlight kind, default is <a href="#DocumentHighlightKind.Text">text</a>.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#DocumentHighlight">DocumentHighlight</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties
