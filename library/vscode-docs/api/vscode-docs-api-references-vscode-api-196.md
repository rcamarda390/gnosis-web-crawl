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
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-195.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-197.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="CompletionItemProvider"></a><span class="code-item" id=1300>CompletionItemProvider&lt;T&gt;</span>.

## <a name="CompletionItemProvider"></a><span class="code-item" id=1300>CompletionItemProvider&lt;T&gt;</span> (cont. 3)

<a name="CompletionItemProvider.resolveCompletionItem"></a><span class="ts" id=1309 data-target="#details-1309" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">resolveCompletionItem</span><span>(</span><span class="ident">item</span><span>: </span><span class="type-ref">T</span>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<span class="type-ref">T</span>&gt;</span>
<div class="details collapse" id="details-1309">
<div class="comment"><p>Given a completion item fill in more data, like <a href="#CompletionItem.documentation">doc-comment</a>
or <a href="#CompletionItem.detail">details</a>.</p>
<p>The editor will only resolve a completion item once.</p>
<p><em>Note</em> that this function is called when completion items are already showing in the UI or when an item has been
selected for insertion. Because of that, no property that changes the presentation (label, sorting, filtering etc)
or the (primary) insert behaviour (<a href="#CompletionItem.insertText">insertText</a>) can be changed.</p>
<p>This function may fill in <a href="#CompletionItem.additionalTextEdits">additionalTextEdits</a>. However, that means an item might be
inserted <em>before</em> resolving is done and in that case the editor will do a best effort to still apply those additional
text edits.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">item</span><span>: </span><span class="type-ref">T</span></td><td><div class="comment"><p>A completion item currently active in the UI.</p>
</div></td></tr>

## <a name="CompletionItemProvider"></a><span class="code-item" id=1300>CompletionItemProvider&lt;T&gt;</span> (cont. 4)

<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<span class="type-ref">T</span>&gt;</td><td><div class="comment"><p>The resolved completion item or a thenable that resolves to of such. It is OK to return the given
<code>item</code>. When no result is returned, the given <code>item</code> will be used.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="CompletionItemTag"></a><span class="code-item" id=1259>CompletionItemTag</span>

<div class="comment"><p>Completion item tags are extra annotations that tweak the rendering of a completion
item.</p>
</div>

#### Enumeration Members

<a name="CompletionItemTag.Deprecated"></a><span class="ts" id=1260 data-target="#details-1260" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Deprecated</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-1260">
<div class="comment"><p>Render a completion as obsolete, usually using a strike-out.</p>
</div>
</div>
