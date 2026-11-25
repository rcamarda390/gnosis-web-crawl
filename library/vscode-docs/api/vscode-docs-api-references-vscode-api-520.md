---
title: "VS Code API: <a name=\"SignatureHelpProvider\"></a><span class=\"code-item\" id=1217>SignatureHelpProvider</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"SignatureHelpProvider\"></a><span class=\"code-item\" id=1217>SignatureHelpProvider</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-519.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-521.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="SignatureHelpProvider"></a><span class="code-item" id=1217>SignatureHelpProvider</span> (cont. 1).

## <a name="SignatureHelpProvider"></a><span class="code-item" id=1217>SignatureHelpProvider</span> (cont. 1)

<a name="SignatureHelpProvider.provideSignatureHelp"></a><span class="ts" id=1219 data-target="#details-1219" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">provideSignatureHelp</span><span>(</span><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a>, <span class="ident">position</span><span>: </span><a class="type-ref" href="#Position">Position</a>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a>, <span class="ident">context</span><span>: </span><a class="type-ref" href="#SignatureHelpContext">SignatureHelpContext</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#SignatureHelp">SignatureHelp</a>&gt;</span>
<div class="details collapse" id="details-1219">
<div class="comment"><p>Provide help for the signature at the given position and document.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a></td><td><div class="comment"><p>The document in which the command was invoked.</p>
</div></td></tr>
<tr><td><span class="ident">position</span><span>: </span><a class="type-ref" href="#Position">Position</a></td><td><div class="comment"><p>The position at which the command was invoked.</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token.</p>
</div></td></tr>
<tr><td><span class="ident">context</span><span>: </span><a class="type-ref" href="#SignatureHelpContext">SignatureHelpContext</a></td><td><div class="comment"><p>Information about how signature help was triggered.</p>

## <a name="SignatureHelpProvider"></a><span class="code-item" id=1217>SignatureHelpProvider</span> (cont. 2)

</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#SignatureHelp">SignatureHelp</a>&gt;</td><td><div class="comment"><p>Signature help or a thenable that resolves to such. The lack of a result can be
signaled by returning <code>undefined</code> or <code>null</code>.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="SignatureHelpProviderMetadata"></a><span class="code-item" id=1224>SignatureHelpProviderMetadata</span>

<div class="comment"><p>Metadata about a registered <a href="#SignatureHelpProvider">SignatureHelpProvider</a>.</p>
</div>

#### Properties

<a name="SignatureHelpProviderMetadata.retriggerCharacters"></a><span class="ts" id=1226 data-target="#details-1226" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">retriggerCharacters</span><span>: </span>readonly <span class="type-intrinsic">string</span>[]</span>
<div class="details collapse" id="details-1226">
<div class="comment"><p>List of characters that re-trigger signature help.</p>
<p>These trigger characters are only active when signature help is already showing. All trigger characters
are also counted as re-trigger characters.</p>
</div>
</div>

<a name="SignatureHelpProviderMetadata.triggerCharacters"></a><span class="ts" id=1225 data-target="#details-1225" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">triggerCharacters</span><span>: </span>readonly <span class="type-intrinsic">string</span>[]</span>
<div class="details collapse" id="details-1225">
<div class="comment"><p>List of characters that trigger signature help.</p>
</div>
</div>
