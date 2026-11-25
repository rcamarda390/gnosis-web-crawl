---
title: "VS Code API: <a name=\"LanguageModelToolResultPart\"></a><span class=\"code-item\" id=5172>LanguageModelToolResultPart</span"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"LanguageModelToolResultPart\"></a><span class=\"code-item\" id=5172>LanguageModelToolResultPart</span."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-386.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-388.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="LanguageModelToolResultPart"></a><span class="code-item" id=5172>LanguageModelToolResultPart</span.

## <a name="LanguageModelToolResultPart"></a><span class="code-item" id=5172>LanguageModelToolResultPart</span> (cont. 1)

<a name="LanguageModelToolResultPart.callId"></a><span class="ts" id=5177 data-target="#details-5177" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">callId</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-5177">
<div class="comment"><p>The ID of the tool call.</p>
<p><em>Note</em> that this should match the <a href="#LanguageModelToolCallPart.callId">callId</a> of a tool call part.</p>
</div>
</div>

<a name="LanguageModelToolResultPart.content"></a><span class="ts" id=5178 data-target="#details-5178" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">content</span><span>: </span><span class="type-intrinsic">unknown</span>[]</span>
<div class="details collapse" id="details-5178">
<div class="comment"><p>The value of the tool result.</p>
</div>
</div>

## <a name="LanguageModelToolTokenizationOptions"></a><span class="code-item" id=5219>LanguageModelToolTokenizationOptions</span>

<div class="comment"><p>Options related to tokenization for a tool invocation.</p>
</div>

#### Properties

<a name="LanguageModelToolTokenizationOptions.tokenBudget"></a><span class="ts" id=5220 data-target="#details-5220" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">tokenBudget</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-5220">
<div class="comment"><p>If known, the maximum number of tokens the tool should emit in its result.</p>
</div>
</div>

#### Methods

## <a name="LanguageModelToolTokenizationOptions"></a><span class="code-item" id=5219>LanguageModelToolTokenizationOptions</span> (cont. 1)

<a name="LanguageModelToolTokenizationOptions.countTokens"></a><span class="ts" id=5222 data-target="#details-5222" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">countTokens</span><span>(</span><span class="ident">text</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">token</span><span>?</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">number</span>&gt;</span>
<div class="details collapse" id="details-5222">
<div class="comment"><p>Count the number of tokens in a message using the model specific tokenizer-logic.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">text</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>A string.</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>?</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>Optional cancellation token.  See <a href="#CancellationTokenSource">CancellationTokenSource</a> for how to create one.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">number</span>&gt;</td><td><div class="comment"><p>A thenable that resolves to the number of tokens.</p>
</div></td></tr>
</table>
</div>
</div>
