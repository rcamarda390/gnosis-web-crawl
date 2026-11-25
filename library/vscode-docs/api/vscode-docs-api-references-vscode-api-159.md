---
title: "VS Code API: <a name=\"ChatResponseStream\"></a><span class=\"code-item\" id=4908>ChatResponseStream</span> (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"ChatResponseStream\"></a><span class=\"code-item\" id=4908>ChatResponseStream</span> (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-158.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-160.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="ChatResponseStream"></a><span class="code-item" id=4908>ChatResponseStream</span> (cont. 2).

## <a name="ChatResponseStream"></a><span class="code-item" id=4908>ChatResponseStream</span> (cont. 2)

<a name="ChatResponseStream.button"></a><span class="ts" id=4917 data-target="#details-4917" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">button</span><span>(</span><span class="ident">command</span><span>: </span><a class="type-ref" href="#Command">Command</a><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-4917">
<div class="comment"><p>Push a command button part to this stream. Short-hand for
<code>push(new ChatResponseCommandButtonPart(value, title))</code>.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">command</span><span>: </span><a class="type-ref" href="#Command">Command</a></td><td><div class="comment"><p>A Command that will be executed when the button is clicked.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="ChatResponseStream"></a><span class="code-item" id=4908>ChatResponseStream</span> (cont. 3)

<a name="ChatResponseStream.filetree"></a><span class="ts" id=4920 data-target="#details-4920" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">filetree</span><span>(</span><span class="ident">value</span><span>: </span><a class="type-ref" href="#ChatResponseFileTree">ChatResponseFileTree</a>[], <span class="ident">baseUri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-4920">
<div class="comment"><p>Push a filetree part to this stream. Short-hand for
<code>push(new ChatResponseFileTreePart(value))</code>.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">value</span><span>: </span><a class="type-ref" href="#ChatResponseFileTree">ChatResponseFileTree</a>[]</td><td><div class="comment"><p>File tree data.</p>
</div></td></tr>
<tr><td><span class="ident">baseUri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>The base uri to which this file tree is relative.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
