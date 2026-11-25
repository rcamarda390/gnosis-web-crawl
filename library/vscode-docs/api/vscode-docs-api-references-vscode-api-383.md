---
title: "VS Code API: <a name=\"LanguageModelToolCallPart\"></a><span class=\"code-item\" id=5163>LanguageModelToolCallPart</span> (c"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"LanguageModelToolCallPart\"></a><span class=\"code-item\" id=5163>LanguageModelToolCallPart</span> (c."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-382.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-384.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="LanguageModelToolCallPart"></a><span class="code-item" id=5163>LanguageModelToolCallPart</span> (c.

## <a name="LanguageModelToolCallPart"></a><span class="code-item" id=5163>LanguageModelToolCallPart</span> (cont. 1)

<a name="LanguageModelToolCallPart.LanguageModelToolCallPart"></a><span class="ts" id=5165 data-target="#details-5165" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">LanguageModelToolCallPart</span><span>(</span><span class="ident">callId</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">name</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">input</span><span>: </span><span class="type-intrinsic">object</span><span>)</span><span>: </span><a class="type-ref" href="#LanguageModelToolCallPart">LanguageModelToolCallPart</a></span>
<div class="details collapse" id="details-5165">
<div class="comment"><p>Create a new LanguageModelToolCallPart.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">callId</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The ID of the tool call.</p>
</div></td></tr>
<tr><td><span class="ident">name</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The name of the tool to call.</p>
</div></td></tr>
<tr><td><span class="ident">input</span><span>: </span><span class="type-intrinsic">object</span></td><td><div class="comment"><p>The input with which to call the tool.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#LanguageModelToolCallPart">LanguageModelToolCallPart</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

## <a name="LanguageModelToolCallPart"></a><span class="code-item" id=5163>LanguageModelToolCallPart</span> (cont. 2)

<a name="LanguageModelToolCallPart.callId"></a><span class="ts" id=5169 data-target="#details-5169" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">callId</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-5169">
<div class="comment"><p>The ID of the tool call. This is a unique identifier for the tool call within the chat request.</p>
</div>
</div>

<a name="LanguageModelToolCallPart.input"></a><span class="ts" id=5171 data-target="#details-5171" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">input</span><span>: </span><span class="type-intrinsic">object</span></span>
<div class="details collapse" id="details-5171">
<div class="comment"><p>The input with which to call the tool.</p>
</div>
</div>

<a name="LanguageModelToolCallPart.name"></a><span class="ts" id=5170 data-target="#details-5170" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">name</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-5170">
<div class="comment"><p>The name of the tool to call.</p>
</div>
</div>
