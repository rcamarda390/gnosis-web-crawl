---
title: "VS Code API: <a name=\"Command\"></a><span class=\"code-item\" id=3>Command</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"Command\"></a><span class=\"code-item\" id=3>Command</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-177.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-179.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="Command"></a><span class="code-item" id=3>Command</span>.

## <a name="Command"></a><span class="code-item" id=3>Command</span>

<div class="comment"><p>Represents a reference to a command. Provides a title which
will be used to represent a command in the UI and, optionally,
an array of arguments which will be passed to the command handler
function when invoked.</p>
</div>

#### Properties

<a name="Command.arguments"></a><span class="ts" id=7 data-target="#details-7" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">arguments</span><span>?</span><span>: </span><span class="type-intrinsic">any</span>[]</span>
<div class="details collapse" id="details-7">
<div class="comment"><p>Arguments that the command handler should be
invoked with.</p>
</div>
</div>

<a name="Command.command"></a><span class="ts" id=5 data-target="#details-5" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">command</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-5">
<div class="comment"><p>The identifier of the actual command handler.</p>
<p><em>See also</em>
<a href="#commands.registerCommand">commands.registerCommand</a></p>
</div>
</div>

<a name="Command.title"></a><span class="ts" id=4 data-target="#details-4" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">title</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4">
<div class="comment"><p>Title of the command, like <code>save</code>.</p>
</div>
</div>

<a name="Command.tooltip"></a><span class="ts" id=6 data-target="#details-6" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">tooltip</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-6">
<div class="comment"><p>A tooltip for the command, when represented in the UI.</p>
</div>
</div>

## <a name="Comment"></a><span class="code-item" id=4332>Comment</span>

<div class="comment"><p>A comment is displayed within the editor or the Comments Panel, depending on how it is provided.</p>
</div>

#### Properties

<a name="Comment.author"></a><span class="ts" id=4335 data-target="#details-4335" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">author</span><span>: </span><a class="type-ref" href="#CommentAuthorInformation">CommentAuthorInformation</a></span>
<div class="details collapse" id="details-4335">
<div class="comment"><p>The <a href="#CommentAuthorInformation">author information</a> of the comment</p>
</div>
</div>

<a name="Comment.body"></a><span class="ts" id=4333 data-target="#details-4333" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">body</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#MarkdownString">MarkdownString</a></span>
<div class="details collapse" id="details-4333">
<div class="comment"><p>The human-readable comment body</p>
</div>
</div>
