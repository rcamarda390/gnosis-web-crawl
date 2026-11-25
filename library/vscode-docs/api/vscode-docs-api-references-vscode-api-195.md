---
title: "VS Code API: <a name=\"CompletionItemProvider\"></a><span class=\"code-item\" id=1300>CompletionItemProvider&lt;T&gt;</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"CompletionItemProvider\"></a><span class=\"code-item\" id=1300>CompletionItemProvider&lt;T&gt;</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-194.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-196.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="CompletionItemProvider"></a><span class="code-item" id=1300>CompletionItemProvider&lt;T&gt;</span>.

## <a name="CompletionItemProvider"></a><span class="code-item" id=1300>CompletionItemProvider&lt;T&gt;</span> (cont. 1)

<a name="CompletionItemProvider.provideCompletionItems"></a><span class="ts" id=1303 data-target="#details-1303" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">provideCompletionItems</span><span>(</span><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a>, <span class="ident">position</span><span>: </span><a class="type-ref" href="#Position">Position</a>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a>, <span class="ident">context</span><span>: </span><a class="type-ref" href="#CompletionContext">CompletionContext</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#CompletionList&amp;lt;T&amp;gt;">CompletionList</a>&lt;<span class="type-ref">T</span>&gt; &#124; <span class="type-ref">T</span>[]&gt;</span>
<div class="details collapse" id="details-1303">
<div class="comment"><p>Provide completion items for the given position and document.</p>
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

## <a name="CompletionItemProvider"></a><span class="code-item" id=1300>CompletionItemProvider&lt;T&gt;</span> (cont. 2)

<tr><td><span class="ident">context</span><span>: </span><a class="type-ref" href="#CompletionContext">CompletionContext</a></td><td><div class="comment"><p>How the completion was triggered.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#CompletionList&amp;lt;T&amp;gt;">CompletionList</a>&lt;<span class="type-ref">T</span>&gt; &#124; <span class="type-ref">T</span>[]&gt;</td><td><div class="comment"><p>An array of completions, a <a href="#CompletionList">completion list</a>, or a thenable that resolves to either.
The lack of a result can be signaled by returning <code>undefined</code>, <code>null</code>, or an empty array.</p>
</div></td></tr>
</table>
</div>
</div>
