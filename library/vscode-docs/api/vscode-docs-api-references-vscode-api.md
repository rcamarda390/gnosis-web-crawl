---
title: "VS Code API"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-2.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API.

VS Code API is a set of JavaScript APIs that you can invoke in your Visual Studio Code extension. This page lists all VS Code APIs available to extension authors.

## API namespaces and classes

This listing is compiled from the [vscode.d.ts](https://github.com/microsoft/vscode/blob/main/src/vscode-dts/vscode.d.ts) file from the VS Code repository.

## authentication

<div class="comment"><p>Namespace for authentication.</p>
</div>

#### Events

<a name="authentication.onDidChangeSessions"></a><span class="ts" id=4450 data-target="#details-4450" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeSessions</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#AuthenticationSessionsChangeEvent">AuthenticationSessionsChangeEvent</a>&gt;</span>
<div class="details collapse" id="details-4450">
<div class="comment"><p>An <a href="#Event">Event</a> which fires when the authentication sessions of an authentication provider have
been added, removed, or changed.</p>
</div>
</div>

#### Functions

## authentication (cont. 1)

<a name="authentication.getAccounts"></a><span class="ts" id=4442 data-target="#details-4442" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">getAccounts</span><span>(</span><span class="ident">providerId</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;readonly <a class="type-ref" href="#AuthenticationSessionAccountInformation">AuthenticationSessionAccountInformation</a>[]&gt;</span>
<div class="details collapse" id="details-4442">
<div class="comment"><p>Get all accounts that the user is logged in to for the specified provider.
Use this paired with <a href="#authentication.getSession">getSession</a> in order to get an authentication session for a specific account.</p>
<p>Currently, there are only two authentication providers that are contributed from built in extensions
to the editor that implement GitHub and Microsoft authentication: their providerId&#39;s are &#39;github&#39; and &#39;microsoft&#39;.</p>
<p>Note: Getting accounts does not imply that your extension has access to that account or its authentication sessions. You can verify access to the account by calling <a href="#authentication.getSession">getSession</a>.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">providerId</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The id of the provider to use</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;readonly <a class="type-ref" href="#AuthenticationSessionAccountInformation">AuthenticationSessionAccountInformation</a>[]&gt;</td><td><div class="comment"><p>A thenable that resolves to a readonly array of authentication accounts.</p>
</div></td></tr>
</table>
</div>
</div>
