---
title: "VS Code API: <a name=\"LanguageModelChatRequestMessage\"></a><span class=\"code-item\" id=5100>LanguageModelChatRequestMessa"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"LanguageModelChatRequestMessage\"></a><span class=\"code-item\" id=5100>LanguageModelChatRequestMessa."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-370.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-372.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="LanguageModelChatRequestMessage"></a><span class="code-item" id=5100>LanguageModelChatRequestMessa.

## <a name="LanguageModelChatRequestMessage"></a><span class="code-item" id=5100>LanguageModelChatRequestMessage</span>

<div class="comment"><p>The provider version of <a href="#LanguageModelChatMessage">LanguageModelChatMessage</a>.</p>
</div>

#### Properties

<a name="LanguageModelChatRequestMessage.content"></a><span class="ts" id=5102 data-target="#details-5102" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">content</span><span>: </span>readonly <span class="type-intrinsic">unknown</span>[]</span>
<div class="details collapse" id="details-5102">
<div class="comment"><p>A heterogeneous array of things that a message can contain as content. Some parts may be message-type
specific for some models.</p>
</div>
</div>

<a name="LanguageModelChatRequestMessage.name"></a><span class="ts" id=5103 data-target="#details-5103" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">name</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-5103">
<div class="comment"><p>The optional name of a user for this message.</p>
</div>
</div>

<a name="LanguageModelChatRequestMessage.role"></a><span class="ts" id=5101 data-target="#details-5101" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">role</span><span>: </span><a class="type-ref" href="#LanguageModelChatMessageRole">LanguageModelChatMessageRole</a></span>
<div class="details collapse" id="details-5101">
<div class="comment"><p>The role of this message.</p>
</div>
</div>

## <a name="LanguageModelChatRequestOptions"></a><span class="code-item" id=5036>LanguageModelChatRequestOptions</span>

<div class="comment"><p>Options for making a chat request using a language model.</p>
<p><em>See also</em>
<a href="#LanguageModelChat.sendRequest">LanguageModelChat.sendRequest</a></p>
</div>

#### Properties

<a name="LanguageModelChatRequestOptions.justification"></a><span class="ts" id=5037 data-target="#details-5037" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">justification</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-5037">
<div class="comment"><p>A human-readable message that explains why access to a language model is needed and what feature is enabled by it.</p>
</div>
</div>

<a name="LanguageModelChatRequestOptions.modelOptions"></a><span class="ts" id=5038 data-target="#details-5038" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">modelOptions</span><span>?</span><span>: </span></span>
<div class="details collapse" id="details-5038">
<div class="comment"><p>A set of options that control the behavior of the language model. These options are specific to the language model
and need to be looked up in the respective documentation.</p>
</div>
</div>

<a name="LanguageModelChatRequestOptions.toolMode"></a><span class="ts" id=5043 data-target="#details-5043" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">toolMode</span><span>?</span><span>: </span><a class="type-ref" href="#LanguageModelChatToolMode">LanguageModelChatToolMode</a></span>
<div class="details collapse" id="details-5043">
<div class="comment"><p>The tool-selecting mode to use. <a href="#LanguageModelChatToolMode.Auto">LanguageModelChatToolMode.Auto</a> by default.</p>
</div>
</div>
