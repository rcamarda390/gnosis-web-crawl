---
title: "VS Code API: <a name=\"LanguageModelChatMessage\"></a><span class=\"code-item\" id=4981>LanguageModelChatMessage</span> (con"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"LanguageModelChatMessage\"></a><span class=\"code-item\" id=4981>LanguageModelChatMessage</span> (con."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-367.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-369.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="LanguageModelChatMessage"></a><span class="code-item" id=4981>LanguageModelChatMessage</span> (con.

## <a name="LanguageModelChatMessage"></a><span class="code-item" id=4981>LanguageModelChatMessage</span> (cont. 4)

<a name="LanguageModelChatMessage.content"></a><span class="ts" id=4996 data-target="#details-4996" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">content</span><span>: </span><a class="type-ref" href="#LanguageModelInputPart">LanguageModelInputPart</a>[]</span>
<div class="details collapse" id="details-4996">
<div class="comment"><p>A string or heterogeneous array of things that a message can contain as content. Some parts may be message-type
specific for some models.</p>
</div>
</div>

<a name="LanguageModelChatMessage.name"></a><span class="ts" id=4997 data-target="#details-4997" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">name</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4997">
<div class="comment"><p>The optional name of a user for this message.</p>
</div>
</div>

<a name="LanguageModelChatMessage.role"></a><span class="ts" id=4995 data-target="#details-4995" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">role</span><span>: </span><a class="type-ref" href="#LanguageModelChatMessageRole">LanguageModelChatMessageRole</a></span>
<div class="details collapse" id="details-4995">
<div class="comment"><p>The role of this message.</p>
</div>
</div>

## <a name="LanguageModelChatMessageRole"></a><span class="code-item" id=4978>LanguageModelChatMessageRole</span>

<div class="comment"><p>Represents the role of a chat message. This is either the user or the assistant.</p>
</div>

#### Enumeration Members

<a name="LanguageModelChatMessageRole.User"></a><span class="ts" id=4979 data-target="#details-4979" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">User</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-4979">
<div class="comment"><p>The user role, e.g the human interacting with a language model.</p>
</div>
</div>

<a name="LanguageModelChatMessageRole.Assistant"></a><span class="ts" id=4980 data-target="#details-4980" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Assistant</span><span>: </span><span class="type-literal">2</span></span>
<div class="details collapse" id="details-4980">
<div class="comment"><p>The assistant role, e.g. the language model generating responses.</p>
</div>
</div>

## <a name="LanguageModelChatProvider"></a><span class="code-item" id=5106>LanguageModelChatProvider&lt;T&gt;</span>

<div class="comment"><p>A LanguageModelChatProvider implements access to language models, which users can then use through the chat view, or through extension API by acquiring a LanguageModelChat.
An example of this would be an OpenAI provider that provides models like gpt-5, o3, etc.</p>
</div>

#### Events

<a name="LanguageModelChatProvider.onDidChangeLanguageModelChatInformation"></a><span class="ts" id=5108 data-target="#details-5108" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeLanguageModelChatInformation</span><span>?</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-5108">
<div class="comment"><p>An optional event fired when the available set of language models changes.</p>
</div>
</div>

#### Methods
