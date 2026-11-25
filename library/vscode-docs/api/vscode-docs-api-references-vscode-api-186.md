---
title: "VS Code API: <a name=\"CommentThread\"></a><span class=\"code-item\" id=4313>CommentThread</span> (cont. 3)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"CommentThread\"></a><span class=\"code-item\" id=4313>CommentThread</span> (cont. 3)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-185.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-187.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="CommentThread"></a><span class="code-item" id=4313>CommentThread</span> (cont. 3).

## <a name="CommentThread"></a><span class="code-item" id=4313>CommentThread</span> (cont. 3)

<a name="CommentThread.state"></a><span class="ts" id=4321 data-target="#details-4321" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">state</span><span>?</span><span>: </span><a class="type-ref" href="#CommentThreadState">CommentThreadState</a></span>
<div class="details collapse" id="details-4321">
<div class="comment"><p>The optional state of a comment thread, which may affect how the comment is displayed.</p>
</div>
</div>

<a name="CommentThread.uri"></a><span class="ts" id=4314 data-target="#details-4314" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></span>
<div class="details collapse" id="details-4314">
<div class="comment"><p>The uri of the document the thread has been created on.</p>
</div>
</div>

#### Methods

<a name="CommentThread.dispose"></a><span class="ts" id=4323 data-target="#details-4323" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">dispose</span><span>(</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-4323">
<div class="comment"><p>Dispose this comment thread.</p>
<p>Once disposed, this comment thread will be removed from visible editors and Comment Panel when appropriate.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="CommentThreadCollapsibleState"></a><span class="code-item" id=4304>CommentThreadCollapsibleState</span>

<div class="comment"><p>Collapsible state of a <a href="#CommentThread">comment thread</a></p>
</div>

#### Enumeration Members

<a name="CommentThreadCollapsibleState.Collapsed"></a><span class="ts" id=4305 data-target="#details-4305" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Collapsed</span><span>: </span><span class="type-literal">0</span></span>
<div class="details collapse" id="details-4305">
<div class="comment"><p>Determines an item is collapsed</p>
</div>
</div>

<a name="CommentThreadCollapsibleState.Expanded"></a><span class="ts" id=4306 data-target="#details-4306" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Expanded</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-4306">
<div class="comment"><p>Determines an item is expanded</p>
</div>
</div>

## <a name="CommentThreadState"></a><span class="code-item" id=4310>CommentThreadState</span>

<div class="comment"><p>The state of a comment thread.</p>
</div>

#### Enumeration Members

<a name="CommentThreadState.Unresolved"></a><span class="ts" id=4311 data-target="#details-4311" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Unresolved</span><span>: </span><span class="type-literal">0</span></span>
<div class="details collapse" id="details-4311">
<div class="comment"><p>Unresolved thread state</p>
</div>
</div>

<a name="CommentThreadState.Resolved"></a><span class="ts" id=4312 data-target="#details-4312" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Resolved</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-4312">
<div class="comment"><p>Resolved thread state</p>
</div>
</div>
