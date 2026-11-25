---
title: "VS Code API: <a name=\"LanguageModelError\"></a><span class=\"code-item\" id=5022>LanguageModelError</span> (cont. 3)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"LanguageModelError\"></a><span class=\"code-item\" id=5022>LanguageModelError</span> (cont. 3)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-378.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-380.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="LanguageModelError"></a><span class="code-item" id=5022>LanguageModelError</span> (cont. 3).

## <a name="LanguageModelError"></a><span class="code-item" id=5022>LanguageModelError</span> (cont. 3)

<a name="LanguageModelError.LanguageModelError"></a><span class="ts" id=5033 data-target="#details-5033" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">LanguageModelError</span><span>(</span><span class="ident">message</span><span>?</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#LanguageModelError">LanguageModelError</a></span>
<div class="details collapse" id="details-5033">
<div class="comment"></div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">message</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"></div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#LanguageModelError">LanguageModelError</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

<a name="LanguageModelError.code"></a><span class="ts" id=5035 data-target="#details-5035" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">code</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-5035">
<div class="comment"><p>A code that identifies this error.</p>
<p>Possible values are names of errors, like <a href="#LanguageModelError.NotFound">NotFound</a>,
or <code>Unknown</code> for unspecified errors from the language model itself. In the latter case the
<code>cause</code>-property will contain the actual error.</p>
</div>
</div>

## <a name="LanguageModelInputPart"></a><span class="code-item" id=5105>LanguageModelInputPart</span>

<div class="comment"><p>The various message types which can be sent via <a href="#LanguageModelChat.sendRequest">LanguageModelChat.sendRequest</a> and processed by a <a href="#LanguageModelChatProvider">LanguageModelChatProvider</a></p>
</div>

<a name="LanguageModelInputPart"></a><span class="ts" id=5105 data-target="#details-5105" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">LanguageModelInputPart</span><span>: </span><a class="type-ref" href="#LanguageModelTextPart">LanguageModelTextPart</a> &#124; <a class="type-ref" href="#LanguageModelToolResultPart">LanguageModelToolResultPart</a> &#124; <a class="type-ref" href="#LanguageModelToolCallPart">LanguageModelToolCallPart</a> &#124; <a class="type-ref" href="#LanguageModelDataPart">LanguageModelDataPart</a></span>
