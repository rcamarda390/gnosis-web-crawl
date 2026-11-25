---
title: "VS Code API: lm (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: lm (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-58.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-60.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: lm (cont. 2).

## lm (cont. 2)

<a href="#LanguageModelChat">LanguageModelChat</a> via a user message with a <a href="#LanguageModelToolResultPart">LanguageModelToolResultPart</a>.</p>
<p>If a chat participant wants to preserve tool results for requests across multiple turns, it can store tool results in
the <a href="#ChatResult.metadata">ChatResult.metadata</a> returned from the handler and retrieve them on the next turn from
<a href="#ChatResponseTurn.result">ChatResponseTurn.result</a>.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">name</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The name of the tool to call.</p>
</div></td></tr>
<tr><td><span class="ident">options</span><span>: </span><a class="type-ref" href="#LanguageModelToolInvocationOptions&amp;lt;T&amp;gt;">LanguageModelToolInvocationOptions</a>&lt;<span class="type-intrinsic">object</span>&gt;</td><td><div class="comment"><p>The options to use when invoking the tool.</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>?</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token. See <a href="#CancellationTokenSource">CancellationTokenSource</a> for how to create one.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#LanguageModelToolResult">LanguageModelToolResult</a>&gt;</td><td><div class="comment"><p>The result of the tool invocation.</p>
</div></td></tr>
</table>
</div>
</div>

## lm (cont. 3)

<a name="lm.registerLanguageModelChatProvider"></a><span class="ts" id=5146 data-target="#details-5146" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">registerLanguageModelChatProvider</span><span>(</span><span class="ident">vendor</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">provider</span><span>: </span><a class="type-ref" href="#LanguageModelChatProvider&amp;lt;T&amp;gt;">LanguageModelChatProvider</a><span>)</span><span>: </span><a class="type-ref" href="#Disposable">Disposable</a></span>
<div class="details collapse" id="details-5146">
<div class="comment"><p>Registers a <a href="#LanguageModelChatProvider">LanguageModelChatProvider</a>
Note: You must also define the language model chat provider via the <code>languageModelChatProviders</code> contribution point in package.json</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">vendor</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The vendor for this provider. Must be globally unique. An example is <code>copilot</code> or <code>openai</code>.</p>
</div></td></tr>
<tr><td><span class="ident">provider</span><span>: </span><a class="type-ref" href="#LanguageModelChatProvider&amp;lt;T&amp;gt;">LanguageModelChatProvider</a></td><td><div class="comment"><p>The provider to register</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Disposable">Disposable</a></td><td><div class="comment"><p>A disposable that unregisters the provider when disposed</p>
</div></td></tr>
</table>
</div>
</div>
