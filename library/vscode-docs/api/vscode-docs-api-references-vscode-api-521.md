---
title: "VS Code API: <a name=\"SignatureHelpTriggerKind\"></a><span class=\"code-item\" id=1208>SignatureHelpTriggerKind</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"SignatureHelpTriggerKind\"></a><span class=\"code-item\" id=1208>SignatureHelpTriggerKind</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-520.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-522.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="SignatureHelpTriggerKind"></a><span class="code-item" id=1208>SignatureHelpTriggerKind</span>.

## <a name="SignatureHelpTriggerKind"></a><span class="code-item" id=1208>SignatureHelpTriggerKind</span>

<div class="comment"><p>How a <a href="#SignatureHelpProvider">SignatureHelpProvider</a> was triggered.</p>
</div>

#### Enumeration Members

<a name="SignatureHelpTriggerKind.Invoke"></a><span class="ts" id=1209 data-target="#details-1209" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Invoke</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-1209">
<div class="comment"><p>Signature help was invoked manually by the user or by a command.</p>
</div>
</div>

<a name="SignatureHelpTriggerKind.TriggerCharacter"></a><span class="ts" id=1210 data-target="#details-1210" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">TriggerCharacter</span><span>: </span><span class="type-literal">2</span></span>
<div class="details collapse" id="details-1210">
<div class="comment"><p>Signature help was triggered by a trigger character.</p>
</div>
</div>

<a name="SignatureHelpTriggerKind.ContentChange"></a><span class="ts" id=1211 data-target="#details-1211" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">ContentChange</span><span>: </span><span class="type-literal">3</span></span>
<div class="details collapse" id="details-1211">
<div class="comment"><p>Signature help was triggered by the cursor moving or by the document content changing.</p>
</div>
</div>

## <a name="SignatureInformation"></a><span class="code-item" id=1193>SignatureInformation</span>

<div class="comment"><p>Represents the signature of something callable. A signature
can have a label, like a function-name, a doc-comment, and
a set of parameters.</p>
</div>

#### Constructors

<a name="SignatureInformation.SignatureInformation"></a><span class="ts" id=1195 data-target="#details-1195" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">SignatureInformation</span><span>(</span><span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">documentation</span><span>?</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#MarkdownString">MarkdownString</a><span>)</span><span>: </span><a class="type-ref" href="#SignatureInformation">SignatureInformation</a></span>
<div class="details collapse" id="details-1195">
<div class="comment"><p>Creates a new signature information object.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>A label string.</p>
</div></td></tr>
<tr><td><span class="ident">documentation</span><span>?</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#MarkdownString">MarkdownString</a></td><td><div class="comment"><p>A doc string.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#SignatureInformation">SignatureInformation</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties
