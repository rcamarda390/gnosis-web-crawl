---
title: "VS Code API: <a name=\"ChatResponseProgressPart\"></a><span class=\"code-item\" id=4955>ChatResponseProgressPart</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"ChatResponseProgressPart\"></a><span class=\"code-item\" id=4955>ChatResponseProgressPart</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-156.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-158.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="ChatResponseProgressPart"></a><span class="code-item" id=4955>ChatResponseProgressPart</span>.

## <a name="ChatResponseProgressPart"></a><span class="code-item" id=4955>ChatResponseProgressPart</span>

<div class="comment"><p>Represents a part of a chat response that is a progress message.</p>
</div>

#### Constructors

<a name="ChatResponseProgressPart.ChatResponseProgressPart"></a><span class="ts" id=4957 data-target="#details-4957" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">ChatResponseProgressPart</span><span>(</span><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#ChatResponseProgressPart">ChatResponseProgressPart</a></span>
<div class="details collapse" id="details-4957">
<div class="comment"><p>Create a new ChatResponseProgressPart.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>A progress message</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ChatResponseProgressPart">ChatResponseProgressPart</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

<a name="ChatResponseProgressPart.value"></a><span class="ts" id=4959 data-target="#details-4959" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4959">
<div class="comment"><p>The progress message</p>
</div>
</div>

## <a name="ChatResponseReferencePart"></a><span class="code-item" id=4960>ChatResponseReferencePart</span>

<div class="comment"><p>Represents a part of a chat response that is a reference, rendered separately from the content.</p>
</div>

#### Constructors

<a name="ChatResponseReferencePart.ChatResponseReferencePart"></a><span class="ts" id=4962 data-target="#details-4962" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">ChatResponseReferencePart</span><span>(</span><span class="ident">value</span><span>: </span><a class="type-ref" href="#Uri">Uri</a> &#124; <a class="type-ref" href="#Location">Location</a>, <span class="ident">iconPath</span><span>?</span><span>: </span><a class="type-ref" href="#IconPath">IconPath</a><span>)</span><span>: </span><a class="type-ref" href="#ChatResponseReferencePart">ChatResponseReferencePart</a></span>
<div class="details collapse" id="details-4962">
<div class="comment"><p>Create a new ChatResponseReferencePart.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">value</span><span>: </span><a class="type-ref" href="#Uri">Uri</a> &#124; <a class="type-ref" href="#Location">Location</a></td><td><div class="comment"><p>A uri or location</p>
</div></td></tr>
<tr><td><span class="ident">iconPath</span><span>?</span><span>: </span><a class="type-ref" href="#IconPath">IconPath</a></td><td><div class="comment"><p>Icon for the reference shown in UI</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ChatResponseReferencePart">ChatResponseReferencePart</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties
