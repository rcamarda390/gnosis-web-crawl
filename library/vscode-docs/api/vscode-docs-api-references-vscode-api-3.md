---
title: "VS Code API: authentication (cont. 4)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: authentication (cont. 4)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-2.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-4.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: authentication (cont. 4).

## authentication (cont. 4)

<a name="authentication.getSession"></a><span class="ts" id=4431 data-target="#details-4431" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">getSession</span><span>(</span><span class="ident">providerId</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">scopeListOrRequest</span><span>: </span>readonly <span class="type-intrinsic">string</span>[] &#124; <a class="type-ref" href="#AuthenticationWwwAuthenticateRequest">AuthenticationWwwAuthenticateRequest</a>, <span class="ident">options</span><span>: </span><a class="type-ref" href="#AuthenticationGetSessionOptions">AuthenticationGetSessionOptions</a> &#38; {forceNewSession: <span class="type-literal">true</span> &#124; <a class="type-ref" href="#AuthenticationGetSessionPresentationOptions">AuthenticationGetSessionPresentationOptions</a>}<span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#AuthenticationSession">AuthenticationSession</a>&gt;</span>
<div class="details collapse" id="details-4431">
<div class="comment"><p>Get an authentication session matching the desired scopes or request. Rejects if a provider with providerId is not
registered, or if the user does not consent to sharing authentication information with the extension. If there
are multiple sessions with the same scopes, the user will be shown a quickpick to select which account they would like to use.</p>
<p>Built-in auth providers include:</p>
<ul>
<li>&#39;github&#39; - For GitHub.com</li>
<li>&#39;microsoft&#39; For both personal &amp; organizational Microsoft accounts</li>
<li>(less common) &#39;github-enterprise&#39; - for alternative GitHub hostings, GHE.com, GitHub Enterprise Server</li>
<li>(less common) &#39;microsoft-sovereign-cloud&#39; - for alternative Microsoft clouds</li>
</ul>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>

## authentication (cont. 5)

<tr><td><span class="ident">providerId</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The id of the provider to use</p>
</div></td></tr>
<tr><td><span class="ident">scopeListOrRequest</span><span>: </span>readonly <span class="type-intrinsic">string</span>[] &#124; <a class="type-ref" href="#AuthenticationWwwAuthenticateRequest">AuthenticationWwwAuthenticateRequest</a></td><td><div class="comment"><p>A scope list of permissions requested or a WWW-Authenticate request. These are dependent on the authentication provider.</p>
</div></td></tr>
<tr><td><span class="ident">options</span><span>: </span><a class="type-ref" href="#AuthenticationGetSessionOptions">AuthenticationGetSessionOptions</a> &#38; {forceNewSession: <span class="type-literal">true</span> &#124; <a class="type-ref" href="#AuthenticationGetSessionPresentationOptions">AuthenticationGetSessionPresentationOptions</a>}</td><td><div class="comment"><p>The <a href="#AuthenticationGetSessionOptions">AuthenticationGetSessionOptions</a> to use</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#AuthenticationSession">AuthenticationSession</a>&gt;</td><td><div class="comment"><p>A thenable that resolves to an authentication session</p>
</div></td></tr>
</table>
</div>
</div>
