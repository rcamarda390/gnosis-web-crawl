---
title: "VS Code API: <a name=\"LanguageModelChatMessage\"></a><span class=\"code-item\" id=4981>LanguageModelChatMessage</span> (con"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"LanguageModelChatMessage\"></a><span class=\"code-item\" id=4981>LanguageModelChatMessage</span> (con."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-366.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-368.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="LanguageModelChatMessage"></a><span class="code-item" id=4981>LanguageModelChatMessage</span> (con.

## <a name="LanguageModelChatMessage"></a><span class="code-item" id=4981>LanguageModelChatMessage</span> (cont. 2)

<a name="LanguageModelChatMessage.User"></a><span class="ts" id=4983 data-target="#details-4983" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">User</span><span>(</span><span class="ident">content</span><span>: </span><span class="type-intrinsic">string</span> &#124; Array&lt;<a class="type-ref" href="#LanguageModelTextPart">LanguageModelTextPart</a> &#124; <a class="type-ref" href="#LanguageModelToolResultPart">LanguageModelToolResultPart</a> &#124; <a class="type-ref" href="#LanguageModelDataPart">LanguageModelDataPart</a>&gt;, <span class="ident">name</span><span>?</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#LanguageModelChatMessage">LanguageModelChatMessage</a></span>
<div class="details collapse" id="details-4983">
<div class="comment"><p>Utility to create a new user message.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">content</span><span>: </span><span class="type-intrinsic">string</span> &#124; Array&lt;<a class="type-ref" href="#LanguageModelTextPart">LanguageModelTextPart</a> &#124; <a class="type-ref" href="#LanguageModelToolResultPart">LanguageModelToolResultPart</a> &#124; <a class="type-ref" href="#LanguageModelDataPart">LanguageModelDataPart</a>&gt;</td><td><div class="comment"><p>The content of the message.</p>
</div></td></tr>
<tr><td><span class="ident">name</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The optional name of a user for the message.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#LanguageModelChatMessage">LanguageModelChatMessage</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Constructors

## <a name="LanguageModelChatMessage"></a><span class="code-item" id=4981>LanguageModelChatMessage</span> (cont. 3)

<a name="LanguageModelChatMessage.LanguageModelChatMessage"></a><span class="ts" id=4991 data-target="#details-4991" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">LanguageModelChatMessage</span><span>(</span><span class="ident">role</span><span>: </span><a class="type-ref" href="#LanguageModelChatMessageRole">LanguageModelChatMessageRole</a>, <span class="ident">content</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#LanguageModelInputPart">LanguageModelInputPart</a>[], <span class="ident">name</span><span>?</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#LanguageModelChatMessage">LanguageModelChatMessage</a></span>
<div class="details collapse" id="details-4991">
<div class="comment"><p>Create a new user message.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">role</span><span>: </span><a class="type-ref" href="#LanguageModelChatMessageRole">LanguageModelChatMessageRole</a></td><td><div class="comment"><p>The role of the message.</p>
</div></td></tr>
<tr><td><span class="ident">content</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#LanguageModelInputPart">LanguageModelInputPart</a>[]</td><td><div class="comment"><p>The content of the message.</p>
</div></td></tr>
<tr><td><span class="ident">name</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The optional name of a user for the message.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#LanguageModelChatMessage">LanguageModelChatMessage</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties
