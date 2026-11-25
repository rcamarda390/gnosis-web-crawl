---
title: "VS Code API: <a name=\"Comment\"></a><span class=\"code-item\" id=4332>Comment</span> (cont. 3)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"Comment\"></a><span class=\"code-item\" id=4332>Comment</span> (cont. 3)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-179.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-181.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="Comment"></a><span class="code-item" id=4332>Comment</span> (cont. 3).

## <a name="Comment"></a><span class="code-item" id=4332>Comment</span> (cont. 3)

<a name="Comment.reactions"></a><span class="ts" id=4337 data-target="#details-4337" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">reactions</span><span>?</span><span>: </span><a class="type-ref" href="#CommentReaction">CommentReaction</a>[]</span>
<div class="details collapse" id="details-4337">
<div class="comment"><p>Optional reactions of the <a href="#Comment">Comment</a></p>
</div>
</div>

<a name="Comment.timestamp"></a><span class="ts" id=4339 data-target="#details-4339" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">timestamp</span><span>?</span><span>: </span><span class="type-ref-ts">Date</span></span>
<div class="details collapse" id="details-4339">
<div class="comment"><p>Optional timestamp that will be displayed in comments.
The date will be formatted according to the user&#39;s locale and settings.</p>
</div>
</div>

## <a name="CommentAuthorInformation"></a><span class="code-item" id=4324>CommentAuthorInformation</span>

<div class="comment"><p>Author information of a <a href="#Comment">Comment</a></p>
</div>

#### Properties

<a name="CommentAuthorInformation.iconPath"></a><span class="ts" id=4326 data-target="#details-4326" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">iconPath</span><span>?</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></span>
<div class="details collapse" id="details-4326">
<div class="comment"><p>The optional icon path for the author</p>
</div>
</div>

<a name="CommentAuthorInformation.name"></a><span class="ts" id=4325 data-target="#details-4325" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">name</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4325">
<div class="comment"><p>The display name of the author of the comment</p>
</div>
</div>

## <a name="CommentController"></a><span class="code-item" id=4354>CommentController</span>

<div class="comment"><p>A comment controller is able to provide <a href="#CommentThread">comments</a> support to the editor and
provide users various ways to interact with comments.</p>
</div>

#### Properties

<a name="CommentController.commentingRangeProvider"></a><span class="ts" id=4358 data-target="#details-4358" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">commentingRangeProvider</span><span>?</span><span>: </span><a class="type-ref" href="#CommentingRangeProvider">CommentingRangeProvider</a></span>
<div class="details collapse" id="details-4358">
<div class="comment"><p>Optional commenting range provider. Provide a list <a href="#Range">ranges</a> which support commenting to any given resource uri.</p>
<p>If not provided, users cannot leave any comments.</p>
</div>
</div>

<a name="CommentController.id"></a><span class="ts" id=4355 data-target="#details-4355" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4355">
<div class="comment"><p>The id of this comment controller.</p>
</div>
</div>

<a name="CommentController.label"></a><span class="ts" id=4356 data-target="#details-4356" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4356">
<div class="comment"><p>The human-readable label of this comment controller.</p>
</div>
</div>
