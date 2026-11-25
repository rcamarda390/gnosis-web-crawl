---
title: "VS Code API: <a name=\"LanguageModelChat\"></a><span class=\"code-item\" id=5001>LanguageModelChat</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"LanguageModelChat\"></a><span class=\"code-item\" id=5001>LanguageModelChat</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-361.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-363.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="LanguageModelChat"></a><span class="code-item" id=5001>LanguageModelChat</span>.

## <a name="LanguageModelChat"></a><span class="code-item" id=5001>LanguageModelChat</span>

<div class="comment"><p>Represents a language model for making chat requests.</p>
<p><em>See also</em>
<a href="#lm.selectChatModels">lm.selectChatModels</a></p>
</div>

#### Properties

<a name="LanguageModelChat.family"></a><span class="ts" id=5005 data-target="#details-5005" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">family</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-5005">
<div class="comment"><p>Opaque family-name of the language model. Values might be <code>gpt-3.5-turbo</code>, <code>gpt4</code>, <code>phi2</code>, or <code>llama</code>
but they are defined by extensions contributing languages and subject to change.</p>
</div>
</div>

<a name="LanguageModelChat.id"></a><span class="ts" id=5003 data-target="#details-5003" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-5003">
<div class="comment"><p>Opaque identifier of the language model.</p>
</div>
</div>

<a name="LanguageModelChat.maxInputTokens"></a><span class="ts" id=5007 data-target="#details-5007" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">maxInputTokens</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-5007">
<div class="comment"><p>The maximum number of tokens that can be sent to the model in a single request.</p>
</div>
</div>

<a name="LanguageModelChat.name"></a><span class="ts" id=5002 data-target="#details-5002" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">name</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-5002">
<div class="comment"><p>Human-readable name of the language model.</p>
</div>
</div>

## <a name="LanguageModelChat"></a><span class="code-item" id=5001>LanguageModelChat</span> (cont. 1)

<a name="LanguageModelChat.vendor"></a><span class="ts" id=5004 data-target="#details-5004" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">vendor</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-5004">
<div class="comment"><p>A well-known identifier of the vendor of the language model. An example is <code>copilot</code>, but
values are defined by extensions contributing chat models and need to be looked up with them.</p>
</div>
</div>

<a name="LanguageModelChat.version"></a><span class="ts" id=5006 data-target="#details-5006" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">version</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-5006">
<div class="comment"><p>Opaque version string of the model. This is defined by the extension contributing the language model
and subject to change.</p>
</div>
</div>

#### Methods
