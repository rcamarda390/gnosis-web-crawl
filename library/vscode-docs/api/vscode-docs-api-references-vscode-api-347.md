---
title: "VS Code API: <a name=\"InlineCompletionItemProvider\"></a><span class=\"code-item\" id=1312>InlineCompletionItemProvider</sp"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"InlineCompletionItemProvider\"></a><span class=\"code-item\" id=1312>InlineCompletionItemProvider</sp."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-346.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-348.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="InlineCompletionItemProvider"></a><span class="code-item" id=1312>InlineCompletionItemProvider</sp.

## <a name="InlineCompletionItemProvider"></a><span class="code-item" id=1312>InlineCompletionItemProvider</span> (cont. 2)

<tr><td><span class="ident">position</span><span>: </span><a class="type-ref" href="#Position">Position</a></td><td><div class="comment"><p>The position inline completions are requested for.</p>
</div></td></tr>
<tr><td><span class="ident">context</span><span>: </span><a class="type-ref" href="#InlineCompletionContext">InlineCompletionContext</a></td><td><div class="comment"><p>A context object with additional information.</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#InlineCompletionList">InlineCompletionList</a> &#124; <a class="type-ref" href="#InlineCompletionItem">InlineCompletionItem</a>[]&gt;</td><td><div class="comment"><p>An array of completion items or a thenable that resolves to an array of completion items.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="InlineCompletionList"></a><span class="code-item" id=1319>InlineCompletionList</span>

<div class="comment"><p>Represents a collection of <a href="#InlineCompletionItem">inline completion items</a> to be presented
in the editor.</p>
</div>

#### Constructors

<a name="InlineCompletionList.InlineCompletionList"></a><span class="ts" id=1321 data-target="#details-1321" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">InlineCompletionList</span><span>(</span><span class="ident">items</span><span>: </span><a class="type-ref" href="#InlineCompletionItem">InlineCompletionItem</a>[]<span>)</span><span>: </span><a class="type-ref" href="#InlineCompletionList">InlineCompletionList</a></span>
<div class="details collapse" id="details-1321">
<div class="comment"><p>Creates a new list of inline completion items.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">items</span><span>: </span><a class="type-ref" href="#InlineCompletionItem">InlineCompletionItem</a>[]</td><td><div class="comment"></div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#InlineCompletionList">InlineCompletionList</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

<a name="InlineCompletionList.items"></a><span class="ts" id=1323 data-target="#details-1323" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">items</span><span>: </span><a class="type-ref" href="#InlineCompletionItem">InlineCompletionItem</a>[]</span>
<div class="details collapse" id="details-1323">
<div class="comment"><p>The inline completion items.</p>
</div>
</div>
