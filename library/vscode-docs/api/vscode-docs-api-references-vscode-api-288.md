---
title: "VS Code API: <a name=\"EvaluatableExpressionProvider\"></a><span class=\"code-item\" id=746>EvaluatableExpressionProvider</s"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"EvaluatableExpressionProvider\"></a><span class=\"code-item\" id=746>EvaluatableExpressionProvider</s."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-287.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-289.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="EvaluatableExpressionProvider"></a><span class="code-item" id=746>EvaluatableExpressionProvider</s.

## <a name="EvaluatableExpressionProvider"></a><span class="code-item" id=746>EvaluatableExpressionProvider</span> (cont. 1)

<a name="EvaluatableExpressionProvider.provideEvaluatableExpression"></a><span class="ts" id=748 data-target="#details-748" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">provideEvaluatableExpression</span><span>(</span><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a>, <span class="ident">position</span><span>: </span><a class="type-ref" href="#Position">Position</a>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#EvaluatableExpression">EvaluatableExpression</a>&gt;</span>
<div class="details collapse" id="details-748">
<div class="comment"><p>Provide an evaluatable expression for the given document and position.
The editor will evaluate this expression in the active debug session and will show the result in the debug hover.
The expression can be implicitly specified by the range in the underlying document or by explicitly returning an expression.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a></td><td><div class="comment"><p>The document for which the debug hover is about to appear.</p>
</div></td></tr>
<tr><td><span class="ident">position</span><span>: </span><a class="type-ref" href="#Position">Position</a></td><td><div class="comment"><p>The line and character position in the document where the debug hover is about to appear.</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token.</p>
</div></td></tr>

## <a name="EvaluatableExpressionProvider"></a><span class="code-item" id=746>EvaluatableExpressionProvider</span> (cont. 2)

<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#EvaluatableExpression">EvaluatableExpression</a>&gt;</td><td><div class="comment"><p>An EvaluatableExpression or a thenable that resolves to such. The lack of a result can be
signaled by returning <code>undefined</code> or <code>null</code>.</p>
</div></td></tr>
</table>
</div>
</div>
