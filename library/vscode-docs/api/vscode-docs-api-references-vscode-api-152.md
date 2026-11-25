---
title: "VS Code API: <a name=\"ChatRequest\"></a><span class=\"code-item\" id=4901>ChatRequest</span> (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"ChatRequest\"></a><span class=\"code-item\" id=4901>ChatRequest</span> (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-151.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-153.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="ChatRequest"></a><span class="code-item" id=4901>ChatRequest</span> (cont. 2).

## <a name="ChatRequest"></a><span class="code-item" id=4901>ChatRequest</span> (cont. 2)

<a name="ChatRequest.toolReferences"></a><span class="ts" id=4905 data-target="#details-4905" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">toolReferences</span><span>: </span>readonly <a class="type-ref" href="#ChatLanguageModelToolReference">ChatLanguageModelToolReference</a>[]</span>
<div class="details collapse" id="details-4905">
<div class="comment"><p>The list of tools that the user attached to their request.</p>
<p>When a tool reference is present, the chat participant should make a chat request using
<a href="#LanguageModelChatToolMode.Required">LanguageModelChatToolMode.Required</a> to force the language model to generate input for the tool. Then, the
participant can use <a href="#lm.invokeTool">lm.invokeTool</a> to use the tool attach the result to its request for the user&#39;s prompt. The
tool may contribute useful extra context for the user&#39;s request.</p>
</div>
</div>

## <a name="ChatRequestHandler"></a><span class="code-item" id=4881>ChatRequestHandler</span>

<div class="comment"><p>A chat request handler is a callback that will be invoked when a request is made to a chat participant.</p>
</div>

<a name="ChatRequestHandler"></a><span class="ts" id=4881 data-target="#details-4881" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">ChatRequestHandler</span><span>: </span>(request: <a class="type-ref" href="#ChatRequest">ChatRequest</a>, context: <a class="type-ref" href="#ChatContext">ChatContext</a>, response: <a class="type-ref" href="#ChatResponseStream">ChatResponseStream</a>, token: <a class="type-ref" href="#CancellationToken">CancellationToken</a>) =&gt; <a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#ChatResult">ChatResult</a> &#124; <span class="type-intrinsic">void</span>&gt;</span>

## <a name="ChatRequestTurn"></a><span class="code-item" id=4830>ChatRequestTurn</span>

<div class="comment"><p>Represents a user request in chat history.</p>
</div>

#### Properties

<a name="ChatRequestTurn.command"></a><span class="ts" id=4840 data-target="#details-4840" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">command</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4840">
<div class="comment"><p>The name of the [ChatCommand command](#ChatCommand command) that was selected for this request.</p>
</div>
</div>

<a name="ChatRequestTurn.participant"></a><span class="ts" id=4839 data-target="#details-4839" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">participant</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4839">
<div class="comment"><p>The id of the chat participant to which this request was directed.</p>
</div>
</div>

<a name="ChatRequestTurn.prompt"></a><span class="ts" id=4838 data-target="#details-4838" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">prompt</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4838">
<div class="comment"><p>The prompt as entered by the user.</p>
<p>Information about references used in this request is stored in <a href="#ChatRequestTurn.references">ChatRequestTurn.references</a>.</p>
<p><em>Note</em> that the [ChatParticipant.name name](#ChatParticipant.name name) of the participant and the [ChatCommand.name command](#ChatCommand.name command)
are not part of the prompt.</p>
</div>
</div>
