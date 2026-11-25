---
title: "VS Code API: <a name=\"AuthenticationProvider\"></a><span class=\"code-item\" id=4410>AuthenticationProvider</span> (cont. 1"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"AuthenticationProvider\"></a><span class=\"code-item\" id=4410>AuthenticationProvider</span> (cont. 1."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-130.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-132.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="AuthenticationProvider"></a><span class="code-item" id=4410>AuthenticationProvider</span> (cont. 1.

## <a name="AuthenticationProvider"></a><span class="code-item" id=4410>AuthenticationProvider</span> (cont. 1)

<a name="AuthenticationProvider.createSession"></a><span class="ts" id=4417 data-target="#details-4417" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">createSession</span><span>(</span><span class="ident">scopes</span><span>: </span>readonly <span class="type-intrinsic">string</span>[], <span class="ident">options</span><span>: </span><a class="type-ref" href="#AuthenticationProviderSessionOptions">AuthenticationProviderSessionOptions</a><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#AuthenticationSession">AuthenticationSession</a>&gt;</span>
<div class="details collapse" id="details-4417">
<div class="comment"><p>Prompts a user to login.</p>
<p>If login is successful, the onDidChangeSessions event should be fired.</p>
<p>If login fails, a rejected promise should be returned.</p>
<p>If the provider has specified that it does not support multiple accounts,
then this should never be called if there is already an existing session matching these
scopes.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">scopes</span><span>: </span>readonly <span class="type-intrinsic">string</span>[]</td><td><div class="comment"><p>A list of scopes, permissions, that the new session should be created with.</p>
</div></td></tr>
<tr><td><span class="ident">options</span><span>: </span><a class="type-ref" href="#AuthenticationProviderSessionOptions">AuthenticationProviderSessionOptions</a></td><td><div class="comment"><p>Additional options for creating a session.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#AuthenticationSession">AuthenticationSession</a>&gt;</td><td><div class="comment"><p>A promise that resolves to an authentication session.</p>
</div></td></tr>
</table>
</div>

## <a name="AuthenticationProvider"></a><span class="code-item" id=4410>AuthenticationProvider</span> (cont. 2)

</div>

<a name="AuthenticationProvider.getSessions"></a><span class="ts" id=4413 data-target="#details-4413" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">getSessions</span><span>(</span><span class="ident">scopes</span><span>: </span>readonly <span class="type-intrinsic">string</span>[], <span class="ident">options</span><span>: </span><a class="type-ref" href="#AuthenticationProviderSessionOptions">AuthenticationProviderSessionOptions</a><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#AuthenticationSession">AuthenticationSession</a>[]&gt;</span>
<div class="details collapse" id="details-4413">
<div class="comment"><p>Get a list of sessions.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">scopes</span><span>: </span>readonly <span class="type-intrinsic">string</span>[]</td><td><div class="comment"><p>An optional list of scopes. If provided, the sessions returned should match
these permissions, otherwise all sessions should be returned.</p>
</div></td></tr>
<tr><td><span class="ident">options</span><span>: </span><a class="type-ref" href="#AuthenticationProviderSessionOptions">AuthenticationProviderSessionOptions</a></td><td><div class="comment"><p>Additional options for getting sessions.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#AuthenticationSession">AuthenticationSession</a>[]&gt;</td><td><div class="comment"><p>A promise that resolves to an array of authentication sessions.</p>
</div></td></tr>
</table>
</div>
</div>
