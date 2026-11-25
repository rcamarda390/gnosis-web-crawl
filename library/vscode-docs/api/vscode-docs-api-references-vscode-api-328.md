---
title: "VS Code API: <a name=\"FoldingRangeProvider\"></a><span class=\"code-item\" id=1449>FoldingRangeProvider</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"FoldingRangeProvider\"></a><span class=\"code-item\" id=1449>FoldingRangeProvider</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-327.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-329.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="FoldingRangeProvider"></a><span class="code-item" id=1449>FoldingRangeProvider</span>.

## <a name="FoldingRangeProvider"></a><span class="code-item" id=1449>FoldingRangeProvider</span>

<div class="comment"><p>The folding range provider interface defines the contract between extensions and
<a href="https://code.visualstudio.com/docs/editor/codebasics#_folding">Folding</a> in the editor.</p>
</div>

#### Events

<a name="FoldingRangeProvider.onDidChangeFoldingRanges"></a><span class="ts" id=1450 data-target="#details-1450" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeFoldingRanges</span><span>?</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-1450">
<div class="comment"><p>An optional event to signal that the folding ranges from this provider have changed.</p>
</div>
</div>

#### Methods

## <a name="FoldingRangeProvider"></a><span class="code-item" id=1449>FoldingRangeProvider</span> (cont. 1)

<a name="FoldingRangeProvider.provideFoldingRanges"></a><span class="ts" id=1452 data-target="#details-1452" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">provideFoldingRanges</span><span>(</span><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a>, <span class="ident">context</span><span>: </span><a class="type-ref" href="#FoldingContext">FoldingContext</a>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#FoldingRange">FoldingRange</a>[]&gt;</span>
<div class="details collapse" id="details-1452">
<div class="comment"><p>Returns a list of folding ranges or null and undefined if the provider
does not want to participate or was cancelled.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a></td><td><div class="comment"><p>The document in which the command was invoked.</p>
</div></td></tr>
<tr><td><span class="ident">context</span><span>: </span><a class="type-ref" href="#FoldingContext">FoldingContext</a></td><td><div class="comment"><p>Additional context information (for future use)</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#FoldingRange">FoldingRange</a>[]&gt;</td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="FormattingOptions"></a><span class="code-item" id=1154>FormattingOptions</span>

<div class="comment"><p>Value-object describing what options formatting should use.</p>
</div>

#### Properties

<a name="FormattingOptions.insertSpaces"></a><span class="ts" id=1156 data-target="#details-1156" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">insertSpaces</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-1156">
<div class="comment"><p>Prefer spaces over tabs.</p>
</div>
</div>

<a name="FormattingOptions.tabSize"></a><span class="ts" id=1155 data-target="#details-1155" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">tabSize</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-1155">
<div class="comment"><p>Size of a tab in spaces.</p>
</div>
</div>

## <a name="FunctionBreakpoint"></a><span class="code-item" id=4208>FunctionBreakpoint</span>

<div class="comment"><p>A breakpoint specified by a function name.</p>
</div>

#### Constructors
