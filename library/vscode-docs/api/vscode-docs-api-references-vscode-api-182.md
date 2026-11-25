---
title: "VS Code API: <a name=\"CommentController\"></a><span class=\"code-item\" id=4354>CommentController</span> (cont. 3)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"CommentController\"></a><span class=\"code-item\" id=4354>CommentController</span> (cont. 3)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-181.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-183.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="CommentController"></a><span class="code-item" id=4354>CommentController</span> (cont. 3).

## <a name="CommentController"></a><span class="code-item" id=4354>CommentController</span> (cont. 3)

<a name="CommentController.dispose"></a><span class="ts" id=4370 data-target="#details-4370" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">dispose</span><span>(</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-4370">
<div class="comment"><p>Dispose this comment controller.</p>
<p>Once disposed, all <a href="#CommentThread">comment threads</a> created by this comment controller will also be removed from the editor
and Comments Panel.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="CommentingRangeProvider"></a><span class="code-item" id=4346>CommentingRangeProvider</span>

<div class="comment"><p>Commenting range provider for a <a href="#CommentController">comment controller</a>.</p>
</div>

#### Methods

<a name="CommentingRangeProvider.provideCommentingRanges"></a><span class="ts" id=4348 data-target="#details-4348" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">provideCommentingRanges</span><span>(</span><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#Range">Range</a>[] &#124; <a class="type-ref" href="#CommentingRanges">CommentingRanges</a>&gt;</span>
<div class="details collapse" id="details-4348">
<div class="comment"><p>Provide a list of ranges which allow new comment threads creation or null for a given document</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a></td><td><div class="comment"></div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"></div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#Range">Range</a>[] &#124; <a class="type-ref" href="#CommentingRanges">CommentingRanges</a>&gt;</td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="CommentingRanges"></a><span class="code-item" id=4343>CommentingRanges</span>

<div class="comment"><p>The ranges a CommentingRangeProvider enables commenting on.</p>
</div>

#### Properties

<a name="CommentingRanges.enableFileComments"></a><span class="ts" id=4344 data-target="#details-4344" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">enableFileComments</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-4344">
<div class="comment"><p>Enables comments to be added to a file without a specific range.</p>
</div>
</div>

<a name="CommentingRanges.ranges"></a><span class="ts" id=4345 data-target="#details-4345" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">ranges</span><span>?</span><span>: </span><a class="type-ref" href="#Range">Range</a>[]</span>
<div class="details collapse" id="details-4345">
<div class="comment"><p>The ranges which allow new comment threads creation.</p>
</div>
</div>
