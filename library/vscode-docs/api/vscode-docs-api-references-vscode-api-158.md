---
title: "VS Code API: <a name=\"ChatResponseReferencePart\"></a><span class=\"code-item\" id=4960>ChatResponseReferencePart</span> (c"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"ChatResponseReferencePart\"></a><span class=\"code-item\" id=4960>ChatResponseReferencePart</span> (c."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-157.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-159.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="ChatResponseReferencePart"></a><span class="code-item" id=4960>ChatResponseReferencePart</span> (c.

## <a name="ChatResponseReferencePart"></a><span class="code-item" id=4960>ChatResponseReferencePart</span> (cont. 1)

<a name="ChatResponseReferencePart.iconPath"></a><span class="ts" id=4966 data-target="#details-4966" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">iconPath</span><span>?</span><span>: </span><a class="type-ref" href="#IconPath">IconPath</a></span>
<div class="details collapse" id="details-4966">
<div class="comment"><p>The icon for the reference.</p>
</div>
</div>

<a name="ChatResponseReferencePart.value"></a><span class="ts" id=4965 data-target="#details-4965" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">value</span><span>: </span><a class="type-ref" href="#Uri">Uri</a> &#124; <a class="type-ref" href="#Location">Location</a></span>
<div class="details collapse" id="details-4965">
<div class="comment"><p>The reference target.</p>
</div>
</div>

## <a name="ChatResponseStream"></a><span class="code-item" id=4908>ChatResponseStream</span>

<div class="comment"><p>The ChatResponseStream is how a participant is able to return content to the chat view. It provides several methods for streaming different types of content
which will be rendered in an appropriate way in the chat view. A participant can use the helper method for the type of content it wants to return, or it
can instantiate a <a href="#ChatResponsePart">ChatResponsePart</a> and use the generic <a href="#ChatResponseStream.push">ChatResponseStream.push</a> method to return it.</p>
</div>

#### Methods

## <a name="ChatResponseStream"></a><span class="code-item" id=4908>ChatResponseStream</span> (cont. 1)

<a name="ChatResponseStream.anchor"></a><span class="ts" id=4913 data-target="#details-4913" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">anchor</span><span>(</span><span class="ident">value</span><span>: </span><a class="type-ref" href="#Uri">Uri</a> &#124; <a class="type-ref" href="#Location">Location</a>, <span class="ident">title</span><span>?</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-4913">
<div class="comment"><p>Push an anchor part to this stream. Short-hand for
<code>push(new ChatResponseAnchorPart(value, title))</code>.
An anchor is an inline reference to some type of resource.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">value</span><span>: </span><a class="type-ref" href="#Uri">Uri</a> &#124; <a class="type-ref" href="#Location">Location</a></td><td><div class="comment"><p>A uri or location.</p>
</div></td></tr>
<tr><td><span class="ident">title</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>An optional title that is rendered with value.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
