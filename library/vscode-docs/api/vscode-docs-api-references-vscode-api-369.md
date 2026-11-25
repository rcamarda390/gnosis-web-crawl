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
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-368.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-370.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="LanguageModelChatProvider"></a><span class="code-item" id=5106>LanguageModelChatProvider&lt;T&gt;<.

## <a name="LanguageModelChatProvider"></a><span class="code-item" id=5106>LanguageModelChatProvider&lt;T&gt;</span> (cont. 1)

<a name="LanguageModelChatProvider.provideLanguageModelChatInformation"></a><span class="ts" id=5110 data-target="#details-5110" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">provideLanguageModelChatInformation</span><span>(</span><span class="ident">options</span><span>: </span><a class="type-ref" href="#PrepareLanguageModelChatModelOptions">PrepareLanguageModelChatModelOptions</a>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<span class="type-ref">T</span>[]&gt;</span>
<div class="details collapse" id="details-5110">
<div class="comment"><p>Get the list of available language models provided by this provider</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">options</span><span>: </span><a class="type-ref" href="#PrepareLanguageModelChatModelOptions">PrepareLanguageModelChatModelOptions</a></td><td><div class="comment"><p>Options which specify the calling context of this function</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<span class="type-ref">T</span>[]&gt;</td><td><div class="comment"><p>The list of available language models</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="LanguageModelChatProvider"></a><span class="code-item" id=5106>LanguageModelChatProvider&lt;T&gt;</span> (cont. 2)

<a name="LanguageModelChatProvider.provideLanguageModelChatResponse"></a><span class="ts" id=5114 data-target="#details-5114" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">provideLanguageModelChatResponse</span><span>(</span><span class="ident">model</span><span>: </span><span class="type-ref">T</span>, <span class="ident">messages</span><span>: </span>readonly <a class="type-ref" href="#LanguageModelChatRequestMessage">LanguageModelChatRequestMessage</a>[], <span class="ident">options</span><span>: </span><a class="type-ref" href="#ProvideLanguageModelChatResponseOptions">ProvideLanguageModelChatResponseOptions</a>, <span class="ident">progress</span><span>: </span><a class="type-ref" href="#Progress&amp;lt;T&amp;gt;">Progress</a>&lt;<a class="type-ref" href="#LanguageModelResponsePart">LanguageModelResponsePart</a>&gt;, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-5114">
<div class="comment"><p>Returns the response for a chat request, passing the results to the progress callback.
The <a href="#LanguageModelChatProvider">LanguageModelChatProvider</a> must emit the response parts to the progress callback as they are received from the language model.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">model</span><span>: </span><span class="type-ref">T</span></td><td><div class="comment"><p>The language model to use</p>
</div></td></tr>
<tr><td><span class="ident">messages</span><span>: </span>readonly <a class="type-ref" href="#LanguageModelChatRequestMessage">LanguageModelChatRequestMessage</a>[]</td><td><div class="comment"><p>The messages to include in the request</p>
