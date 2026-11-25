---
title: "VS Code API: <a name=\"LanguageModelToolInvocationOptions\"></a><span class=\"code-item\" id=5214>LanguageModelToolInvocatio"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"LanguageModelToolInvocationOptions\"></a><span class=\"code-item\" id=5214>LanguageModelToolInvocatio."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-384.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-386.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="LanguageModelToolInvocationOptions"></a><span class="code-item" id=5214>LanguageModelToolInvocatio.

## <a name="LanguageModelToolInvocationOptions"></a><span class="code-item" id=5214>LanguageModelToolInvocationOptions&lt;T&gt;</span>

<div class="comment"><p>Options provided for tool invocation.</p>
</div>

#### Properties

<a name="LanguageModelToolInvocationOptions.input"></a><span class="ts" id=5217 data-target="#details-5217" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">input</span><span>: </span><span class="type-ref">T</span></span>
<div class="details collapse" id="details-5217">
<div class="comment"><p>The input with which to invoke the tool. The input must match the schema defined in
<a href="#LanguageModelToolInformation.inputSchema">LanguageModelToolInformation.inputSchema</a></p>
</div>
</div>

<a name="LanguageModelToolInvocationOptions.tokenizationOptions"></a><span class="ts" id=5218 data-target="#details-5218" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">tokenizationOptions</span><span>?</span><span>: </span><a class="type-ref" href="#LanguageModelToolTokenizationOptions">LanguageModelToolTokenizationOptions</a></span>
<div class="details collapse" id="details-5218">
<div class="comment"><p>Options to hint at how many tokens the tool should return in its response, and enable the tool to count tokens
accurately.</p>
</div>
</div>

## <a name="LanguageModelToolInvocationOptions"></a><span class="code-item" id=5214>LanguageModelToolInvocationOptions&lt;T&gt;</span> (cont. 1)

<a name="LanguageModelToolInvocationOptions.toolInvocationToken"></a><span class="ts" id=5216 data-target="#details-5216" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">toolInvocationToken</span><span>: </span><span class="type-intrinsic">undefined</span></span>
<div class="details collapse" id="details-5216">
<div class="comment"><p>An opaque object that ties a tool invocation to a chat request from a <a href="#ChatParticipant">chat participant</a>.</p>
<p>The <em>only</em> way to get a valid tool invocation token is using the provided <a href="#ChatRequest.toolInvocationToken">toolInvocationToken</a>
from a chat request. In that case, a progress bar will be automatically shown for the tool invocation in the chat response view, and if
the tool requires user confirmation, it will show up inline in the chat view.</p>
<p>If the tool is being invoked outside of a chat request, <code>undefined</code> should be passed instead, and no special UI except for
confirmations will be shown.</p>
<p><em>Note</em> that a tool that invokes another tool during its invocation, can pass along the <code>toolInvocationToken</code> that it received.</p>
</div>
</div>

## <a name="LanguageModelToolInvocationPrepareOptions"></a><span class="code-item" id=5230>LanguageModelToolInvocationPrepareOptions&lt;T&gt;</span>

<div class="comment"><p>Options for <a href="#LanguageModelTool.prepareInvocation">LanguageModelTool.prepareInvocation</a>.</p>
</div>

#### Properties

<a name="LanguageModelToolInvocationPrepareOptions.input"></a><span class="ts" id=5232 data-target="#details-5232" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">input</span><span>: </span><span class="type-ref">T</span></span>
<div class="details collapse" id="details-5232">
<div class="comment"><p>The input that the tool is being invoked with.</p>
</div>
</div>
