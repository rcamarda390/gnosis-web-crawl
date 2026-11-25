---
title: "VS Code API: <a name=\"ChatResponseMarkdownPart\"></a><span class=\"code-item\" id=4933>ChatResponseMarkdownPart</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"ChatResponseMarkdownPart\"></a><span class=\"code-item\" id=4933>ChatResponseMarkdownPart</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-155.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-157.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="ChatResponseMarkdownPart"></a><span class="code-item" id=4933>ChatResponseMarkdownPart</span>.

## <a name="ChatResponseMarkdownPart"></a><span class="code-item" id=4933>ChatResponseMarkdownPart</span>

<div class="comment"><p>Represents a part of a chat response that is formatted as Markdown.</p>
</div>

#### Constructors

<a name="ChatResponseMarkdownPart.ChatResponseMarkdownPart"></a><span class="ts" id=4935 data-target="#details-4935" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">ChatResponseMarkdownPart</span><span>(</span><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#MarkdownString">MarkdownString</a><span>)</span><span>: </span><a class="type-ref" href="#ChatResponseMarkdownPart">ChatResponseMarkdownPart</a></span>
<div class="details collapse" id="details-4935">
<div class="comment"><p>Create a new ChatResponseMarkdownPart.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#MarkdownString">MarkdownString</a></td><td><div class="comment"><p>A markdown string or a string that should be interpreted as markdown. The boolean form of <a href="#MarkdownString.isTrusted">MarkdownString.isTrusted</a> is NOT supported.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ChatResponseMarkdownPart">ChatResponseMarkdownPart</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

<a name="ChatResponseMarkdownPart.value"></a><span class="ts" id=4937 data-target="#details-4937" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">value</span><span>: </span><a class="type-ref" href="#MarkdownString">MarkdownString</a></span>
<div class="details collapse" id="details-4937">
<div class="comment"><p>A markdown string or a string that should be interpreted as markdown.</p>
</div>
</div>

## <a name="ChatResponsePart"></a><span class="code-item" id=4972>ChatResponsePart</span>

<div class="comment"><p>Represents the different chat response types.</p>
</div>

<a name="ChatResponsePart"></a><span class="ts" id=4972 data-target="#details-4972" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">ChatResponsePart</span><span>: </span><a class="type-ref" href="#ChatResponseMarkdownPart">ChatResponseMarkdownPart</a> &#124; <a class="type-ref" href="#ChatResponseFileTreePart">ChatResponseFileTreePart</a> &#124; <a class="type-ref" href="#ChatResponseAnchorPart">ChatResponseAnchorPart</a> &#124; <a class="type-ref" href="#ChatResponseProgressPart">ChatResponseProgressPart</a> &#124; <a class="type-ref" href="#ChatResponseReferencePart">ChatResponseReferencePart</a> &#124; <a class="type-ref" href="#ChatResponseCommandButtonPart">ChatResponseCommandButtonPart</a></span>
