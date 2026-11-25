---
title: "VS Code API: <a name=\"LanguageModelChatInformation\"></a><span class=\"code-item\" id=5087>LanguageModelChatInformation</sp"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"LanguageModelChatInformation\"></a><span class=\"code-item\" id=5087>LanguageModelChatInformation</sp."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-365.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-367.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="LanguageModelChatInformation"></a><span class="code-item" id=5087>LanguageModelChatInformation</sp.

## <a name="LanguageModelChatInformation"></a><span class="code-item" id=5087>LanguageModelChatInformation</span> (cont. 2)

<a name="LanguageModelChatInformation.tooltip"></a><span class="ts" id=5091 data-target="#details-5091" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">tooltip</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-5091">
<div class="comment"><p>The tooltip to render when hovering the model. Used to provide more information about the model.</p>
</div>
</div>

<a name="LanguageModelChatInformation.version"></a><span class="ts" id=5093 data-target="#details-5093" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">version</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-5093">
<div class="comment"><p>Opaque version string of the model.
This is used as a lookup value in <a href="#LanguageModelChatSelector.version">LanguageModelChatSelector.version</a>
An example is how GPT 4o has multiple versions like 2024-11-20 and 2024-08-06</p>
</div>
</div>

## <a name="LanguageModelChatMessage"></a><span class="code-item" id=4981>LanguageModelChatMessage</span>

<div class="comment"><p>Represents a message in a chat. Can assume different roles, like user or assistant.</p>
</div>

#### Static

## <a name="LanguageModelChatMessage"></a><span class="code-item" id=4981>LanguageModelChatMessage</span> (cont. 1)

<a name="LanguageModelChatMessage.Assistant"></a><span class="ts" id=4987 data-target="#details-4987" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Assistant</span><span>(</span><span class="ident">content</span><span>: </span><span class="type-intrinsic">string</span> &#124; Array&lt;<a class="type-ref" href="#LanguageModelTextPart">LanguageModelTextPart</a> &#124; <a class="type-ref" href="#LanguageModelDataPart">LanguageModelDataPart</a> &#124; <a class="type-ref" href="#LanguageModelToolCallPart">LanguageModelToolCallPart</a>&gt;, <span class="ident">name</span><span>?</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#LanguageModelChatMessage">LanguageModelChatMessage</a></span>
<div class="details collapse" id="details-4987">
<div class="comment"><p>Utility to create a new assistant message.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">content</span><span>: </span><span class="type-intrinsic">string</span> &#124; Array&lt;<a class="type-ref" href="#LanguageModelTextPart">LanguageModelTextPart</a> &#124; <a class="type-ref" href="#LanguageModelDataPart">LanguageModelDataPart</a> &#124; <a class="type-ref" href="#LanguageModelToolCallPart">LanguageModelToolCallPart</a>&gt;</td><td><div class="comment"><p>The content of the message.</p>
</div></td></tr>
<tr><td><span class="ident">name</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The optional name of a user for the message.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#LanguageModelChatMessage">LanguageModelChatMessage</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
