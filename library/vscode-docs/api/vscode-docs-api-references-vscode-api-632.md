---
title: "VS Code API: <a name=\"TextDocumentContentProvider\"></a><span class=\"code-item\" id=497>TextDocumentContentProvider</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TextDocumentContentProvider\"></a><span class=\"code-item\" id=497>TextDocumentContentProvider</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-631.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-633.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TextDocumentContentProvider"></a><span class="code-item" id=497>TextDocumentContentProvider</span>.

## <a name="TextDocumentContentProvider"></a><span class="code-item" id=497>TextDocumentContentProvider</span> (cont. 1)

<a name="TextDocumentContentProvider.provideTextDocumentContent"></a><span class="ts" id=500 data-target="#details-500" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">provideTextDocumentContent</span><span>(</span><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<span class="type-intrinsic">string</span>&gt;</span>
<div class="details collapse" id="details-500">
<div class="comment"><p>Provide textual content for a given uri.</p>
<p>The editor will use the returned string-content to create a readonly
<a href="#TextDocument">document</a>. Resources allocated should be released when
the corresponding document has been <a href="#workspace.onDidCloseTextDocument">closed</a>.</p>
<p><strong>Note</strong>: The contents of the created <a href="#TextDocument">document</a> might not be
identical to the provided text due to end-of-line-sequence normalization.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>An uri which scheme matches the scheme this provider was <a href="#workspace.registerTextDocumentContentProvider">registered</a> for.</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>

## <a name="TextDocumentContentProvider"></a><span class="code-item" id=497>TextDocumentContentProvider</span> (cont. 2)

<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<span class="type-intrinsic">string</span>&gt;</td><td><div class="comment"><p>A string or a thenable that resolves to such.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="TextDocumentSaveReason"></a><span class="code-item" id=3290>TextDocumentSaveReason</span>

<div class="comment"><p>Represents reasons why a text document is saved.</p>
</div>

#### Enumeration Members

<a name="TextDocumentSaveReason.Manual"></a><span class="ts" id=3291 data-target="#details-3291" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Manual</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-3291">
<div class="comment"><p>Manually triggered, e.g. by the user pressing save, by starting debugging,
or by an API call.</p>
</div>
</div>

<a name="TextDocumentSaveReason.AfterDelay"></a><span class="ts" id=3292 data-target="#details-3292" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">AfterDelay</span><span>: </span><span class="type-literal">2</span></span>
<div class="details collapse" id="details-3292">
<div class="comment"><p>Automatic after a delay.</p>
</div>
</div>

<a name="TextDocumentSaveReason.FocusOut"></a><span class="ts" id=3293 data-target="#details-3293" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">FocusOut</span><span>: </span><span class="type-literal">3</span></span>
<div class="details collapse" id="details-3293">
<div class="comment"><p>When the editor lost focus.</p>
</div>
</div>
