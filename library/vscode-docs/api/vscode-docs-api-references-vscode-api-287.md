---
title: "VS Code API: <a name=\"EvaluatableExpression\"></a><span class=\"code-item\" id=739>EvaluatableExpression</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"EvaluatableExpression\"></a><span class=\"code-item\" id=739>EvaluatableExpression</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-286.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-288.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="EvaluatableExpression"></a><span class="code-item" id=739>EvaluatableExpression</span>.

## <a name="EvaluatableExpression"></a><span class="code-item" id=739>EvaluatableExpression</span>

<div class="comment"><p>An EvaluatableExpression represents an expression in a document that can be evaluated by an active debugger or runtime.
The result of this evaluation is shown in a tooltip-like widget.
If only a range is specified, the expression will be extracted from the underlying document.
An optional expression can be used to override the extracted expression.
In this case the range is still used to highlight the range in the document.</p>
</div>

#### Constructors

<a name="EvaluatableExpression.EvaluatableExpression"></a><span class="ts" id=741 data-target="#details-741" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">EvaluatableExpression</span><span>(</span><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a>, <span class="ident">expression</span><span>?</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#EvaluatableExpression">EvaluatableExpression</a></span>
<div class="details collapse" id="details-741">
<div class="comment"><p>Creates a new evaluatable expression object.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a></td><td><div class="comment"><p>The range in the underlying document from which the evaluatable expression is extracted.</p>
</div></td></tr>
<tr><td><span class="ident">expression</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>If specified overrides the extracted expression.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#EvaluatableExpression">EvaluatableExpression</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

## <a name="EvaluatableExpression"></a><span class="code-item" id=739>EvaluatableExpression</span> (cont. 1)

<a name="EvaluatableExpression.expression"></a><span class="ts" id=745 data-target="#details-745" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">expression</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-745">
<div class="comment"><p>If specified the expression overrides the extracted expression.</p>
</div>
</div>

<a name="EvaluatableExpression.range"></a><span class="ts" id=744 data-target="#details-744" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a></span>
<div class="details collapse" id="details-744">
<div class="comment"><p>The range is used to extract the evaluatable expression from the underlying document and to highlight it.</p>
</div>
</div>

## <a name="EvaluatableExpressionProvider"></a><span class="code-item" id=746>EvaluatableExpressionProvider</span>

<div class="comment"><p>The evaluatable expression provider interface defines the contract between extensions and
the debug hover. In this contract the provider returns an evaluatable expression for a given position
in a document and the editor evaluates this expression in the active debug session and shows the result in a debug hover.</p>
</div>

#### Methods
