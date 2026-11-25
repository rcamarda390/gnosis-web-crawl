---
title: "VS Code API: <a name=\"CompletionItem\"></a><span class=\"code-item\" id=1261>CompletionItem</span> (cont. 3)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"CompletionItem\"></a><span class=\"code-item\" id=1261>CompletionItem</span> (cont. 3)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-188.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-190.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="CompletionItem"></a><span class="code-item" id=1261>CompletionItem</span> (cont. 3).

## <a name="CompletionItem"></a><span class="code-item" id=1261>CompletionItem</span> (cont. 3)

<a name="CompletionItem.detail"></a><span class="ts" id=1269 data-target="#details-1269" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">detail</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-1269">
<div class="comment"><p>A human-readable string with additional information
about this item, like type or symbol information.</p>
</div>
</div>

<a name="CompletionItem.documentation"></a><span class="ts" id=1270 data-target="#details-1270" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">documentation</span><span>?</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#MarkdownString">MarkdownString</a></span>
<div class="details collapse" id="details-1270">
<div class="comment"><p>A human-readable string that represents a doc-comment.</p>
</div>
</div>

<a name="CompletionItem.filterText"></a><span class="ts" id=1272 data-target="#details-1272" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">filterText</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-1272">
<div class="comment"><p>A string that should be used when filtering a set of
completion items. When <code>falsy</code> the <a href="#CompletionItem.label">label</a>
is used.</p>
<p>Note that the filter text is matched against the leading word (prefix) which is defined
by the <a href="#CompletionItem.range">range</a>-property.</p>
</div>
</div>

## <a name="CompletionItem"></a><span class="code-item" id=1261>CompletionItem</span> (cont. 4)

<a name="CompletionItem.insertText"></a><span class="ts" id=1274 data-target="#details-1274" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">insertText</span><span>?</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#SnippetString">SnippetString</a></span>
<div class="details collapse" id="details-1274">
<div class="comment"><p>A string or snippet that should be inserted in a document when selecting
this completion. When <code>falsy</code> the <a href="#CompletionItem.label">label</a>
is used.</p>
</div>
</div>

<a name="CompletionItem.keepWhitespace"></a><span class="ts" id=1280 data-target="#details-1280" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">keepWhitespace</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-1280">
<div class="comment"><p>Keep whitespace of the <a href="#CompletionItem.insertText">insertText</a> as is. By default, the editor adjusts leading
whitespace of new lines so that they match the indentation of the line for which the item is accepted - setting
this to <code>true</code> will prevent that.</p>
</div>
</div>

<a name="CompletionItem.kind"></a><span class="ts" id=1267 data-target="#details-1267" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">kind</span><span>?</span><span>: </span><a class="type-ref" href="#CompletionItemKind">CompletionItemKind</a></span>
<div class="details collapse" id="details-1267">
<div class="comment"><p>The kind of this completion item. Based on the kind
an icon is chosen by the editor.</p>
</div>
</div>
