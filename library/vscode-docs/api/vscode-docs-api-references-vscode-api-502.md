---
title: "VS Code API: <a name=\"SecretStorage\"></a><span class=\"code-item\" id=2105>SecretStorage</span> (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"SecretStorage\"></a><span class=\"code-item\" id=2105>SecretStorage</span> (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-501.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-503.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="SecretStorage"></a><span class="code-item" id=2105>SecretStorage</span> (cont. 2).

## <a name="SecretStorage"></a><span class="code-item" id=2105>SecretStorage</span> (cont. 2)

<a name="SecretStorage.store"></a><span class="ts" id=2112 data-target="#details-2112" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">store</span><span>(</span><span class="ident">key</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-2112">
<div class="comment"><p>Store a secret under a given key.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">key</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The key to store the secret under.</p>
</div></td></tr>
<tr><td><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The secret.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="SecretStorageChangeEvent"></a><span class="code-item" id=2103>SecretStorageChangeEvent</span>

<div class="comment"><p>The event data that is fired when a secret is added or removed.</p>
</div>

#### Properties

<a name="SecretStorageChangeEvent.key"></a><span class="ts" id=2104 data-target="#details-2104" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">key</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-2104">
<div class="comment"><p>The key of the secret that has changed.</p>
</div>
</div>

## <a name="SelectedCompletionInfo"></a><span class="code-item" id=1327>SelectedCompletionInfo</span>

<div class="comment"><p>Describes the currently selected completion item.</p>
</div>

#### Properties

<a name="SelectedCompletionInfo.range"></a><span class="ts" id=1328 data-target="#details-1328" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a></span>
<div class="details collapse" id="details-1328">
<div class="comment"><p>The range that will be replaced if this completion item is accepted.</p>
</div>
</div>

<a name="SelectedCompletionInfo.text"></a><span class="ts" id=1329 data-target="#details-1329" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">text</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-1329">
<div class="comment"><p>The text the range will be replaced with if this completion is accepted.</p>
</div>
</div>
