---
title: "VS Code API: <a name=\"CommentReply\"></a><span class=\"code-item\" id=4340>CommentReply</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"CommentReply\"></a><span class=\"code-item\" id=4340>CommentReply</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-183.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-185.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="CommentReply"></a><span class="code-item" id=4340>CommentReply</span>.

## <a name="CommentReply"></a><span class="code-item" id=4340>CommentReply</span>

<div class="comment"><p>Command argument for actions registered in <code>comments/commentThread/context</code>.</p>
</div>

#### Properties

<a name="CommentReply.text"></a><span class="ts" id=4342 data-target="#details-4342" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">text</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4342">
<div class="comment"><p>The value in the comment editor</p>
</div>
</div>

<a name="CommentReply.thread"></a><span class="ts" id=4341 data-target="#details-4341" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">thread</span><span>: </span><a class="type-ref" href="#CommentThread">CommentThread</a></span>
<div class="details collapse" id="details-4341">
<div class="comment"><p>The active <a href="#CommentThread">comment thread</a></p>
</div>
</div>

## <a name="CommentRule"></a><span class="code-item" id=1643>CommentRule</span>

<div class="comment"><p>Describes how comments for a language work.</p>
</div>

#### Properties

<a name="CommentRule.blockComment"></a><span class="ts" id=1645 data-target="#details-1645" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">blockComment</span><span>?</span><span>: </span><a class="type-ref" href="#CharacterPair">CharacterPair</a></span>
<div class="details collapse" id="details-1645">
<div class="comment"><p>The block comment character pair, like <code>/* block comment *&amp;#47;</code></p>
</div>
</div>

<a name="CommentRule.lineComment"></a><span class="ts" id=1644 data-target="#details-1644" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">lineComment</span><span>?</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#LineCommentRule">LineCommentRule</a></span>
<div class="details collapse" id="details-1644">
<div class="comment"><p>The line comment token, like <code>// this is a comment</code></p>
</div>
</div>

## <a name="CommentThread"></a><span class="code-item" id=4313>CommentThread</span>

<div class="comment"><p>A collection of <a href="#Comment">comments</a> representing a conversation at a particular range in a document.</p>
</div>

#### Properties

<a name="CommentThread.canReply"></a><span class="ts" id=4318 data-target="#details-4318" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">canReply</span><span>: </span><span class="type-intrinsic">boolean</span> &#124; <a class="type-ref" href="#CommentAuthorInformation">CommentAuthorInformation</a></span>
<div class="details collapse" id="details-4318">
<div class="comment"><p>Whether the thread supports reply.
Defaults to true.</p>
</div>
</div>

<a name="CommentThread.collapsibleState"></a><span class="ts" id=4317 data-target="#details-4317" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">collapsibleState</span><span>: </span><a class="type-ref" href="#CommentThreadCollapsibleState">CommentThreadCollapsibleState</a></span>
<div class="details collapse" id="details-4317">
<div class="comment"><p>Whether the thread should be collapsed or expanded when opening the document.
Defaults to Collapsed.</p>
</div>
</div>

<a name="CommentThread.comments"></a><span class="ts" id=4316 data-target="#details-4316" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">comments</span><span>: </span>readonly <a class="type-ref" href="#Comment">Comment</a>[]</span>
<div class="details collapse" id="details-4316">
<div class="comment"><p>The ordered comments of the thread.</p>
</div>
</div>
