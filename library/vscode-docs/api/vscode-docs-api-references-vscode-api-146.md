---
title: "VS Code API: <a name=\"CancellationTokenSource\"></a><span class=\"code-item\" id=442>CancellationTokenSource</span> (cont. "
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"CancellationTokenSource\"></a><span class=\"code-item\" id=442>CancellationTokenSource</span> (cont. ."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-145.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-147.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="CancellationTokenSource"></a><span class="code-item" id=442>CancellationTokenSource</span> (cont. .

## <a name="CancellationTokenSource"></a><span class="code-item" id=442>CancellationTokenSource</span> (cont. 1)

<a name="CancellationTokenSource.cancel"></a><span class="ts" id=447 data-target="#details-447" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">cancel</span><span>(</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-447">
<div class="comment"><p>Signal cancellation on the token.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

<a name="CancellationTokenSource.dispose"></a><span class="ts" id=449 data-target="#details-449" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">dispose</span><span>(</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-449">
<div class="comment"><p>Dispose object and free resources.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="CharacterPair"></a><span class="code-item" id=1639>CharacterPair</span>

<div class="comment"><p>A tuple of two characters, like a pair of
opening and closing brackets.</p>
</div>

<a name="CharacterPair"></a><span class="ts" id=1639 data-target="#details-1639" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">CharacterPair</span><span>: </span>[<span class="type-intrinsic">string</span>, <span class="type-intrinsic">string</span>]</span>

## <a name="ChatContext"></a><span class="code-item" id=4853>ChatContext</span>

<div class="comment"><p>Extra context passed to a participant.</p>
</div>

#### Properties

<a name="ChatContext.history"></a><span class="ts" id=4854 data-target="#details-4854" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">history</span><span>: </span>ReadonlyArray&lt;<a class="type-ref" href="#ChatRequestTurn">ChatRequestTurn</a> &#124; <a class="type-ref" href="#ChatResponseTurn">ChatResponseTurn</a>&gt;</span>
<div class="details collapse" id="details-4854">
<div class="comment"><p>All of the chat messages so far in the current chat session. Currently, only chat messages for the current participant are included.</p>
</div>
</div>

## <a name="ChatErrorDetails"></a><span class="code-item" id=4855>ChatErrorDetails</span>

<div class="comment"><p>Represents an error result from a chat request.</p>
</div>

#### Properties

<a name="ChatErrorDetails.message"></a><span class="ts" id=4856 data-target="#details-4856" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">message</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4856">
<div class="comment"><p>An error message that is shown to the user.</p>
</div>
</div>

<a name="ChatErrorDetails.responseIsFiltered"></a><span class="ts" id=4857 data-target="#details-4857" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">responseIsFiltered</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-4857">
<div class="comment"><p>If set to true, the response will be partly blurred out.</p>
</div>
</div>
