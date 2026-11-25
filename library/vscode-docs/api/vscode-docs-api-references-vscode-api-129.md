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
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-128.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-130.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="AuthenticationGetSessionOptions"></a><span class="code-item" id=4388>AuthenticationGetSessionOptio.

## <a name="AuthenticationGetSessionOptions"></a><span class="code-item" id=4388>AuthenticationGetSessionOptions</span>

<div class="comment"><p>Options to be used when getting an <a href="#AuthenticationSession">AuthenticationSession</a> from an <a href="#AuthenticationProvider">AuthenticationProvider</a>.</p>
</div>

#### Properties

<a name="AuthenticationGetSessionOptions.account"></a><span class="ts" id=4393 data-target="#details-4393" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">account</span><span>?</span><span>: </span><a class="type-ref" href="#AuthenticationSessionAccountInformation">AuthenticationSessionAccountInformation</a></span>
<div class="details collapse" id="details-4393">
<div class="comment"><p>The account that you would like to get a session for. This is passed down to the Authentication Provider to be used for creating the correct session.</p>
</div>
</div>

## <a name="AuthenticationGetSessionOptions"></a><span class="code-item" id=4388>AuthenticationGetSessionOptions</span> (cont. 1)

<a name="AuthenticationGetSessionOptions.clearSessionPreference"></a><span class="ts" id=4389 data-target="#details-4389" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">clearSessionPreference</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-4389">
<div class="comment"><p>Whether the existing session preference should be cleared.</p>
<p>For authentication providers that support being signed into multiple accounts at once, the user will be
prompted to select an account to use when <a href="#authentication.getSession">getSession</a> is called. This preference
is remembered until <a href="#authentication.getSession">getSession</a> is called with this flag.</p>
<p>Note:
The preference is extension specific. So if one extension calls <a href="#authentication.getSession">getSession</a>, it will not
affect the session preference for another extension calling <a href="#authentication.getSession">getSession</a>. Additionally,
the preference is set for the current workspace and also globally. This means that new workspaces will use the &quot;global&quot;
value at first and then when this flag is provided, a new value can be set for that workspace. This also means
that pre-existing workspaces will not lose their preference if a new workspace sets this flag.</p>
<p>Defaults to false.</p>
</div>
</div>

## <a name="AuthenticationGetSessionOptions"></a><span class="code-item" id=4388>AuthenticationGetSessionOptions</span> (cont. 2)

<a name="AuthenticationGetSessionOptions.createIfNone"></a><span class="ts" id=4390 data-target="#details-4390" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">createIfNone</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span> &#124; <a class="type-ref" href="#AuthenticationGetSessionPresentationOptions">AuthenticationGetSessionPresentationOptions</a></span>
<div class="details collapse" id="details-4390">
<div class="comment"><p>Whether login should be performed if there is no matching session.</p>
<p>If true, a modal dialog will be shown asking the user to sign in. If false, a numbered badge will be shown
on the accounts activity bar icon. An entry for the extension will be added under the menu to sign in. This
allows quietly prompting the user to sign in.</p>
<p>If you provide options, you will also see the dialog but with the additional context provided.</p>
<p>If there is a matching session but the extension has not been granted access to it, setting this to true
will also result in an immediate modal dialog, and false will add a numbered badge to the accounts icon.</p>
<p>Defaults to false.</p>
<p>Note: you cannot use this option with <a href="#AuthenticationGetSessionOptions.silent">silent</a>.</p>
</div>
</div>
