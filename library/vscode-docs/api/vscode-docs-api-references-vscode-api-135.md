---
title: "VS Code API: <a name=\"AuthenticationSessionsChangeEvent\"></a><span class=\"code-item\" id=4400>AuthenticationSessionsChang"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"AuthenticationSessionsChangeEvent\"></a><span class=\"code-item\" id=4400>AuthenticationSessionsChang."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-134.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-136.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="AuthenticationSessionsChangeEvent"></a><span class="code-item" id=4400>AuthenticationSessionsChang.

## <a name="AuthenticationSessionsChangeEvent"></a><span class="code-item" id=4400>AuthenticationSessionsChangeEvent</span>

<div class="comment"><p>An <a href="#Event">Event</a> which fires when an <a href="#AuthenticationSession">AuthenticationSession</a> is added, removed, or changed.</p>
</div>

#### Properties

<a name="AuthenticationSessionsChangeEvent.provider"></a><span class="ts" id=4401 data-target="#details-4401" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">provider</span><span>: </span><a class="type-ref" href="#AuthenticationProviderInformation">AuthenticationProviderInformation</a></span>
<div class="details collapse" id="details-4401">
<div class="comment"><p>The <a href="#AuthenticationProvider">AuthenticationProvider</a> that has had its sessions change.</p>
</div>
</div>

## <a name="AuthenticationWwwAuthenticateRequest"></a><span class="code-item" id=4394>AuthenticationWwwAuthenticateRequest</span>

<div class="comment"><p>Represents parameters for creating a session based on a WWW-Authenticate header value.
This is used when an API returns a 401 with a WWW-Authenticate header indicating
that additional authentication is required. The details of which will be passed down
to the authentication provider to create a session.</p>
<ul>
<li><em>note</em> - The authorization provider must support handling challenges and specifically
the challenges in this WWW-Authenticate value.</li>
</ul>
<ul>
<li><em>note</em> - For more information on WWW-Authenticate please see <a href="https://developer.mozilla.org/docs/Web/HTTP/Reference/Headers/WWW-Authenticate">https://developer.mozilla.org/docs/Web/HTTP/Reference/Headers/WWW-Authenticate</a></li>
</ul>
</div>

#### Properties

<a name="AuthenticationWwwAuthenticateRequest.fallbackScopes"></a><span class="ts" id=4396 data-target="#details-4396" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">fallbackScopes</span><span>?</span><span>: </span>readonly <span class="type-intrinsic">string</span>[]</span>
<div class="details collapse" id="details-4396">
<div class="comment"><p>The fallback scopes to use if no scopes are found in the WWW-Authenticate header.</p>
</div>
</div>

<a name="AuthenticationWwwAuthenticateRequest.wwwAuthenticate"></a><span class="ts" id=4395 data-target="#details-4395" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">wwwAuthenticate</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4395">
<div class="comment"><p>The raw WWW-Authenticate header value that triggered this challenge.
This will be parsed by the authentication provider to extract the necessary
challenge information.</p>
</div>
</div>
