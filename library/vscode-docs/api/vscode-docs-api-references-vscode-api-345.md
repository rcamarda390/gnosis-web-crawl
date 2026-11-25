---
title: "VS Code API: <a name=\"InlineCompletionItem\"></a><span class=\"code-item\" id=1333>InlineCompletionItem</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"InlineCompletionItem\"></a><span class=\"code-item\" id=1333>InlineCompletionItem</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-344.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-346.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="InlineCompletionItem"></a><span class="code-item" id=1333>InlineCompletionItem</span> (cont. 1).

## <a name="InlineCompletionItem"></a><span class="code-item" id=1333>InlineCompletionItem</span> (cont. 1)

<a name="InlineCompletionItem.InlineCompletionItem"></a><span class="ts" id=1335 data-target="#details-1335" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">InlineCompletionItem</span><span>(</span><span class="ident">insertText</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#SnippetString">SnippetString</a>, <span class="ident">range</span><span>?</span><span>: </span><a class="type-ref" href="#Range">Range</a>, <span class="ident">command</span><span>?</span><span>: </span><a class="type-ref" href="#Command">Command</a><span>)</span><span>: </span><a class="type-ref" href="#InlineCompletionItem">InlineCompletionItem</a></span>
<div class="details collapse" id="details-1335">
<div class="comment"><p>Creates a new inline completion item.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">insertText</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#SnippetString">SnippetString</a></td><td><div class="comment"><p>The text to replace the range with.</p>
</div></td></tr>
<tr><td><span class="ident">range</span><span>?</span><span>: </span><a class="type-ref" href="#Range">Range</a></td><td><div class="comment"><p>The range to replace. If not set, the word at the requested position will be used.</p>
</div></td></tr>
<tr><td><span class="ident">command</span><span>?</span><span>: </span><a class="type-ref" href="#Command">Command</a></td><td><div class="comment"><p>An optional <a href="#Command">Command</a> that is executed <em>after</em> inserting this completion.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#InlineCompletionItem">InlineCompletionItem</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

## <a name="InlineCompletionItem"></a><span class="code-item" id=1333>InlineCompletionItem</span> (cont. 2)

<a name="InlineCompletionItem.command"></a><span class="ts" id=1342 data-target="#details-1342" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">command</span><span>?</span><span>: </span><a class="type-ref" href="#Command">Command</a></span>
<div class="details collapse" id="details-1342">
<div class="comment"><p>An optional <a href="#Command">Command</a> that is executed <em>after</em> inserting this completion.</p>
</div>
</div>

<a name="InlineCompletionItem.filterText"></a><span class="ts" id=1340 data-target="#details-1340" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">filterText</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-1340">
<div class="comment"><p>A text that is used to decide if this inline completion should be shown. When <code>falsy</code>
the <a href="#InlineCompletionItem.insertText">InlineCompletionItem.insertText</a> is used.</p>
<p>An inline completion is shown if the text to replace is a prefix of the filter text.</p>
</div>
</div>

<a name="InlineCompletionItem.insertText"></a><span class="ts" id=1339 data-target="#details-1339" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">insertText</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#SnippetString">SnippetString</a></span>
<div class="details collapse" id="details-1339">
<div class="comment"><p>The text to replace the range with. Must be set.
Is used both for the preview and the accept operation.</p>
</div>
</div>
