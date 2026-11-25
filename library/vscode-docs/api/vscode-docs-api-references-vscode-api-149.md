---
title: "VS Code API: <a name=\"ChatParticipant\"></a><span class=\"code-item\" id=4888>ChatParticipant</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"ChatParticipant\"></a><span class=\"code-item\" id=4888>ChatParticipant</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-148.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-150.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="ChatParticipant"></a><span class="code-item" id=4888>ChatParticipant</span>.

## <a name="ChatParticipant"></a><span class="code-item" id=4888>ChatParticipant</span>

<div class="comment"><p>A chat participant can be invoked by the user in a chat session, using the <code></code> prefix. When it is invoked, it handles the chat request and is solely
responsible for providing a response to the user. A ChatParticipant is created using <a href="#chat.createChatParticipant">chat.createChatParticipant</a>.</p>
</div>

#### Events

<a name="ChatParticipant.onDidReceiveFeedback"></a><span class="ts" id=4893 data-target="#details-4893" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidReceiveFeedback</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#ChatResultFeedback">ChatResultFeedback</a>&gt;</span>
<div class="details collapse" id="details-4893">
<div class="comment"><p>An event that fires whenever feedback for a result is received, e.g. when a user up- or down-votes
a result.</p>
<p>The passed <a href="#ChatResultFeedback.result">result</a> is guaranteed to have the same properties as the result that was
previously returned from this chat participant&#39;s handler.</p>
</div>
</div>

#### Properties

<a name="ChatParticipant.followupProvider"></a><span class="ts" id=4892 data-target="#details-4892" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">followupProvider</span><span>?</span><span>: </span><a class="type-ref" href="#ChatFollowupProvider">ChatFollowupProvider</a></span>
<div class="details collapse" id="details-4892">
<div class="comment"><p>This provider will be called once after each request to retrieve suggested followup questions.</p>
</div>
</div>

## <a name="ChatParticipant"></a><span class="code-item" id=4888>ChatParticipant</span> (cont. 1)

<a name="ChatParticipant.iconPath"></a><span class="ts" id=4890 data-target="#details-4890" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">iconPath</span><span>?</span><span>: </span><a class="type-ref" href="#IconPath">IconPath</a></span>
<div class="details collapse" id="details-4890">
<div class="comment"><p>An icon for the participant shown in UI.</p>
</div>
</div>

<a name="ChatParticipant.id"></a><span class="ts" id=4889 data-target="#details-4889" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4889">
<div class="comment"><p>A unique ID for this participant.</p>
</div>
</div>

<a name="ChatParticipant.requestHandler"></a><span class="ts" id=4891 data-target="#details-4891" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">requestHandler</span><span>: </span><a class="type-ref" href="#ChatRequestHandler">ChatRequestHandler</a></span>
<div class="details collapse" id="details-4891">
<div class="comment"><p>The handler for requests to this participant.</p>
</div>
</div>

#### Methods

<a name="ChatParticipant.dispose"></a><span class="ts" id=4895 data-target="#details-4895" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">dispose</span><span>(</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-4895">
<div class="comment"><p>Dispose this participant and free resources.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
