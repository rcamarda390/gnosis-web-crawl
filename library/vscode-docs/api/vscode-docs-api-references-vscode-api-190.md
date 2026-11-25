---
title: "VS Code API: <a name=\"CompletionItem\"></a><span class=\"code-item\" id=1261>CompletionItem</span> (cont. 5)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"CompletionItem\"></a><span class=\"code-item\" id=1261>CompletionItem</span> (cont. 5)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-189.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-191.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="CompletionItem"></a><span class="code-item" id=1261>CompletionItem</span> (cont. 5).

## <a name="CompletionItem"></a><span class="code-item" id=1261>CompletionItem</span> (cont. 5)

<a name="CompletionItem.label"></a><span class="ts" id=1266 data-target="#details-1266" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#CompletionItemLabel">CompletionItemLabel</a></span>
<div class="details collapse" id="details-1266">
<div class="comment"><p>The label of this completion item. By default
this is also the text that is inserted when selecting
this completion.</p>
</div>
</div>

<a name="CompletionItem.preselect"></a><span class="ts" id=1273 data-target="#details-1273" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">preselect</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-1273">
<div class="comment"><p>Select this item when showing. <em>Note</em> that only one completion item can be selected and
that the editor decides which item that is. The rule is that the <em>first</em> item of those
that match best is selected.</p>
</div>
</div>

## <a name="CompletionItem"></a><span class="code-item" id=1261>CompletionItem</span> (cont. 6)

<a name="CompletionItem.range"></a><span class="ts" id=1275 data-target="#details-1275" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">range</span><span>?</span><span>: </span><a class="type-ref" href="#Range">Range</a> &#124; {inserting: <a class="type-ref" href="#Range">Range</a>, replacing: <a class="type-ref" href="#Range">Range</a>}</span>
<div class="details collapse" id="details-1275">
<div class="comment"><p>A range or a insert and replace range selecting the text that should be replaced by this completion item.</p>
<p>When omitted, the range of the <a href="#TextDocument.getWordRangeAtPosition">current word</a> is used as replace-range
and as insert-range the start of the <a href="#TextDocument.getWordRangeAtPosition">current word</a> to the
current position is used.</p>
<p><em>Note 1:</em> A range must be a <a href="#Range.isSingleLine">single line</a> and it must
<a href="#Range.contains">contain</a> the position at which completion has been <a href="#CompletionItemProvider.provideCompletionItems">requested</a>.
<em>Note 2:</em> A insert range must be a prefix of a replace range, that means it must be contained and starting at the same position.</p>
</div>
</div>

## <a name="CompletionItem"></a><span class="code-item" id=1261>CompletionItem</span> (cont. 7)

<a name="CompletionItem.sortText"></a><span class="ts" id=1271 data-target="#details-1271" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">sortText</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-1271">
<div class="comment"><p>A string that should be used when comparing this item
with other items. When <code>falsy</code> the <a href="#CompletionItem.label">label</a>
is used.</p>
<p>Note that <code>sortText</code> is only used for the initial ordering of completion
items. When having a leading word (prefix) ordering is based on how
well completions match that prefix and the initial ordering is only used
when completions match equally well. The prefix is defined by the
<a href="#CompletionItem.range">range</a>-property and can therefore be different
for each completion.</p>
</div>
</div>

<a name="CompletionItem.tags"></a><span class="ts" id=1268 data-target="#details-1268" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">tags</span><span>?</span><span>: </span>readonly <a class="type-ref" href="#CompletionItemTag">CompletionItemTag</a>[]</span>
<div class="details collapse" id="details-1268">
<div class="comment"><p>Tags for this completion item.</p>
</div>
</div>
