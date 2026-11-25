---
title: "VS Code API: <a name=\"CommentMode\"></a><span class=\"code-item\" id=4307>CommentMode</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"CommentMode\"></a><span class=\"code-item\" id=4307>CommentMode</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-182.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-184.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="CommentMode"></a><span class="code-item" id=4307>CommentMode</span>.

## <a name="CommentMode"></a><span class="code-item" id=4307>CommentMode</span>

<div class="comment"><p>Comment mode of a <a href="#Comment">Comment</a></p>
</div>

#### Enumeration Members

<a name="CommentMode.Editing"></a><span class="ts" id=4308 data-target="#details-4308" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Editing</span><span>: </span><span class="type-literal">0</span></span>
<div class="details collapse" id="details-4308">
<div class="comment"><p>Displays the comment editor</p>
</div>
</div>

<a name="CommentMode.Preview"></a><span class="ts" id=4309 data-target="#details-4309" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Preview</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-4309">
<div class="comment"><p>Displays the preview of the comment</p>
</div>
</div>

## <a name="CommentOptions"></a><span class="code-item" id=4351>CommentOptions</span>

<div class="comment"><p>Represents a <a href="#CommentController">comment controller</a>&#39;s <a href="#CommentController.options">options</a>.</p>
</div>

#### Properties

<a name="CommentOptions.placeHolder"></a><span class="ts" id=4353 data-target="#details-4353" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">placeHolder</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4353">
<div class="comment"><p>An optional string to show as placeholder in the comment input box when it&#39;s focused.</p>
</div>
</div>

<a name="CommentOptions.prompt"></a><span class="ts" id=4352 data-target="#details-4352" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">prompt</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4352">
<div class="comment"><p>An optional string to show on the comment input box when it&#39;s collapsed.</p>
</div>
</div>

## <a name="CommentReaction"></a><span class="code-item" id=4327>CommentReaction</span>

<div class="comment"><p>Reactions of a <a href="#Comment">Comment</a></p>
</div>

#### Properties

<a name="CommentReaction.authorHasReacted"></a><span class="ts" id=4331 data-target="#details-4331" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">authorHasReacted</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-4331">
<div class="comment"><p>Whether the <a href="#CommentAuthorInformation">author</a> of the comment has reacted to this reaction</p>
</div>
</div>

<a name="CommentReaction.count"></a><span class="ts" id=4330 data-target="#details-4330" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">count</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-4330">
<div class="comment"><p>The number of users who have reacted to this reaction</p>
</div>
</div>

<a name="CommentReaction.iconPath"></a><span class="ts" id=4329 data-target="#details-4329" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">iconPath</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#Uri">Uri</a></span>
<div class="details collapse" id="details-4329">
<div class="comment"><p>Icon for the reaction shown in UI.</p>
</div>
</div>

<a name="CommentReaction.label"></a><span class="ts" id=4328 data-target="#details-4328" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4328">
<div class="comment"><p>The human-readable label for the reaction</p>
</div>
</div>
