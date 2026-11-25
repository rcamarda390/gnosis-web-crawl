---
title: "VS Code API: <a name=\"ChatResponseStream\"></a><span class=\"code-item\" id=4908>ChatResponseStream</span> (cont. 4)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"ChatResponseStream\"></a><span class=\"code-item\" id=4908>ChatResponseStream</span> (cont. 4)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-159.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-161.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="ChatResponseStream"></a><span class="code-item" id=4908>ChatResponseStream</span> (cont. 4).

## <a name="ChatResponseStream"></a><span class="code-item" id=4908>ChatResponseStream</span> (cont. 4)

<a name="ChatResponseStream.markdown"></a><span class="ts" id=4910 data-target="#details-4910" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">markdown</span><span>(</span><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#MarkdownString">MarkdownString</a><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-4910">
<div class="comment"><p>Push a markdown part to this stream. Short-hand for
<code>push(new ChatResponseMarkdownPart(value))</code>.</p>
<p><em>See also</em>
<a href="#ChatResponseStream.push">ChatResponseStream.push</a></p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#MarkdownString">MarkdownString</a></td><td><div class="comment"><p>A markdown string or a string that should be interpreted as markdown. The boolean form of <a href="#MarkdownString.isTrusted">MarkdownString.isTrusted</a> is NOT supported.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="ChatResponseStream"></a><span class="code-item" id=4908>ChatResponseStream</span> (cont. 5)

<a name="ChatResponseStream.progress"></a><span class="ts" id=4924 data-target="#details-4924" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">progress</span><span>(</span><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-4924">
<div class="comment"><p>Push a progress part to this stream. Short-hand for
<code>push(new ChatResponseProgressPart(value))</code>.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>A progress message</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="ChatResponseStream"></a><span class="code-item" id=4908>ChatResponseStream</span> (cont. 6)

<a name="ChatResponseStream.push"></a><span class="ts" id=4931 data-target="#details-4931" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">push</span><span>(</span><span class="ident">part</span><span>: </span><a class="type-ref" href="#ChatResponsePart">ChatResponsePart</a><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-4931">
<div class="comment"><p>Pushes a part to this stream.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">part</span><span>: </span><a class="type-ref" href="#ChatResponsePart">ChatResponsePart</a></td><td><div class="comment"><p>A response part, rendered or metadata</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
