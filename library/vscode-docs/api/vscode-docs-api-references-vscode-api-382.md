---
title: "VS Code API: <a name=\"LanguageModelTool\"></a><span class=\"code-item\" id=5233>LanguageModelTool&lt;T&gt;</span> (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"LanguageModelTool\"></a><span class=\"code-item\" id=5233>LanguageModelTool&lt;T&gt;</span> (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-381.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-383.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="LanguageModelTool"></a><span class="code-item" id=5233>LanguageModelTool&lt;T&gt;</span> (cont. 2).

## <a name="LanguageModelTool"></a><span class="code-item" id=5233>LanguageModelTool&lt;T&gt;</span> (cont. 2)

<a name="LanguageModelTool.prepareInvocation"></a><span class="ts" id=5240 data-target="#details-5240" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">prepareInvocation</span><span>(</span><span class="ident">options</span><span>: </span><a class="type-ref" href="#LanguageModelToolInvocationPrepareOptions&amp;lt;T&amp;gt;">LanguageModelToolInvocationPrepareOptions</a>&lt;<span class="type-ref">T</span>&gt;, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#PreparedToolInvocation">PreparedToolInvocation</a>&gt;</span>
<div class="details collapse" id="details-5240">
<div class="comment"><p>Called once before a tool is invoked. It&#39;s recommended to implement this to customize the progress message that appears
while the tool is running, and to provide a more useful message with context from the invocation input. Can also
signal that a tool needs user confirmation before running, if appropriate.</p>
<ul>
<li><em>Note 1:</em> Must be free of side-effects.</li>
<li><em>Note 2:</em> A call to <code>prepareInvocation</code> is not necessarily followed by a call to <code>invoke</code>.</li>
</ul>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">options</span><span>: </span><a class="type-ref" href="#LanguageModelToolInvocationPrepareOptions&amp;lt;T&amp;gt;">LanguageModelToolInvocationPrepareOptions</a>&lt;<span class="type-ref">T</span>&gt;</td><td><div class="comment"></div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"></div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>

## <a name="LanguageModelTool"></a><span class="code-item" id=5233>LanguageModelTool&lt;T&gt;</span> (cont. 3)

<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#PreparedToolInvocation">PreparedToolInvocation</a>&gt;</td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="LanguageModelToolCallPart"></a><span class="code-item" id=5163>LanguageModelToolCallPart</span>

<div class="comment"><p>A language model response part indicating a tool call, returned from a <a href="#LanguageModelChatResponse">LanguageModelChatResponse</a>, and also can be
included as a content part on a <a href="#LanguageModelChatMessage">LanguageModelChatMessage</a>, to represent a previous tool call in a chat request.</p>
</div>

#### Constructors
