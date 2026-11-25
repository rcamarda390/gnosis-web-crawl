---
title: "VS Code API: <a name=\"ChatParticipantToolToken\"></a><span class=\"code-item\" id=5213>ChatParticipantToolToken</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"ChatParticipantToolToken\"></a><span class=\"code-item\" id=5213>ChatParticipantToolToken</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-149.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-151.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="ChatParticipantToolToken"></a><span class="code-item" id=5213>ChatParticipantToolToken</span>.

## <a name="ChatParticipantToolToken"></a><span class="code-item" id=5213>ChatParticipantToolToken</span>

<div class="comment"><p>A token that can be passed to <a href="#lm.invokeTool">lm.invokeTool</a> when invoking a tool inside the context of handling a chat request.</p>
</div>

<a name="ChatParticipantToolToken"></a><span class="ts" id=5213 data-target="#details-5213" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">ChatParticipantToolToken</span><span>: </span><span class="type-intrinsic">never</span></span>

## <a name="ChatPromptReference"></a><span class="code-item" id=4896>ChatPromptReference</span>

<div class="comment"><p>A reference to a value that the user added to their chat request.</p>
</div>

#### Properties

<a name="ChatPromptReference.id"></a><span class="ts" id=4897 data-target="#details-4897" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4897">
<div class="comment"><p>A unique identifier for this kind of reference.</p>
</div>
</div>

<a name="ChatPromptReference.modelDescription"></a><span class="ts" id=4899 data-target="#details-4899" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">modelDescription</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4899">
<div class="comment"><p>A description of this value that could be used in an LLM prompt.</p>
</div>
</div>

<a name="ChatPromptReference.range"></a><span class="ts" id=4898 data-target="#details-4898" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">range</span><span>?</span><span>: </span>[start: <span class="type-intrinsic">number</span>, end: <span class="type-intrinsic">number</span>]</span>
<div class="details collapse" id="details-4898">
<div class="comment"><p>The start and end index of the reference in the <a href="#ChatRequest.prompt">prompt</a>. When undefined, the reference was not part of the prompt text.</p>
<p><em>Note</em> that the indices take the leading <code>#</code>-character into account which means they can
used to modify the prompt as-is.</p>
</div>
</div>

## <a name="ChatPromptReference"></a><span class="code-item" id=4896>ChatPromptReference</span> (cont. 1)

<a name="ChatPromptReference.value"></a><span class="ts" id=4900 data-target="#details-4900" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">value</span><span>: </span><span class="type-intrinsic">unknown</span></span>
<div class="details collapse" id="details-4900">
<div class="comment"><p>The value of this reference. The <code>string | Uri | Location</code> types are used today, but this could expand in the future.</p>
</div>
</div>
