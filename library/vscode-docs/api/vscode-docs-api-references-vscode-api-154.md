---
title: "VS Code API: <a name=\"ChatResponseCommandButtonPart\"></a><span class=\"code-item\" id=4967>ChatResponseCommandButtonPart</"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"ChatResponseCommandButtonPart\"></a><span class=\"code-item\" id=4967>ChatResponseCommandButtonPart</."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-153.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-155.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="ChatResponseCommandButtonPart"></a><span class="code-item" id=4967>ChatResponseCommandButtonPart</.

## <a name="ChatResponseCommandButtonPart"></a><span class="code-item" id=4967>ChatResponseCommandButtonPart</span>

<div class="comment"><p>Represents a part of a chat response that is a button that executes a command.</p>
</div>

#### Constructors

<a name="ChatResponseCommandButtonPart.ChatResponseCommandButtonPart"></a><span class="ts" id=4969 data-target="#details-4969" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">ChatResponseCommandButtonPart</span><span>(</span><span class="ident">value</span><span>: </span><a class="type-ref" href="#Command">Command</a><span>)</span><span>: </span><a class="type-ref" href="#ChatResponseCommandButtonPart">ChatResponseCommandButtonPart</a></span>
<div class="details collapse" id="details-4969">
<div class="comment"><p>Create a new ChatResponseCommandButtonPart.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">value</span><span>: </span><a class="type-ref" href="#Command">Command</a></td><td><div class="comment"><p>A Command that will be executed when the button is clicked.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ChatResponseCommandButtonPart">ChatResponseCommandButtonPart</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

<a name="ChatResponseCommandButtonPart.value"></a><span class="ts" id=4971 data-target="#details-4971" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">value</span><span>: </span><a class="type-ref" href="#Command">Command</a></span>
<div class="details collapse" id="details-4971">
<div class="comment"><p>The command that will be executed when the button is clicked.</p>
</div>
</div>

## <a name="ChatResponseFileTree"></a><span class="code-item" id=4938>ChatResponseFileTree</span>

<div class="comment"><p>Represents a file tree structure in a chat response.</p>
</div>

#### Properties

<a name="ChatResponseFileTree.children"></a><span class="ts" id=4940 data-target="#details-4940" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">children</span><span>?</span><span>: </span><a class="type-ref" href="#ChatResponseFileTree">ChatResponseFileTree</a>[]</span>
<div class="details collapse" id="details-4940">
<div class="comment"><p>An array of child file trees, if the current file tree is a directory.</p>
</div>
</div>

<a name="ChatResponseFileTree.name"></a><span class="ts" id=4939 data-target="#details-4939" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">name</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4939">
<div class="comment"><p>The name of the file or directory.</p>
</div>
</div>
