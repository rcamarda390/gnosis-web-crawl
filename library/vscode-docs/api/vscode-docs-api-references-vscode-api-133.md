---
title: "VS Code API: <a name=\"AuthenticationProviderInformation\"></a><span class=\"code-item\" id=4397>AuthenticationProviderInfor"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"AuthenticationProviderInformation\"></a><span class=\"code-item\" id=4397>AuthenticationProviderInfor."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-132.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-134.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="AuthenticationProviderInformation"></a><span class="code-item" id=4397>AuthenticationProviderInfor.

## <a name="AuthenticationProviderInformation"></a><span class="code-item" id=4397>AuthenticationProviderInformation</span>

<div class="comment"><p>Basic information about an <a href="#AuthenticationProvider">AuthenticationProvider</a></p>
</div>

#### Properties

<a name="AuthenticationProviderInformation.id"></a><span class="ts" id=4398 data-target="#details-4398" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4398">
<div class="comment"><p>The unique identifier of the authentication provider.</p>
</div>
</div>

<a name="AuthenticationProviderInformation.label"></a><span class="ts" id=4399 data-target="#details-4399" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4399">
<div class="comment"><p>The human-readable name of the authentication provider.</p>
</div>
</div>

## <a name="AuthenticationProviderOptions"></a><span class="code-item" id=4402>AuthenticationProviderOptions</span>

<div class="comment"><p>Options for creating an <a href="#AuthenticationProvider">AuthenticationProvider</a>.</p>
</div>

#### Properties

<a name="AuthenticationProviderOptions.supportsMultipleAccounts"></a><span class="ts" id=4403 data-target="#details-4403" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">supportsMultipleAccounts</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-4403">
<div class="comment"><p>Whether it is possible to be signed into multiple accounts at once with this provider.
If not specified, will default to false.</p>
</div>
</div>

## <a name="AuthenticationProviderSessionOptions"></a><span class="code-item" id=4408>AuthenticationProviderSessionOptions</span>

<div class="comment"><p>The options passed in to the <a href="#AuthenticationProvider.getSessions">AuthenticationProvider.getSessions</a> and
<a href="#AuthenticationProvider.createSession">AuthenticationProvider.createSession</a> call.</p>
</div>

#### Properties

<a name="AuthenticationProviderSessionOptions.account"></a><span class="ts" id=4409 data-target="#details-4409" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">account</span><span>?</span><span>: </span><a class="type-ref" href="#AuthenticationSessionAccountInformation">AuthenticationSessionAccountInformation</a></span>
<div class="details collapse" id="details-4409">
<div class="comment"><p>The account that is being asked about. If this is passed in, the provider should
attempt to return the sessions that are only related to this account.</p>
</div>
</div>
