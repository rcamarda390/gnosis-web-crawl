---
title: "VS Code API: <a name=\"AuthenticationSession\"></a><span class=\"code-item\" id=4376>AuthenticationSession</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"AuthenticationSession\"></a><span class=\"code-item\" id=4376>AuthenticationSession</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-133.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-135.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="AuthenticationSession"></a><span class="code-item" id=4376>AuthenticationSession</span>.

## <a name="AuthenticationSession"></a><span class="code-item" id=4376>AuthenticationSession</span>

<div class="comment"><p>Represents a session of a currently logged in user.</p>
</div>

#### Properties

<a name="AuthenticationSession.accessToken"></a><span class="ts" id=4378 data-target="#details-4378" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">accessToken</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4378">
<div class="comment"><p>The access token. This token should be used to authenticate requests to a service. Popularized by OAuth.</p>
<ul>
<li><em>reference</em> - <a href="https://oauth.net/2/access-tokens/">https://oauth.net/2/access-tokens/</a></li>
</ul>
</div>
</div>

<a name="AuthenticationSession.account"></a><span class="ts" id=4380 data-target="#details-4380" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">account</span><span>: </span><a class="type-ref" href="#AuthenticationSessionAccountInformation">AuthenticationSessionAccountInformation</a></span>
<div class="details collapse" id="details-4380">
<div class="comment"><p>The account associated with the session.</p>
</div>
</div>

<a name="AuthenticationSession.id"></a><span class="ts" id=4377 data-target="#details-4377" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4377">
<div class="comment"><p>The identifier of the authentication session.</p>
</div>
</div>

## <a name="AuthenticationSession"></a><span class="code-item" id=4376>AuthenticationSession</span> (cont. 1)

<a name="AuthenticationSession.idToken"></a><span class="ts" id=4379 data-target="#details-4379" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">idToken</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4379">
<div class="comment"><p>The ID token. This token contains identity information about the user. Popularized by OpenID Connect.</p>
<ul>
<li><em>reference</em> - <a href="https://openid.net/specs/openid-connect-core-1_0.html#IDToken">https://openid.net/specs/openid-connect-core-1_0.html#IDToken</a></li>
</ul>
</div>
</div>

<a name="AuthenticationSession.scopes"></a><span class="ts" id=4381 data-target="#details-4381" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">scopes</span><span>: </span>readonly <span class="type-intrinsic">string</span>[]</span>
<div class="details collapse" id="details-4381">
<div class="comment"><p>The permissions granted by the session&#39;s access token. Available scopes
are defined by the <a href="#AuthenticationProvider">AuthenticationProvider</a>.</p>
</div>
</div>

## <a name="AuthenticationSessionAccountInformation"></a><span class="code-item" id=4382>AuthenticationSessionAccountInformation</span>

<div class="comment"><p>The information of an account associated with an <a href="#AuthenticationSession">AuthenticationSession</a>.</p>
</div>

#### Properties

<a name="AuthenticationSessionAccountInformation.id"></a><span class="ts" id=4383 data-target="#details-4383" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4383">
<div class="comment"><p>The unique identifier of the account.</p>
</div>
</div>

<a name="AuthenticationSessionAccountInformation.label"></a><span class="ts" id=4384 data-target="#details-4384" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4384">
<div class="comment"><p>The human-readable name of the account.</p>
</div>
</div>
