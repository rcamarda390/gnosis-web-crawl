---
title: "VS Code API: <a name=\"InlineValueEvaluatableExpression\"></a><span class=\"code-item\" id=768>InlineValueEvaluatableExpress"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"InlineValueEvaluatableExpression\"></a><span class=\"code-item\" id=768>InlineValueEvaluatableExpress."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-348.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-350.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="InlineValueEvaluatableExpression"></a><span class="code-item" id=768>InlineValueEvaluatableExpress.

## <a name="InlineValueEvaluatableExpression"></a><span class="code-item" id=768>InlineValueEvaluatableExpression</span>

<div class="comment"><p>Provide an inline value through an expression evaluation.
If only a range is specified, the expression will be extracted from the underlying document.
An optional expression can be used to override the extracted expression.</p>
</div>

#### Constructors

<a name="InlineValueEvaluatableExpression.InlineValueEvaluatableExpression"></a><span class="ts" id=770 data-target="#details-770" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">InlineValueEvaluatableExpression</span><span>(</span><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a>, <span class="ident">expression</span><span>?</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#InlineValueEvaluatableExpression">InlineValueEvaluatableExpression</a></span>
<div class="details collapse" id="details-770">
<div class="comment"><p>Creates a new InlineValueEvaluatableExpression object.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a></td><td><div class="comment"><p>The range in the underlying document from which the evaluatable expression is extracted.</p>
</div></td></tr>
<tr><td><span class="ident">expression</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>If specified overrides the extracted expression.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#InlineValueEvaluatableExpression">InlineValueEvaluatableExpression</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

## <a name="InlineValueEvaluatableExpression"></a><span class="code-item" id=768>InlineValueEvaluatableExpression</span> (cont. 1)

<a name="InlineValueEvaluatableExpression.expression"></a><span class="ts" id=774 data-target="#details-774" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">expression</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-774">
<div class="comment"><p>If specified the expression overrides the extracted expression.</p>
</div>
</div>

<a name="InlineValueEvaluatableExpression.range"></a><span class="ts" id=773 data-target="#details-773" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a></span>
<div class="details collapse" id="details-773">
<div class="comment"><p>The document range for which the inline value applies.
The range is used to extract the evaluatable expression from the underlying document.</p>
</div>
</div>

## <a name="InlineValuesProvider"></a><span class="code-item" id=779>InlineValuesProvider</span>

<div class="comment"><p>The inline values provider interface defines the contract between extensions and the editor&#39;s debugger inline values feature.
In this contract the provider returns inline value information for a given document range
and the editor shows this information in the editor at the end of lines.</p>
</div>

#### Events

<a name="InlineValuesProvider.onDidChangeInlineValues"></a><span class="ts" id=780 data-target="#details-780" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeInlineValues</span><span>?</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-780">
<div class="comment"><p>An optional event to signal that inline values have changed.</p>
<p><em>See also</em>
<a href="#EventEmitter">EventEmitter</a></p>
</div>
</div>

#### Methods
