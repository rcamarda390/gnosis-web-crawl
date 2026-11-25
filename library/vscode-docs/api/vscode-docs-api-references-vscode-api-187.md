---
title: "VS Code API: <a name=\"CompletionContext\"></a><span class=\"code-item\" id=1297>CompletionContext</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"CompletionContext\"></a><span class=\"code-item\" id=1297>CompletionContext</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-186.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-188.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="CompletionContext"></a><span class="code-item" id=1297>CompletionContext</span>.

## <a name="CompletionContext"></a><span class="code-item" id=1297>CompletionContext</span>

<div class="comment"><p>Contains additional information about the context in which
<a href="#CompletionItemProvider.provideCompletionItems">completion provider</a> is triggered.</p>
</div>

#### Properties

<a name="CompletionContext.triggerCharacter"></a><span class="ts" id=1299 data-target="#details-1299" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">triggerCharacter</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-1299">
<div class="comment"><p>Character that triggered the completion item provider.</p>
<p><code>undefined</code> if the provider was not triggered by a character.</p>
<p>The trigger character is already in the document when the completion provider is triggered.</p>
</div>
</div>

<a name="CompletionContext.triggerKind"></a><span class="ts" id=1298 data-target="#details-1298" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">triggerKind</span><span>: </span><a class="type-ref" href="#CompletionTriggerKind">CompletionTriggerKind</a></span>
<div class="details collapse" id="details-1298">
<div class="comment"><p>How the completion was triggered.</p>
</div>
</div>

## <a name="CompletionItem"></a><span class="code-item" id=1261>CompletionItem</span>

<div class="comment"><p>A completion item represents a text snippet that is proposed to complete text that is being typed.</p>
<p>It is sufficient to create a completion item from just a <a href="#CompletionItem.label">label</a>. In that
case the completion item will replace the <a href="#TextDocument.getWordRangeAtPosition">word</a>
until the cursor with the given label or <a href="#CompletionItem.insertText">insertText</a>. Otherwise the
given <a href="#CompletionItem.textEdit">edit</a> is used.</p>
<p>When selecting a completion item in the editor its defined or synthesized text edit will be applied
to <em>all</em> cursors/selections whereas <a href="#CompletionItem.additionalTextEdits">additionalTextEdits</a> will be
applied as provided.</p>
<p><em>See also</em></p>
<ul>
<li><a href="#CompletionItemProvider.provideCompletionItems">CompletionItemProvider.provideCompletionItems</a></li>
<li><a href="#CompletionItemProvider.resolveCompletionItem">CompletionItemProvider.resolveCompletionItem</a></li>
</ul>
</div>

#### Constructors
