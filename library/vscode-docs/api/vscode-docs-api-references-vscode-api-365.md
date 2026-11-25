---
title: "VS Code API: <a name=\"LanguageModelChatInformation\"></a><span class=\"code-item\" id=5087>LanguageModelChatInformation</sp"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"LanguageModelChatInformation\"></a><span class=\"code-item\" id=5087>LanguageModelChatInformation</sp."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-364.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-366.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="LanguageModelChatInformation"></a><span class="code-item" id=5087>LanguageModelChatInformation</sp.

## <a name="LanguageModelChatInformation"></a><span class="code-item" id=5087>LanguageModelChatInformation</span>

<div class="comment"><p>Represents a language model provided by a <a href="#LanguageModelChatProvider">LanguageModelChatProvider</a>.</p>
</div>

#### Properties

<a name="LanguageModelChatInformation.capabilities"></a><span class="ts" id=5096 data-target="#details-5096" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">capabilities</span><span>: </span><a class="type-ref" href="#LanguageModelChatCapabilities">LanguageModelChatCapabilities</a></span>
<div class="details collapse" id="details-5096">
<div class="comment"><p>Various features that the model supports such as tool calling or image input.</p>
</div>
</div>

<a name="LanguageModelChatInformation.detail"></a><span class="ts" id=5092 data-target="#details-5092" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">detail</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-5092">
<div class="comment"><p>An optional, human-readable string which will be rendered alongside the model.
Useful for distinguishing models of the same name in the UI.</p>
</div>
</div>

<a name="LanguageModelChatInformation.family"></a><span class="ts" id=5090 data-target="#details-5090" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">family</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-5090">
<div class="comment"><p>Opaque family-name of the language model. Values might be <code>gpt-3.5-turbo</code>, <code>gpt4</code>, <code>phi2</code>, or <code>llama</code></p>
</div>
</div>

## <a name="LanguageModelChatInformation"></a><span class="code-item" id=5087>LanguageModelChatInformation</span> (cont. 1)

<a name="LanguageModelChatInformation.id"></a><span class="ts" id=5088 data-target="#details-5088" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-5088">
<div class="comment"><p>Unique identifier for the language model. Must be unique per provider, but not required to be globally unique.</p>
</div>
</div>

<a name="LanguageModelChatInformation.maxInputTokens"></a><span class="ts" id=5094 data-target="#details-5094" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">maxInputTokens</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-5094">
<div class="comment"><p>The maximum number of tokens the model can accept as input.</p>
</div>
</div>

<a name="LanguageModelChatInformation.maxOutputTokens"></a><span class="ts" id=5095 data-target="#details-5095" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">maxOutputTokens</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-5095">
<div class="comment"><p>The maximum number of tokens the model is capable of producing.</p>
</div>
</div>

<a name="LanguageModelChatInformation.name"></a><span class="ts" id=5089 data-target="#details-5089" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">name</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-5089">
<div class="comment"><p>Human-readable name of the language model.</p>
</div>
</div>
