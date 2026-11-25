---
title: "VS Code API: <a name=\"LanguageModelChatProvider\"></a><span class=\"code-item\" id=5106>LanguageModelChatProvider&lt;T&gt;<"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"LanguageModelChatProvider\"></a><span class=\"code-item\" id=5106>LanguageModelChatProvider&lt;T&gt;<."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-369.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-371.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="LanguageModelChatProvider"></a><span class="code-item" id=5106>LanguageModelChatProvider&lt;T&gt;<.

## <a name="LanguageModelChatProvider"></a><span class="code-item" id=5106>LanguageModelChatProvider&lt;T&gt;</span> (cont. 3)

</div></td></tr>
<tr><td><span class="ident">options</span><span>: </span><a class="type-ref" href="#ProvideLanguageModelChatResponseOptions">ProvideLanguageModelChatResponseOptions</a></td><td><div class="comment"><p>Options for the request</p>
</div></td></tr>
<tr><td><span class="ident">progress</span><span>: </span><a class="type-ref" href="#Progress&amp;lt;T&amp;gt;">Progress</a>&lt;<a class="type-ref" href="#LanguageModelResponsePart">LanguageModelResponsePart</a>&gt;</td><td><div class="comment"><p>The progress to emit the streamed response chunks to</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</td><td><div class="comment"><p>A promise that resolves when the response is complete. Results are actually passed to the progress callback.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="LanguageModelChatProvider"></a><span class="code-item" id=5106>LanguageModelChatProvider&lt;T&gt;</span> (cont. 4)

<a name="LanguageModelChatProvider.provideTokenCount"></a><span class="ts" id=5121 data-target="#details-5121" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">provideTokenCount</span><span>(</span><span class="ident">model</span><span>: </span><span class="type-ref">T</span>, <span class="ident">text</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#LanguageModelChatRequestMessage">LanguageModelChatRequestMessage</a>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">number</span>&gt;</span>
<div class="details collapse" id="details-5121">
<div class="comment"><p>Returns the number of tokens for a given text using the model-specific tokenizer logic</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">model</span><span>: </span><span class="type-ref">T</span></td><td><div class="comment"><p>The language model to use</p>
</div></td></tr>
<tr><td><span class="ident">text</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#LanguageModelChatRequestMessage">LanguageModelChatRequestMessage</a></td><td><div class="comment"><p>The text to count tokens for</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">number</span>&gt;</td><td><div class="comment"><p>The number of tokens</p>
</div></td></tr>
</table>
</div>
</div>
