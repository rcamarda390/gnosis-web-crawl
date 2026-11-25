---
title: "VS Code API: comments"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: comments."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-9.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-11.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: comments.

## comments

<div class="comment"></div>

#### Functions

<a name="comments.createCommentController"></a><span class="ts" id=4373 data-target="#details-4373" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">createCommentController</span><span>(</span><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#CommentController">CommentController</a></span>
<div class="details collapse" id="details-4373">
<div class="comment"><p>Creates a new <a href="#CommentController">comment controller</a> instance.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>An <code>id</code> for the comment controller.</p>
</div></td></tr>
<tr><td><span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>A human-readable string for the comment controller.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#CommentController">CommentController</a></td><td><div class="comment"><p>An instance of <a href="#CommentController">comment controller</a>.</p>
</div></td></tr>
</table>
</div>
</div>

## debug

<div class="comment"><p>Namespace for debug functionality.</p>
</div>

#### Variables

<a name="debug.activeDebugConsole"></a><span class="ts" id=4288 data-target="#details-4288" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">activeDebugConsole</span><span>: </span><a class="type-ref" href="#DebugConsole">DebugConsole</a></span>
<div class="details collapse" id="details-4288">
<div class="comment"><p>The currently active <a href="#DebugConsole">debug console</a>.
If no debug session is active, output sent to the debug console is not shown.</p>
</div>
</div>

<a name="debug.activeDebugSession"></a><span class="ts" id=4287 data-target="#details-4287" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">activeDebugSession</span><span>: </span><a class="type-ref" href="#DebugSession">DebugSession</a> &#124; <span class="type-intrinsic">undefined</span></span>
<div class="details collapse" id="details-4287">
<div class="comment"><p>The currently active <a href="#DebugSession">debug session</a> or <code>undefined</code>. The active debug session is the one
represented by the debug action floating window or the one currently shown in the drop down menu of the debug action floating window.
If no debug session is active, the value is <code>undefined</code>.</p>
</div>
</div>
