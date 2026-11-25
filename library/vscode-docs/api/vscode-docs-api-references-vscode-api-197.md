---
title: "VS Code API: <a name=\"CompletionList\"></a><span class=\"code-item\" id=1284>CompletionList&lt;T&gt;</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"CompletionList\"></a><span class=\"code-item\" id=1284>CompletionList&lt;T&gt;</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-196.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-198.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="CompletionList"></a><span class="code-item" id=1284>CompletionList&lt;T&gt;</span>.

## <a name="CompletionList"></a><span class="code-item" id=1284>CompletionList&lt;T&gt;</span>

<div class="comment"><p>Represents a collection of <a href="#CompletionItem">completion items</a> to be presented
in the editor.</p>
</div>

#### Constructors

<a name="CompletionList.CompletionList"></a><span class="ts" id=1287 data-target="#details-1287" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">CompletionList</span><span>&lt;</span>T extends <a class="type-ref" href="#CompletionItem">CompletionItem</a><span>&gt;</span><span>(</span><span class="ident">items</span><span>?</span><span>: </span><span class="type-ref">T</span>[], <span class="ident">isIncomplete</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span><span>)</span><span>: </span><a class="type-ref" href="#CompletionList&amp;lt;T&amp;gt;">CompletionList</a>&lt;<span class="type-ref">T</span>&gt;</span>
<div class="details collapse" id="details-1287">
<div class="comment"><p>Creates a new completion list.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">items</span><span>?</span><span>: </span><span class="type-ref">T</span>[]</td><td><div class="comment"><p>The completion items.</p>
</div></td></tr>
<tr><td><span class="ident">isIncomplete</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></td><td><div class="comment"><p>The list is not complete.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#CompletionList&amp;lt;T&amp;gt;">CompletionList</a>&lt;<span class="type-ref">T</span>&gt;</td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

## <a name="CompletionList"></a><span class="code-item" id=1284>CompletionList&lt;T&gt;</span> (cont. 1)

<a name="CompletionList.isIncomplete"></a><span class="ts" id=1291 data-target="#details-1291" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">isIncomplete</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-1291">
<div class="comment"><p>This list is not complete. Further typing should result in recomputing
this list.</p>
</div>
</div>

<a name="CompletionList.items"></a><span class="ts" id=1292 data-target="#details-1292" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">items</span><span>: </span><span class="type-ref">T</span>[]</span>
<div class="details collapse" id="details-1292">
<div class="comment"><p>The completion items.</p>
</div>
</div>
