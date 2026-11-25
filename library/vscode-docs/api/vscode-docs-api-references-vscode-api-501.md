---
title: "VS Code API: <a name=\"SecretStorage\"></a><span class=\"code-item\" id=2105>SecretStorage</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"SecretStorage\"></a><span class=\"code-item\" id=2105>SecretStorage</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-500.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-502.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="SecretStorage"></a><span class="code-item" id=2105>SecretStorage</span>.

## <a name="SecretStorage"></a><span class="code-item" id=2105>SecretStorage</span>

<div class="comment"><p>Represents a storage utility for secrets (or any information that is sensitive)
that will be stored encrypted. The implementation of the secret storage will
be different on each platform and the secrets will not be synced across
machines.</p>
</div>

#### Events

<a name="SecretStorage.onDidChange"></a><span class="ts" id=2118 data-target="#details-2118" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChange</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#SecretStorageChangeEvent">SecretStorageChangeEvent</a>&gt;</span>
<div class="details collapse" id="details-2118">
<div class="comment"><p>Fires when a secret is stored or deleted.</p>
</div>
</div>

#### Methods

<a name="SecretStorage.delete"></a><span class="ts" id=2116 data-target="#details-2116" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">delete</span><span>(</span><span class="ident">key</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-2116">
<div class="comment"><p>Remove a secret from storage.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">key</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The key the secret was stored under.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="SecretStorage"></a><span class="code-item" id=2105>SecretStorage</span> (cont. 1)

<a name="SecretStorage.get"></a><span class="ts" id=2109 data-target="#details-2109" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">get</span><span>(</span><span class="ident">key</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">string</span>&gt;</span>
<div class="details collapse" id="details-2109">
<div class="comment"><p>Retrieve a secret that was stored with key. Returns undefined if there
is no password matching that key.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">key</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The key the secret was stored under.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">string</span>&gt;</td><td><div class="comment"><p>The stored value or <code>undefined</code>.</p>
</div></td></tr>
</table>
</div>
</div>

<a name="SecretStorage.keys"></a><span class="ts" id=2107 data-target="#details-2107" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">keys</span><span>(</span><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">string</span>[]&gt;</span>
<div class="details collapse" id="details-2107">
<div class="comment"><p>Retrieve the keys of all the secrets stored by this extension.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">string</span>[]&gt;</td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
