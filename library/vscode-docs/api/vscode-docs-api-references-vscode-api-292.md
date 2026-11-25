---
title: "VS Code API: <a name=\"Extension\"></a><span class=\"code-item\" id=2046>Extension&lt;T&gt;</span> (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"Extension\"></a><span class=\"code-item\" id=2046>Extension&lt;T&gt;</span> (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-291.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-293.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="Extension"></a><span class="code-item" id=2046>Extension&lt;T&gt;</span> (cont. 2).

## <a name="Extension"></a><span class="code-item" id=2046>Extension&lt;T&gt;</span> (cont. 2)

<a name="Extension.packageJSON"></a><span class="ts" id=2052 data-target="#details-2052" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">packageJSON</span><span>: </span><span class="type-intrinsic">any</span></span>
<div class="details collapse" id="details-2052">
<div class="comment"><p>The parsed contents of the extension&#39;s package.json.</p>
</div>
</div>

#### Methods

<a name="Extension.activate"></a><span class="ts" id=2056 data-target="#details-2056" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">activate</span><span>(</span><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-ref">T</span>&gt;</span>
<div class="details collapse" id="details-2056">
<div class="comment"><p>Activates this extension and returns its public API.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-ref">T</span>&gt;</td><td><div class="comment"><p>A promise that will resolve when this extension has been activated.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="ExtensionContext"></a><span class="code-item" id=2061>ExtensionContext</span>

<div class="comment"><p>An extension context is a collection of utilities private to an
extension.</p>
<p>An instance of an <code>ExtensionContext</code> is provided as the first
parameter to the <code>activate</code>-call of an extension.</p>
</div>

#### Properties

<a name="ExtensionContext.environmentVariableCollection"></a><span class="ts" id=2075 data-target="#details-2075" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">environmentVariableCollection</span><span>: </span><a class="type-ref" href="#GlobalEnvironmentVariableCollection">GlobalEnvironmentVariableCollection</a></span>
<div class="details collapse" id="details-2075">
<div class="comment"><p>Gets the extension&#39;s global environment variable collection for this workspace, enabling changes to be
applied to terminal environment variables.</p>
</div>
</div>

<a name="ExtensionContext.extension"></a><span class="ts" id=2086 data-target="#details-2086" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">extension</span><span>: </span><a class="type-ref" href="#Extension&amp;lt;T&amp;gt;">Extension</a>&lt;<span class="type-intrinsic">any</span>&gt;</span>
<div class="details collapse" id="details-2086">
<div class="comment"><p>The current <code>Extension</code> instance.</p>
</div>
</div>

<a name="ExtensionContext.extensionMode"></a><span class="ts" id=2085 data-target="#details-2085" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">extensionMode</span><span>: </span><a class="type-ref" href="#ExtensionMode">ExtensionMode</a></span>
<div class="details collapse" id="details-2085">
<div class="comment"><p>The mode the extension is running in. See <a href="#ExtensionMode">ExtensionMode</a>
for possible values and scenarios.</p>
</div>
</div>
