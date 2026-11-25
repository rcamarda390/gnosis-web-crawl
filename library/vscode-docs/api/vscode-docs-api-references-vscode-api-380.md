---
title: "VS Code API: <a name=\"LanguageModelPromptTsxPart\"></a><span class=\"code-item\" id=5184>LanguageModelPromptTsxPart</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"LanguageModelPromptTsxPart\"></a><span class=\"code-item\" id=5184>LanguageModelPromptTsxPart</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-379.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-381.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="LanguageModelPromptTsxPart"></a><span class="code-item" id=5184>LanguageModelPromptTsxPart</span>.

## <a name="LanguageModelPromptTsxPart"></a><span class="code-item" id=5184>LanguageModelPromptTsxPart</span>

<div class="comment"><p>A language model response part containing a PromptElementJSON from <code>vscode/prompt-tsx</code>.</p>
<p><em>See also</em>
<a href="#LanguageModelToolResult">LanguageModelToolResult</a></p>
</div>

#### Constructors

<a name="LanguageModelPromptTsxPart.LanguageModelPromptTsxPart"></a><span class="ts" id=5186 data-target="#details-5186" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">LanguageModelPromptTsxPart</span><span>(</span><span class="ident">value</span><span>: </span><span class="type-intrinsic">unknown</span><span>)</span><span>: </span><a class="type-ref" href="#LanguageModelPromptTsxPart">LanguageModelPromptTsxPart</a></span>
<div class="details collapse" id="details-5186">
<div class="comment"><p>Construct a prompt-tsx part with the given content.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">value</span><span>: </span><span class="type-intrinsic">unknown</span></td><td><div class="comment"><p>The value of the part, the result of <code>renderElementJSON</code> from <code>vscode/prompt-tsx</code>.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#LanguageModelPromptTsxPart">LanguageModelPromptTsxPart</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

<a name="LanguageModelPromptTsxPart.value"></a><span class="ts" id=5188 data-target="#details-5188" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">value</span><span>: </span><span class="type-intrinsic">unknown</span></span>
<div class="details collapse" id="details-5188">
<div class="comment"><p>The value of the part.</p>
</div>
</div>

## <a name="LanguageModelResponsePart"></a><span class="code-item" id=5104>LanguageModelResponsePart</span>

<div class="comment"><p>The various message types which a <a href="#LanguageModelChatProvider">LanguageModelChatProvider</a> can emit in the chat response stream</p>
</div>

<a name="LanguageModelResponsePart"></a><span class="ts" id=5104 data-target="#details-5104" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">LanguageModelResponsePart</span><span>: </span><a class="type-ref" href="#LanguageModelTextPart">LanguageModelTextPart</a> &#124; <a class="type-ref" href="#LanguageModelToolResultPart">LanguageModelToolResultPart</a> &#124; <a class="type-ref" href="#LanguageModelToolCallPart">LanguageModelToolCallPart</a> &#124; <a class="type-ref" href="#LanguageModelDataPart">LanguageModelDataPart</a></span>
