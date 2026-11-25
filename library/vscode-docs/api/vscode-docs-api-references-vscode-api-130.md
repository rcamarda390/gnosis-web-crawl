---
title: "VS Code API: <a name=\"AuthenticationGetSessionOptions\"></a><span class=\"code-item\" id=4388>AuthenticationGetSessionOptio"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"AuthenticationGetSessionOptions\"></a><span class=\"code-item\" id=4388>AuthenticationGetSessionOptio."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-129.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-131.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="AuthenticationGetSessionOptions"></a><span class="code-item" id=4388>AuthenticationGetSessionOptio.

## <a name="AuthenticationGetSessionOptions"></a><span class="code-item" id=4388>AuthenticationGetSessionOptions</span> (cont. 3)

<a name="AuthenticationGetSessionOptions.forceNewSession"></a><span class="ts" id=4391 data-target="#details-4391" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">forceNewSession</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span> &#124; <a class="type-ref" href="#AuthenticationGetSessionPresentationOptions">AuthenticationGetSessionPresentationOptions</a></span>
<div class="details collapse" id="details-4391">
<div class="comment"><p>Whether we should attempt to reauthenticate even if there is already a session available.</p>
<p>If true, a modal dialog will be shown asking the user to sign in again. This is mostly used for scenarios
where the token needs to be re minted because it has lost some authorization.</p>
<p>If you provide options, you will also see the dialog but with the additional context provided.</p>
<p>If there are no existing sessions and forceNewSession is true, it will behave identically to
<a href="#AuthenticationGetSessionOptions.createIfNone">createIfNone</a>.</p>
<p>This defaults to false.</p>
</div>
</div>

<a name="AuthenticationGetSessionOptions.silent"></a><span class="ts" id=4392 data-target="#details-4392" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">silent</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-4392">
<div class="comment"><p>Whether we should show the indication to sign in in the Accounts menu.</p>
<p>If false, the user will be shown a badge on the Accounts menu with an option to sign in for the extension.
If true, no indication will be shown.</p>
<p>Defaults to false.</p>
<p>Note: you cannot use this option with any other options that prompt the user like <a href="#AuthenticationGetSessionOptions.createIfNone">createIfNone</a>.</p>
</div>
</div>

## <a name="AuthenticationGetSessionPresentationOptions"></a><span class="code-item" id=4385>AuthenticationGetSessionPresentationOptions</span>

<div class="comment"><p>Optional options to be used when calling <a href="#authentication.getSession">authentication.getSession</a> with interactive options <code>forceNewSession</code> &amp; <code>createIfNone</code>.</p>
</div>

#### Properties

<a name="AuthenticationGetSessionPresentationOptions.detail"></a><span class="ts" id=4386 data-target="#details-4386" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">detail</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4386">
<div class="comment"><p>An optional message that will be displayed to the user when we ask to re-authenticate. Providing additional context
as to why you are asking a user to re-authenticate can help increase the odds that they will accept.</p>
</div>
</div>

## <a name="AuthenticationProvider"></a><span class="code-item" id=4410>AuthenticationProvider</span>

<div class="comment"><p>A provider for performing authentication to a service.</p>
</div>

#### Events

<a name="AuthenticationProvider.onDidChangeSessions"></a><span class="ts" id=4411 data-target="#details-4411" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeSessions</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#AuthenticationProviderAuthenticationSessionsChangeEvent">AuthenticationProviderAuthenticationSessionsChangeEvent</a>&gt;</span>
<div class="details collapse" id="details-4411">
<div class="comment"><p>An <a href="#Event">Event</a> which fires when the array of sessions has changed, or data
within a session has changed.</p>
</div>
</div>

#### Methods
