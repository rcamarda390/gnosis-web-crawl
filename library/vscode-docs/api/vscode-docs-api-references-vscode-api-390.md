---
title: "VS Code API: <a name=\"LineCommentRule\"></a><span class=\"code-item\" id=1640>LineCommentRule</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"LineCommentRule\"></a><span class=\"code-item\" id=1640>LineCommentRule</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-389.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-391.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="LineCommentRule"></a><span class="code-item" id=1640>LineCommentRule</span>.

## <a name="LineCommentRule"></a><span class="code-item" id=1640>LineCommentRule</span>

<div class="comment"><p>Configuration for line comments.</p>
</div>

#### Properties

<a name="LineCommentRule.comment"></a><span class="ts" id=1641 data-target="#details-1641" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">comment</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-1641">
<div class="comment"><p>The line comment token, like <code>//</code></p>
</div>
</div>

<a name="LineCommentRule.noIndent"></a><span class="ts" id=1642 data-target="#details-1642" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">noIndent</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-1642">
<div class="comment"><p>Whether the comment token should not be indented and placed at the first column.
Defaults to false.</p>
</div>
</div>

## <a name="LinkedEditingRangeProvider"></a><span class="code-item" id=1550>LinkedEditingRangeProvider</span>

<div class="comment"><p>The linked editing range provider interface defines the contract between extensions and
the linked editing feature.</p>
</div>

#### Methods

<a name="LinkedEditingRangeProvider.provideLinkedEditingRanges"></a><span class="ts" id=1552 data-target="#details-1552" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">provideLinkedEditingRanges</span><span>(</span><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a>, <span class="ident">position</span><span>: </span><a class="type-ref" href="#Position">Position</a>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#LinkedEditingRanges">LinkedEditingRanges</a>&gt;</span>
<div class="details collapse" id="details-1552">
<div class="comment"><p>For a given position in a document, returns the range of the symbol at the position and all ranges
that have the same content. A change to one of the ranges can be applied to all other ranges if the new content
is valid. An optional word pattern can be returned with the result to describe valid contents.
If no result-specific word pattern is provided, the word pattern from the language configuration is used.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a></td><td><div class="comment"><p>The document in which the provider was invoked.</p>
</div></td></tr>
<tr><td><span class="ident">position</span><span>: </span><a class="type-ref" href="#Position">Position</a></td><td><div class="comment"><p>The position at which the provider was invoked.</p>
</div></td></tr>

## <a name="LinkedEditingRangeProvider"></a><span class="code-item" id=1550>LinkedEditingRangeProvider</span> (cont. 1)

<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#LinkedEditingRanges">LinkedEditingRanges</a>&gt;</td><td><div class="comment"><p>A list of ranges that can be edited together</p>
</div></td></tr>
</table>
</div>
</div>
