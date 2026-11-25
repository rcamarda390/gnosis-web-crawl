---
title: "VS Code API: <a name=\"LanguageModelChat\"></a><span class=\"code-item\" id=5001>LanguageModelChat</span> (cont. 4)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"LanguageModelChat\"></a><span class=\"code-item\" id=5001>LanguageModelChat</span> (cont. 4)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-363.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-365.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="LanguageModelChat"></a><span class="code-item" id=5001>LanguageModelChat</span> (cont. 4).

## <a name="LanguageModelChat"></a><span class="code-item" id=5001>LanguageModelChat</span> (cont. 4)

<li>other issues in which case extension must check [LanguageModelError.cause <code>LanguageModelError.cause</code>](#LanguageModelError.cause <code>LanguageModelError.cause</code>)</li>
</ul>
<p>An extension can make use of language model tool calling by passing a set of tools to
<a href="#LanguageModelChatRequestOptions.tools">LanguageModelChatRequestOptions.tools</a>. The language model will return a <a href="#LanguageModelToolCallPart">LanguageModelToolCallPart</a> and
the extension can invoke the tool and make another request with the result.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">messages</span><span>: </span><a class="type-ref" href="#LanguageModelChatMessage">LanguageModelChatMessage</a>[]</td><td><div class="comment"><p>An array of message instances.</p>
</div></td></tr>
<tr><td><span class="ident">options</span><span>?</span><span>: </span><a class="type-ref" href="#LanguageModelChatRequestOptions">LanguageModelChatRequestOptions</a></td><td><div class="comment"><p>Options that control the request.</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>?</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token which controls the request. See <a href="#CancellationTokenSource">CancellationTokenSource</a> for how to create one.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#LanguageModelChatResponse">LanguageModelChatResponse</a>&gt;</td><td><div class="comment"><p>A thenable that resolves to a <a href="#LanguageModelChatResponse">LanguageModelChatResponse</a>. The promise will reject when the request couldn&#39;t be made.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="LanguageModelChatCapabilities"></a><span class="code-item" id=5097>LanguageModelChatCapabilities</span>

<div class="comment"><p>Various features that the <a href="#LanguageModelChatInformation">LanguageModelChatInformation</a> supports such as tool calling or image input.</p>
</div>

#### Properties

<a name="LanguageModelChatCapabilities.imageInput"></a><span class="ts" id=5098 data-target="#details-5098" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">imageInput</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-5098">
<div class="comment"><p>Whether image input is supported by the model.
Common supported images are jpg and png, but each model will vary in supported mimetypes.</p>
</div>
</div>

<a name="LanguageModelChatCapabilities.toolCalling"></a><span class="ts" id=5099 data-target="#details-5099" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">toolCalling</span><span>?</span><span>: </span><span class="type-intrinsic">number</span> &#124; <span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-5099">
<div class="comment"><p>Whether tool calling is supported by the model.
If a number is provided, that is the maximum number of tools that can be provided in a request to the model.</p>
</div>
</div>
