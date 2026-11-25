---
title: "VS Code API: <a name=\"CancellationToken\"></a><span class=\"code-item\" id=439>CancellationToken</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"CancellationToken\"></a><span class=\"code-item\" id=439>CancellationToken</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-144.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-146.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="CancellationToken"></a><span class="code-item" id=439>CancellationToken</span>.

## <a name="CancellationToken"></a><span class="code-item" id=439>CancellationToken</span>

<div class="comment"><p>A cancellation token is passed to an asynchronous or long running
operation to request cancellation, like cancelling a request
for completion items because the user continued to type.</p>
<p>To get an instance of a <code>CancellationToken</code> use a
<a href="#CancellationTokenSource">CancellationTokenSource</a>.</p>
</div>

#### Properties

<a name="CancellationToken.isCancellationRequested"></a><span class="ts" id=440 data-target="#details-440" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">isCancellationRequested</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-440">
<div class="comment"><p>Is <code>true</code> when the token has been cancelled, <code>false</code> otherwise.</p>
</div>
</div>

<a name="CancellationToken.onCancellationRequested"></a><span class="ts" id=441 data-target="#details-441" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onCancellationRequested</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<span class="type-intrinsic">any</span>&gt;</span>
<div class="details collapse" id="details-441">
<div class="comment"><p>An <a href="#Event">Event</a> which fires upon cancellation.</p>
</div>
</div>

## <a name="CancellationTokenSource"></a><span class="code-item" id=442>CancellationTokenSource</span>

<div class="comment"><p>A cancellation source creates and controls a <a href="#CancellationToken">cancellation token</a>.</p>
</div>

#### Constructors

<a name="CancellationTokenSource.CancellationTokenSource"></a><span class="ts" id=444 data-target="#details-444" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">CancellationTokenSource</span><span>(</span><span>)</span><span>: </span><a class="type-ref" href="#CancellationTokenSource">CancellationTokenSource</a></span>
<div class="details collapse" id="details-444">
<div class="comment"></div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#CancellationTokenSource">CancellationTokenSource</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

<a name="CancellationTokenSource.token"></a><span class="ts" id=445 data-target="#details-445" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></span>
<div class="details collapse" id="details-445">
<div class="comment"><p>The cancellation token of this source.</p>
</div>
</div>

#### Methods
