---
title: "VS Code API: <a name=\"CompletionItem\"></a><span class=\"code-item\" id=1261>CompletionItem</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"CompletionItem\"></a><span class=\"code-item\" id=1261>CompletionItem</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-187.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-189.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="CompletionItem"></a><span class="code-item" id=1261>CompletionItem</span> (cont. 1).

## <a name="CompletionItem"></a><span class="code-item" id=1261>CompletionItem</span> (cont. 1)

<a name="CompletionItem.CompletionItem"></a><span class="ts" id=1263 data-target="#details-1263" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">CompletionItem</span><span>(</span><span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#CompletionItemLabel">CompletionItemLabel</a>, <span class="ident">kind</span><span>?</span><span>: </span><a class="type-ref" href="#CompletionItemKind">CompletionItemKind</a><span>)</span><span>: </span><a class="type-ref" href="#CompletionItem">CompletionItem</a></span>
<div class="details collapse" id="details-1263">
<div class="comment"><p>Creates a new completion item.</p>
<p>Completion items must have at least a <a href="#CompletionItem.label">label</a> which then
will be used as insert text as well as for sorting and filtering.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#CompletionItemLabel">CompletionItemLabel</a></td><td><div class="comment"><p>The label of the completion.</p>
</div></td></tr>
<tr><td><span class="ident">kind</span><span>?</span><span>: </span><a class="type-ref" href="#CompletionItemKind">CompletionItemKind</a></td><td><div class="comment"><p>The <a href="#CompletionItemKind">kind</a> of the completion.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#CompletionItem">CompletionItem</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

## <a name="CompletionItem"></a><span class="code-item" id=1261>CompletionItem</span> (cont. 2)

<a name="CompletionItem.additionalTextEdits"></a><span class="ts" id=1282 data-target="#details-1282" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">additionalTextEdits</span><span>?</span><span>: </span><a class="type-ref" href="#TextEdit">TextEdit</a>[]</span>
<div class="details collapse" id="details-1282">
<div class="comment"><p>An optional array of additional <a href="#TextEdit">text edits</a> that are applied when
selecting this completion. Edits must not overlap with the main <a href="#CompletionItem.textEdit">edit</a>
nor with themselves.</p>
</div>
</div>

<a name="CompletionItem.command"></a><span class="ts" id=1283 data-target="#details-1283" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">command</span><span>?</span><span>: </span><a class="type-ref" href="#Command">Command</a></span>
<div class="details collapse" id="details-1283">
<div class="comment"><p>An optional <a href="#Command">Command</a> that is executed <em>after</em> inserting this completion. <em>Note</em> that
additional modifications to the current document should be described with the
<a href="#CompletionItem.additionalTextEdits">additionalTextEdits</a>-property.</p>
</div>
</div>

<a name="CompletionItem.commitCharacters"></a><span class="ts" id=1279 data-target="#details-1279" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">commitCharacters</span><span>?</span><span>: </span><span class="type-intrinsic">string</span>[]</span>
<div class="details collapse" id="details-1279">
<div class="comment"><p>An optional set of characters that when pressed while this completion is active will accept it first and
then type that character. <em>Note</em> that all commit characters should have <code>length=1</code> and that superfluous
characters will be ignored.</p>
</div>
</div>
