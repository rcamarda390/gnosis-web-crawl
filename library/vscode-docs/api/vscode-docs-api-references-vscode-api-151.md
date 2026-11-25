---
title: "VS Code API: <a name=\"ChatRequest\"></a><span class=\"code-item\" id=4901>ChatRequest</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"ChatRequest\"></a><span class=\"code-item\" id=4901>ChatRequest</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-150.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-152.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="ChatRequest"></a><span class="code-item" id=4901>ChatRequest</span>.

## <a name="ChatRequest"></a><span class="code-item" id=4901>ChatRequest</span>

<div class="comment"><p>A request to a chat participant.</p>
</div>

#### Properties

<a name="ChatRequest.command"></a><span class="ts" id=4903 data-target="#details-4903" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">command</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4903">
<div class="comment"><p>The name of the [ChatCommand command](#ChatCommand command) that was selected for this request.</p>
</div>
</div>

<a name="ChatRequest.model"></a><span class="ts" id=4907 data-target="#details-4907" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">model</span><span>: </span><a class="type-ref" href="#LanguageModelChat">LanguageModelChat</a></span>
<div class="details collapse" id="details-4907">
<div class="comment"><p>This is the model that is currently selected in the UI. Extensions can use this or use <a href="#lm.selectChatModels">lm.selectChatModels</a> to
pick another model. Don&#39;t hold onto this past the lifetime of the request.</p>
</div>
</div>

<a name="ChatRequest.prompt"></a><span class="ts" id=4902 data-target="#details-4902" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">prompt</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4902">
<div class="comment"><p>The prompt as entered by the user.</p>
<p>Information about references used in this request is stored in <a href="#ChatRequest.references">ChatRequest.references</a>.</p>
<p><em>Note</em> that the [ChatParticipant.name name](#ChatParticipant.name name) of the participant and the [ChatCommand.name command](#ChatCommand.name command)
are not part of the prompt.</p>
</div>
</div>

## <a name="ChatRequest"></a><span class="code-item" id=4901>ChatRequest</span> (cont. 1)

<a name="ChatRequest.references"></a><span class="ts" id=4904 data-target="#details-4904" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">references</span><span>: </span>readonly <a class="type-ref" href="#ChatPromptReference">ChatPromptReference</a>[]</span>
<div class="details collapse" id="details-4904">
<div class="comment"><p>The list of references and their values that are referenced in the prompt.</p>
<p><em>Note</em> that the prompt contains references as authored and that it is up to the participant
to further modify the prompt, for instance by inlining reference values or creating links to
headings which contain the resolved values. References are sorted in reverse by their range
in the prompt. That means the last reference in the prompt is the first in this list. This simplifies
string-manipulation of the prompt.</p>
</div>
</div>

<a name="ChatRequest.toolInvocationToken"></a><span class="ts" id=4906 data-target="#details-4906" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">toolInvocationToken</span><span>: </span><span class="type-intrinsic">never</span></span>
<div class="details collapse" id="details-4906">
<div class="comment"><p>A token that can be passed to <a href="#lm.invokeTool">lm.invokeTool</a> when invoking a tool inside the context of handling a chat request.
This associates the tool invocation to a chat session.</p>
</div>
</div>
