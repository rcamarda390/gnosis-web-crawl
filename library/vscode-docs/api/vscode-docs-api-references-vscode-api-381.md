---
title: "VS Code API: <a name=\"LanguageModelTextPart\"></a><span class=\"code-item\" id=5179>LanguageModelTextPart</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"LanguageModelTextPart\"></a><span class=\"code-item\" id=5179>LanguageModelTextPart</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-380.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-382.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="LanguageModelTextPart"></a><span class="code-item" id=5179>LanguageModelTextPart</span>.

## <a name="LanguageModelTextPart"></a><span class="code-item" id=5179>LanguageModelTextPart</span>

<div class="comment"><p>A language model response part containing a piece of text, returned from a <a href="#LanguageModelChatResponse">LanguageModelChatResponse</a>.</p>
</div>

#### Constructors

<a name="LanguageModelTextPart.LanguageModelTextPart"></a><span class="ts" id=5181 data-target="#details-5181" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">LanguageModelTextPart</span><span>(</span><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#LanguageModelTextPart">LanguageModelTextPart</a></span>
<div class="details collapse" id="details-5181">
<div class="comment"><p>Construct a text part with the given content.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The text content of the part.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#LanguageModelTextPart">LanguageModelTextPart</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

<a name="LanguageModelTextPart.value"></a><span class="ts" id=5183 data-target="#details-5183" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-5183">
<div class="comment"><p>The text content of the part.</p>
</div>
</div>

## <a name="LanguageModelTool"></a><span class="code-item" id=5233>LanguageModelTool&lt;T&gt;</span>

<div class="comment"><p>A tool that can be invoked by a call to a <a href="#LanguageModelChat">LanguageModelChat</a>.</p>
</div>

#### Methods

## <a name="LanguageModelTool"></a><span class="code-item" id=5233>LanguageModelTool&lt;T&gt;</span> (cont. 1)

<a name="LanguageModelTool.invoke"></a><span class="ts" id=5236 data-target="#details-5236" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">invoke</span><span>(</span><span class="ident">options</span><span>: </span><a class="type-ref" href="#LanguageModelToolInvocationOptions&amp;lt;T&amp;gt;">LanguageModelToolInvocationOptions</a>&lt;<span class="type-ref">T</span>&gt;, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#LanguageModelToolResult">LanguageModelToolResult</a>&gt;</span>
<div class="details collapse" id="details-5236">
<div class="comment"><p>Invoke the tool with the given input and return a result.</p>
<p>The provided <a href="#LanguageModelToolInvocationOptions.input">LanguageModelToolInvocationOptions.input</a> has been validated against the declared schema.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">options</span><span>: </span><a class="type-ref" href="#LanguageModelToolInvocationOptions&amp;lt;T&amp;gt;">LanguageModelToolInvocationOptions</a>&lt;<span class="type-ref">T</span>&gt;</td><td><div class="comment"></div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"></div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#LanguageModelToolResult">LanguageModelToolResult</a>&gt;</td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
