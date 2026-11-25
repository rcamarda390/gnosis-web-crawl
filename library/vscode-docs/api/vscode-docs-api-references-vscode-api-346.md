---
title: "VS Code API: <a name=\"InlineCompletionItem\"></a><span class=\"code-item\" id=1333>InlineCompletionItem</span> (cont. 3)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"InlineCompletionItem\"></a><span class=\"code-item\" id=1333>InlineCompletionItem</span> (cont. 3)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-345.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-347.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="InlineCompletionItem"></a><span class="code-item" id=1333>InlineCompletionItem</span> (cont. 3).

## <a name="InlineCompletionItem"></a><span class="code-item" id=1333>InlineCompletionItem</span> (cont. 3)

<a name="InlineCompletionItem.range"></a><span class="ts" id=1341 data-target="#details-1341" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">range</span><span>?</span><span>: </span><a class="type-ref" href="#Range">Range</a></span>
<div class="details collapse" id="details-1341">
<div class="comment"><p>The range to replace.
Must begin and end on the same line.</p>
<p>Prefer replacements over insertions to provide a better experience when the user deletes typed text.</p>
</div>
</div>

## <a name="InlineCompletionItemProvider"></a><span class="code-item" id=1312>InlineCompletionItemProvider</span>

<div class="comment"><p>The inline completion item provider interface defines the contract between extensions and
the inline completion feature.</p>
<p>Providers are asked for completions either explicitly by a user gesture or implicitly when typing.</p>
</div>

#### Methods

## <a name="InlineCompletionItemProvider"></a><span class="code-item" id=1312>InlineCompletionItemProvider</span> (cont. 1)

<a name="InlineCompletionItemProvider.provideInlineCompletionItems"></a><span class="ts" id=1314 data-target="#details-1314" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">provideInlineCompletionItems</span><span>(</span><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a>, <span class="ident">position</span><span>: </span><a class="type-ref" href="#Position">Position</a>, <span class="ident">context</span><span>: </span><a class="type-ref" href="#InlineCompletionContext">InlineCompletionContext</a>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#InlineCompletionList">InlineCompletionList</a> &#124; <a class="type-ref" href="#InlineCompletionItem">InlineCompletionItem</a>[]&gt;</span>
<div class="details collapse" id="details-1314">
<div class="comment"><p>Provides inline completion items for the given position and document.
If inline completions are enabled, this method will be called whenever the user stopped typing.
It will also be called when the user explicitly triggers inline completions or explicitly asks for the next or previous inline completion.
In that case, all available inline completions should be returned.
<code>context.triggerKind</code> can be used to distinguish between these scenarios.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a></td><td><div class="comment"><p>The document inline completions are requested for.</p>
</div></td></tr>
