---
title: "VS Code API: <a name=\"AuthenticationProvider\"></a><span class=\"code-item\" id=4410>AuthenticationProvider</span> (cont. 3"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"AuthenticationProvider\"></a><span class=\"code-item\" id=4410>AuthenticationProvider</span> (cont. 3."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-131.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-133.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="AuthenticationProvider"></a><span class="code-item" id=4410>AuthenticationProvider</span> (cont. 3.

## <a name="AuthenticationProvider"></a><span class="code-item" id=4410>AuthenticationProvider</span> (cont. 3)

<a name="AuthenticationProvider.removeSession"></a><span class="ts" id=4421 data-target="#details-4421" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">removeSession</span><span>(</span><span class="ident">sessionId</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-4421">
<div class="comment"><p>Removes the session corresponding to session id.</p>
<p>If the removal is successful, the onDidChangeSessions event should be fired.</p>
<p>If a session cannot be removed, the provider should reject with an error message.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">sessionId</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The id of the session to remove.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="AuthenticationProviderAuthenticationSessionsChangeEvent"></a><span class="code-item" id=4404>AuthenticationProviderAuthenticationSessionsChangeEvent</span>

<div class="comment"><p>An <a href="#Event">Event</a> which fires when an <a href="#AuthenticationSession">AuthenticationSession</a> is added, removed, or changed.</p>
</div>

#### Properties

<a name="AuthenticationProviderAuthenticationSessionsChangeEvent.added"></a><span class="ts" id=4405 data-target="#details-4405" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">added</span><span>: </span>readonly <a class="type-ref" href="#AuthenticationSession">AuthenticationSession</a>[]</span>
<div class="details collapse" id="details-4405">
<div class="comment"><p>The <a href="#AuthenticationSession">AuthenticationSessions</a> of the <a href="#AuthenticationProvider">AuthenticationProvider</a> that have been added.</p>
</div>
</div>

<a name="AuthenticationProviderAuthenticationSessionsChangeEvent.changed"></a><span class="ts" id=4407 data-target="#details-4407" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">changed</span><span>: </span>readonly <a class="type-ref" href="#AuthenticationSession">AuthenticationSession</a>[]</span>
<div class="details collapse" id="details-4407">
<div class="comment"><p>The <a href="#AuthenticationSession">AuthenticationSessions</a> of the <a href="#AuthenticationProvider">AuthenticationProvider</a> that have been changed.
A session changes when its data excluding the id are updated. An example of this is a session refresh that results in a new
access token being set for the session.</p>
</div>
</div>

## <a name="AuthenticationProviderAuthenticationSessionsChangeEvent"></a><span class="code-item" id=4404>AuthenticationProviderAuthenticationSessionsChangeEvent</span> (cont. 1)

<a name="AuthenticationProviderAuthenticationSessionsChangeEvent.removed"></a><span class="ts" id=4406 data-target="#details-4406" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">removed</span><span>: </span>readonly <a class="type-ref" href="#AuthenticationSession">AuthenticationSession</a>[]</span>
<div class="details collapse" id="details-4406">
<div class="comment"><p>The <a href="#AuthenticationSession">AuthenticationSessions</a> of the <a href="#AuthenticationProvider">AuthenticationProvider</a> that have been removed.</p>
</div>
</div>
