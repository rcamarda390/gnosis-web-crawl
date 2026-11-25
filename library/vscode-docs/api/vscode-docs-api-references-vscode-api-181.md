---
title: "VS Code API: <a name=\"CommentController\"></a><span class=\"code-item\" id=4354>CommentController</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"CommentController\"></a><span class=\"code-item\" id=4354>CommentController</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-180.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-182.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="CommentController"></a><span class="code-item" id=4354>CommentController</span> (cont. 1).

## <a name="CommentController"></a><span class="code-item" id=4354>CommentController</span> (cont. 1)

<a name="CommentController.options"></a><span class="ts" id=4357 data-target="#details-4357" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">options</span><span>?</span><span>: </span><a class="type-ref" href="#CommentOptions">CommentOptions</a></span>
<div class="details collapse" id="details-4357">
<div class="comment"><p>Comment controller options</p>
</div>
</div>

<a name="CommentController.reactionHandler"></a><span class="ts" id=4364 data-target="#details-4364" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">reactionHandler</span><span>?</span><span>: </span>(comment: <a class="type-ref" href="#Comment">Comment</a>, reaction: <a class="type-ref" href="#CommentReaction">CommentReaction</a>) =&gt; <span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-4364">
<div class="comment"><p>Optional reaction handler for creating and deleting reactions on a <a href="#Comment">Comment</a>.</p>
</div>
<div class="comment"></div>
<div class="signature variable-declaration-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">comment</span><span>: </span><a class="type-ref" href="#Comment">Comment</a></td><td><div class="comment"></div></td></tr>
<tr><td><span class="ident">reaction</span><span>: </span><a class="type-ref" href="#CommentReaction">CommentReaction</a></td><td><div class="comment"></div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Methods

## <a name="CommentController"></a><span class="code-item" id=4354>CommentController</span> (cont. 2)

<a name="CommentController.createCommentThread"></a><span class="ts" id=4360 data-target="#details-4360" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">createCommentThread</span><span>(</span><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a>, <span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a>, <span class="ident">comments</span><span>: </span>readonly <a class="type-ref" href="#Comment">Comment</a>[]<span>)</span><span>: </span><a class="type-ref" href="#CommentThread">CommentThread</a></span>
<div class="details collapse" id="details-4360">
<div class="comment"><p>Create a <a href="#CommentThread">comment thread</a>. The comment thread will be displayed in visible text editors (if the resource matches)
and Comments Panel once created.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>The uri of the document the thread has been created on.</p>
</div></td></tr>
<tr><td><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a></td><td><div class="comment"><p>The range the comment thread is located within the document.</p>
</div></td></tr>
<tr><td><span class="ident">comments</span><span>: </span>readonly <a class="type-ref" href="#Comment">Comment</a>[]</td><td><div class="comment"><p>The ordered comments of the thread.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#CommentThread">CommentThread</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
