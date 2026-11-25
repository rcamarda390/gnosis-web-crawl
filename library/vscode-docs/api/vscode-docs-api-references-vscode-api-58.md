---
title: "VS Code API: lm"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: lm."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-57.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-59.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: lm.

## lm

<div class="comment"><p>Namespace for language model related functionality.</p>
</div>

#### Variables

<a name="lm.tools"></a><span class="ts" id=5150 data-target="#details-5150" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">tools</span><span>: </span>readonly <a class="type-ref" href="#LanguageModelToolInformation">LanguageModelToolInformation</a>[]</span>
<div class="details collapse" id="details-5150">
<div class="comment"><p>A list of all available tools that were registered by all extensions using <a href="#lm.registerTool">lm.registerTool</a>. They can be called
with <a href="#lm.invokeTool">lm.invokeTool</a> with input that match their declared <code>inputSchema</code>.</p>
</div>
</div>

#### Events

<a name="lm.onDidChangeChatModels"></a><span class="ts" id=5149 data-target="#details-5149" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeChatModels</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-5149">
<div class="comment"><p>An event that is fired when the set of available chat models changes.</p>
</div>
</div>

#### Functions

## lm (cont. 1)

<a name="lm.invokeTool"></a><span class="ts" id=5137 data-target="#details-5137" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">invokeTool</span><span>(</span><span class="ident">name</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">options</span><span>: </span><a class="type-ref" href="#LanguageModelToolInvocationOptions&amp;lt;T&amp;gt;">LanguageModelToolInvocationOptions</a>&lt;<span class="type-intrinsic">object</span>&gt;, <span class="ident">token</span><span>?</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#LanguageModelToolResult">LanguageModelToolResult</a>&gt;</span>
<div class="details collapse" id="details-5137">
<div class="comment"><p>Invoke a tool listed in <a href="#lm.tools">lm.tools</a> by name with the given input. The input will be validated against
the schema declared by the tool</p>
<p>A tool can be invoked by a chat participant, in the context of handling a chat request, or globally by any extension in
any custom flow.</p>
<p>In the former case, the caller shall pass the
<a href="#LanguageModelToolInvocationOptions.toolInvocationToken">toolInvocationToken</a>, which comes from a
<a href="#ChatRequest.toolInvocationToken">chat request</a>. This makes sure the chat UI shows the tool invocation for the
correct conversation.</p>
<p>A tool <a href="#LanguageModelToolResult">result</a> is an array of <a href="#LanguageModelTextPart">text-</a> and
<a href="#LanguageModelPromptTsxPart">prompt-tsx</a>-parts. If the tool caller is using <code>vscode/prompt-tsx</code>, it can
incorporate the response parts into its prompt using a <code>ToolResult</code>. If not, the parts can be passed along to the
