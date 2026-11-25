---
title: "VS Code API: <a name=\"CompletionItem\"></a><span class=\"code-item\" id=1261>CompletionItem</span> (cont. 8)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"CompletionItem\"></a><span class=\"code-item\" id=1261>CompletionItem</span> (cont. 8)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-190.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-192.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="CompletionItem"></a><span class="code-item" id=1261>CompletionItem</span> (cont. 8).

## <a name="CompletionItem"></a><span class="code-item" id=1261>CompletionItem</span> (cont. 8)

<a name="CompletionItem.textEdit"></a><span class="ts" id=1281 data-target="#details-1281" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">textEdit</span><span>?</span><span>: </span><a class="type-ref" href="#TextEdit">TextEdit</a></span>
<div class="details collapse" id="details-1281">
<div class="comment"><ul>
<li><em>deprecated</em> - Use <code>CompletionItem.insertText</code> and <code>CompletionItem.range</code> instead.</li>
</ul>
<p>An <a href="#TextEdit">edit</a> which is applied to a document when selecting
this completion. When an edit is provided the value of
<a href="#CompletionItem.insertText">insertText</a> is ignored.</p>
<p>The <a href="#Range">Range</a> of the edit must be single-line and on the same
line completions were <a href="#CompletionItemProvider.provideCompletionItems">requested</a> at.</p>
</div>
</div>

## <a name="CompletionItemKind"></a><span class="code-item" id=1231>CompletionItemKind</span>

<div class="comment"><p>Completion item kinds.</p>
</div>

#### Enumeration Members

<a name="CompletionItemKind.Text"></a><span class="ts" id=1232 data-target="#details-1232" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Text</span><span>: </span><span class="type-literal">0</span></span>
<div class="details collapse" id="details-1232">
<div class="comment"><p>The <code>Text</code> completion item kind.</p>
</div>
</div>

<a name="CompletionItemKind.Method"></a><span class="ts" id=1233 data-target="#details-1233" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Method</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-1233">
<div class="comment"><p>The <code>Method</code> completion item kind.</p>
</div>
</div>

<a name="CompletionItemKind.Function"></a><span class="ts" id=1234 data-target="#details-1234" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Function</span><span>: </span><span class="type-literal">2</span></span>
<div class="details collapse" id="details-1234">
<div class="comment"><p>The <code>Function</code> completion item kind.</p>
</div>
</div>

<a name="CompletionItemKind.Constructor"></a><span class="ts" id=1235 data-target="#details-1235" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Constructor</span><span>: </span><span class="type-literal">3</span></span>
<div class="details collapse" id="details-1235">
<div class="comment"><p>The <code>Constructor</code> completion item kind.</p>
</div>
</div>
