---
title: "VS Code API: authentication (cont. 8)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: authentication (cont. 8)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-4.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-6.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: authentication (cont. 8).

## authentication (cont. 8)

<a name="authentication.registerAuthenticationProvider"></a><span class="ts" id=4445 data-target="#details-4445" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">registerAuthenticationProvider</span><span>(</span><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">provider</span><span>: </span><a class="type-ref" href="#AuthenticationProvider">AuthenticationProvider</a>, <span class="ident">options</span><span>?</span><span>: </span><a class="type-ref" href="#AuthenticationProviderOptions">AuthenticationProviderOptions</a><span>)</span><span>: </span><a class="type-ref" href="#Disposable">Disposable</a></span>
<div class="details collapse" id="details-4445">
<div class="comment"><p>Register an authentication provider.</p>
<p>There can only be one provider per id and an error is being thrown when an id
has already been used by another provider. Ids are case-sensitive.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The unique identifier of the provider.</p>
</div></td></tr>
<tr><td><span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The human-readable name of the provider.</p>
</div></td></tr>
<tr><td><span class="ident">provider</span><span>: </span><a class="type-ref" href="#AuthenticationProvider">AuthenticationProvider</a></td><td><div class="comment"><p>The authentication provider provider.</p>
</div></td></tr>

## authentication (cont. 9)

<tr><td><span class="ident">options</span><span>?</span><span>: </span><a class="type-ref" href="#AuthenticationProviderOptions">AuthenticationProviderOptions</a></td><td><div class="comment"><p>Additional options for the provider.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Disposable">Disposable</a></td><td><div class="comment"><p>A <a href="#Disposable">Disposable</a> that unregisters this provider when being disposed.</p>
</div></td></tr>
</table>
</div>
</div>

## chat

<div class="comment"><p>Namespace for chat functionality. Users interact with chat participants by sending messages
to them in the chat view. Chat participants can respond with markdown or other types of content
via the <a href="#ChatResponseStream">ChatResponseStream</a>.</p>
</div>

#### Functions

<a name="chat.createChatParticipant"></a><span class="ts" id=4975 data-target="#details-4975" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">createChatParticipant</span><span>(</span><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">handler</span><span>: </span><a class="type-ref" href="#ChatRequestHandler">ChatRequestHandler</a><span>)</span><span>: </span><a class="type-ref" href="#ChatParticipant">ChatParticipant</a></span>
<div class="details collapse" id="details-4975">
<div class="comment"><p>Create a new <a href="#ChatParticipant">chat participant</a> instance.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>A unique identifier for the participant.</p>
</div></td></tr>
<tr><td><span class="ident">handler</span><span>: </span><a class="type-ref" href="#ChatRequestHandler">ChatRequestHandler</a></td><td><div class="comment"><p>A request handler for the participant.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ChatParticipant">ChatParticipant</a></td><td><div class="comment"><p>A new chat participant</p>
</div></td></tr>
</table>
</div>
</div>
