---
title: "VS Code API: <a name=\"InlineCompletionContext\"></a><span class=\"code-item\" id=1324>InlineCompletionContext</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"InlineCompletionContext\"></a><span class=\"code-item\" id=1324>InlineCompletionContext</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-343.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-345.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="InlineCompletionContext"></a><span class="code-item" id=1324>InlineCompletionContext</span>.

## <a name="InlineCompletionContext"></a><span class="code-item" id=1324>InlineCompletionContext</span>

<div class="comment"><p>Provides information about the context in which an inline completion was requested.</p>
</div>

#### Properties

<a name="InlineCompletionContext.selectedCompletionInfo"></a><span class="ts" id=1326 data-target="#details-1326" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">selectedCompletionInfo</span><span>: </span><a class="type-ref" href="#SelectedCompletionInfo">SelectedCompletionInfo</a></span>
<div class="details collapse" id="details-1326">
<div class="comment"><p>Provides information about the currently selected item in the autocomplete widget if it is visible.</p>
<p>If set, provided inline completions must extend the text of the selected item
and use the same range, otherwise they are not shown as preview.
As an example, if the document text is <code>console.</code> and the selected item is <code>.log</code> replacing the <code>.</code> in the document,
the inline completion must also replace <code>.</code> and start with <code>.log</code>, for example <code>.log()</code>.</p>
<p>Inline completion providers are requested again whenever the selected item changes.</p>
</div>
</div>

<a name="InlineCompletionContext.triggerKind"></a><span class="ts" id=1325 data-target="#details-1325" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">triggerKind</span><span>: </span><a class="type-ref" href="#InlineCompletionTriggerKind">InlineCompletionTriggerKind</a></span>
<div class="details collapse" id="details-1325">
<div class="comment"><p>Describes how the inline completion was triggered.</p>
</div>
</div>

## <a name="InlineCompletionItem"></a><span class="code-item" id=1333>InlineCompletionItem</span>

<div class="comment"><p>An inline completion item represents a text snippet that is proposed inline to complete text that is being typed.</p>
<p><em>See also</em>
<a href="#InlineCompletionItemProvider.provideInlineCompletionItems">InlineCompletionItemProvider.provideInlineCompletionItems</a></p>
</div>

#### Constructors
