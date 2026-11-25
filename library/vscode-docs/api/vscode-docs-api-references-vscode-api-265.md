---
title: "VS Code API: <a name=\"DocumentLinkProvider\"></a><span class=\"code-item\" id=1351>DocumentLinkProvider&lt;T&gt;</span> (co"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"DocumentLinkProvider\"></a><span class=\"code-item\" id=1351>DocumentLinkProvider&lt;T&gt;</span> (co."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-264.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-266.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="DocumentLinkProvider"></a><span class="code-item" id=1351>DocumentLinkProvider&lt;T&gt;</span> (co.

## <a name="DocumentLinkProvider"></a><span class="code-item" id=1351>DocumentLinkProvider&lt;T&gt;</span> (cont. 1)

<a name="DocumentLinkProvider.provideDocumentLinks"></a><span class="ts" id=1354 data-target="#details-1354" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">provideDocumentLinks</span><span>(</span><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<span class="type-ref">T</span>[]&gt;</span>
<div class="details collapse" id="details-1354">
<div class="comment"><p>Provide links for the given document. Note that the editor ships with a default provider that detects
<code>http(s)</code> and <code>file</code> links.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a></td><td><div class="comment"><p>The document in which the command was invoked.</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<span class="type-ref">T</span>[]&gt;</td><td><div class="comment"><p>An array of <a href="#DocumentLink">document links</a> or a thenable that resolves to such. The lack of a result
can be signaled by returning <code>undefined</code>, <code>null</code>, or an empty array.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="DocumentLinkProvider"></a><span class="code-item" id=1351>DocumentLinkProvider&lt;T&gt;</span> (cont. 2)

<a name="DocumentLinkProvider.resolveDocumentLink"></a><span class="ts" id=1358 data-target="#details-1358" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">resolveDocumentLink</span><span>(</span><span class="ident">link</span><span>: </span><span class="type-ref">T</span>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<span class="type-ref">T</span>&gt;</span>
<div class="details collapse" id="details-1358">
<div class="comment"><p>Given a link fill in its <a href="#DocumentLink.target">target</a>. This method is called when an incomplete
link is selected in the UI. Providers can implement this method and return incomplete links
(without target) from the <a href="#DocumentLinkProvider.provideDocumentLinks">provideDocumentLinks</a> method which
often helps to improve performance.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">link</span><span>: </span><span class="type-ref">T</span></td><td><div class="comment"><p>The link that is to be resolved.</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<span class="type-ref">T</span>&gt;</td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
