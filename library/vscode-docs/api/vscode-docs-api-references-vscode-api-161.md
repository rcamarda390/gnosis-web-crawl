---
title: "VS Code API: <a name=\"ChatResponseStream\"></a><span class=\"code-item\" id=4908>ChatResponseStream</span> (cont. 7)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"ChatResponseStream\"></a><span class=\"code-item\" id=4908>ChatResponseStream</span> (cont. 7)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-160.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-162.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="ChatResponseStream"></a><span class="code-item" id=4908>ChatResponseStream</span> (cont. 7).

## <a name="ChatResponseStream"></a><span class="code-item" id=4908>ChatResponseStream</span> (cont. 7)

<a name="ChatResponseStream.reference"></a><span class="ts" id=4927 data-target="#details-4927" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">reference</span><span>(</span><span class="ident">value</span><span>: </span><a class="type-ref" href="#Uri">Uri</a> &#124; <a class="type-ref" href="#Location">Location</a>, <span class="ident">iconPath</span><span>?</span><span>: </span><a class="type-ref" href="#IconPath">IconPath</a><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-4927">
<div class="comment"><p>Push a reference to this stream. Short-hand for
<code>push(new ChatResponseReferencePart(value))</code>.</p>
<p><em>Note</em> that the reference is not rendered inline with the response.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">value</span><span>: </span><a class="type-ref" href="#Uri">Uri</a> &#124; <a class="type-ref" href="#Location">Location</a></td><td><div class="comment"><p>A uri or location</p>
</div></td></tr>
<tr><td><span class="ident">iconPath</span><span>?</span><span>: </span><a class="type-ref" href="#IconPath">IconPath</a></td><td><div class="comment"><p>Icon for the reference shown in UI</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="ChatResponseTurn"></a><span class="code-item" id=4843>ChatResponseTurn</span>

<div class="comment"><p>Represents a chat participant&#39;s response in chat history.</p>
</div>

#### Properties

<a name="ChatResponseTurn.command"></a><span class="ts" id=4852 data-target="#details-4852" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">command</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4852">
<div class="comment"><p>The name of the command that this response came from.</p>
</div>
</div>

<a name="ChatResponseTurn.participant"></a><span class="ts" id=4851 data-target="#details-4851" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">participant</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4851">
<div class="comment"><p>The id of the chat participant that this response came from.</p>
</div>
</div>

<a name="ChatResponseTurn.response"></a><span class="ts" id=4849 data-target="#details-4849" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">response</span><span>: </span>ReadonlyArray&lt;<a class="type-ref" href="#ChatResponseMarkdownPart">ChatResponseMarkdownPart</a> &#124; <a class="type-ref" href="#ChatResponseFileTreePart">ChatResponseFileTreePart</a> &#124; <a class="type-ref" href="#ChatResponseAnchorPart">ChatResponseAnchorPart</a> &#124; <a class="type-ref" href="#ChatResponseCommandButtonPart">ChatResponseCommandButtonPart</a>&gt;</span>
<div class="details collapse" id="details-4849">
<div class="comment"><p>The content that was received from the chat participant. Only the stream parts that represent actual content (not metadata) are represented.</p>
</div>
</div>

## <a name="ChatResponseTurn"></a><span class="code-item" id=4843>ChatResponseTurn</span> (cont. 1)

<a name="ChatResponseTurn.result"></a><span class="ts" id=4850 data-target="#details-4850" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">result</span><span>: </span><a class="type-ref" href="#ChatResult">ChatResult</a></span>
<div class="details collapse" id="details-4850">
<div class="comment"><p>The result that was received from the chat participant.</p>
</div>
</div>
