---
title: "VS Code API: <a name=\"ChatRequestTurn\"></a><span class=\"code-item\" id=4830>ChatRequestTurn</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"ChatRequestTurn\"></a><span class=\"code-item\" id=4830>ChatRequestTurn</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-152.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-154.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="ChatRequestTurn"></a><span class="code-item" id=4830>ChatRequestTurn</span> (cont. 1).

## <a name="ChatRequestTurn"></a><span class="code-item" id=4830>ChatRequestTurn</span> (cont. 1)

<a name="ChatRequestTurn.references"></a><span class="ts" id=4841 data-target="#details-4841" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">references</span><span>: </span><a class="type-ref" href="#ChatPromptReference">ChatPromptReference</a>[]</span>
<div class="details collapse" id="details-4841">
<div class="comment"><p>The references that were used in this message.</p>
</div>
</div>

<a name="ChatRequestTurn.toolReferences"></a><span class="ts" id=4842 data-target="#details-4842" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">toolReferences</span><span>: </span>readonly <a class="type-ref" href="#ChatLanguageModelToolReference">ChatLanguageModelToolReference</a>[]</span>
<div class="details collapse" id="details-4842">
<div class="comment"><p>The list of tools were attached to this request.</p>
</div>
</div>

## <a name="ChatResponseAnchorPart"></a><span class="code-item" id=4948>ChatResponseAnchorPart</span>

<div class="comment"><p>Represents a part of a chat response that is an anchor, that is rendered as a link to a target.</p>
</div>

#### Constructors

<a name="ChatResponseAnchorPart.ChatResponseAnchorPart"></a><span class="ts" id=4950 data-target="#details-4950" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">ChatResponseAnchorPart</span><span>(</span><span class="ident">value</span><span>: </span><a class="type-ref" href="#Uri">Uri</a> &#124; <a class="type-ref" href="#Location">Location</a>, <span class="ident">title</span><span>?</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#ChatResponseAnchorPart">ChatResponseAnchorPart</a></span>
<div class="details collapse" id="details-4950">
<div class="comment"><p>Create a new ChatResponseAnchorPart.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">value</span><span>: </span><a class="type-ref" href="#Uri">Uri</a> &#124; <a class="type-ref" href="#Location">Location</a></td><td><div class="comment"><p>A uri or location.</p>
</div></td></tr>
<tr><td><span class="ident">title</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>An optional title that is rendered with value.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ChatResponseAnchorPart">ChatResponseAnchorPart</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

## <a name="ChatResponseAnchorPart"></a><span class="code-item" id=4948>ChatResponseAnchorPart</span> (cont. 1)

<a name="ChatResponseAnchorPart.title"></a><span class="ts" id=4954 data-target="#details-4954" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">title</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4954">
<div class="comment"><p>An optional title that is rendered with value.</p>
</div>
</div>

<a name="ChatResponseAnchorPart.value"></a><span class="ts" id=4953 data-target="#details-4953" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">value</span><span>: </span><a class="type-ref" href="#Uri">Uri</a> &#124; <a class="type-ref" href="#Location">Location</a></span>
<div class="details collapse" id="details-4953">
<div class="comment"><p>The target of this anchor.</p>
</div>
</div>
