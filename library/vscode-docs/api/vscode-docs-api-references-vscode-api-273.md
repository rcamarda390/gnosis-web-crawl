---
title: "VS Code API: <a name=\"DocumentRangeFormattingEditProvider\"></a><span class=\"code-item\" id=1165>DocumentRangeFormattingEd"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"DocumentRangeFormattingEditProvider\"></a><span class=\"code-item\" id=1165>DocumentRangeFormattingEd."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-272.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-274.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="DocumentRangeFormattingEditProvider"></a><span class="code-item" id=1165>DocumentRangeFormattingEd.

## <a name="DocumentRangeFormattingEditProvider"></a><span class="code-item" id=1165>DocumentRangeFormattingEditProvider</span> (cont. 3)

<a name="DocumentRangeFormattingEditProvider.provideDocumentRangesFormattingEdits"></a><span class="ts" id=1173 data-target="#details-1173" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">provideDocumentRangesFormattingEdits</span><span>(</span><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a>, <span class="ident">ranges</span><span>: </span><a class="type-ref" href="#Range">Range</a>[], <span class="ident">options</span><span>: </span><a class="type-ref" href="#FormattingOptions">FormattingOptions</a>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#TextEdit">TextEdit</a>[]&gt;</span>
<div class="details collapse" id="details-1173">
<div class="comment"><p>Provide formatting edits for multiple ranges in a document.</p>
<p>This function is optional but allows a formatter to perform faster when formatting only modified ranges or when
formatting a large number of selections.</p>
<p>The given ranges are hints and providers can decide to format a smaller
or larger range. Often this is done by adjusting the start and end
of the range to full syntax nodes.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a></td><td><div class="comment"><p>The document in which the command was invoked.</p>
</div></td></tr>
<tr><td><span class="ident">ranges</span><span>: </span><a class="type-ref" href="#Range">Range</a>[]</td><td><div class="comment"><p>The ranges which should be formatted.</p>
</div></td></tr>

## <a name="DocumentRangeFormattingEditProvider"></a><span class="code-item" id=1165>DocumentRangeFormattingEditProvider</span> (cont. 4)

<tr><td><span class="ident">options</span><span>: </span><a class="type-ref" href="#FormattingOptions">FormattingOptions</a></td><td><div class="comment"><p>Options controlling formatting.</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#TextEdit">TextEdit</a>[]&gt;</td><td><div class="comment"><p>A set of text edits or a thenable that resolves to such. The lack of a result can be
signaled by returning <code>undefined</code>, <code>null</code>, or an empty array.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="DocumentRangeSemanticTokensProvider"></a><span class="code-item" id=1147>DocumentRangeSemanticTokensProvider</span>

<div class="comment"><p>The document range semantic tokens provider interface defines the contract between extensions and
semantic tokens.</p>
</div>

#### Events

<a name="DocumentRangeSemanticTokensProvider.onDidChangeSemanticTokens"></a><span class="ts" id=1148 data-target="#details-1148" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeSemanticTokens</span><span>?</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-1148">
<div class="comment"><p>An optional event to signal that the semantic tokens from this provider have changed.</p>
</div>
</div>

#### Methods
