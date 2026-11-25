---
title: "VS Code API: <a name=\"DocumentColorProvider\"></a><span class=\"code-item\" id=1386>DocumentColorProvider</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"DocumentColorProvider\"></a><span class=\"code-item\" id=1386>DocumentColorProvider</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-252.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-254.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="DocumentColorProvider"></a><span class="code-item" id=1386>DocumentColorProvider</span> (cont. 1).

## <a name="DocumentColorProvider"></a><span class="code-item" id=1386>DocumentColorProvider</span> (cont. 1)

<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#ColorPresentation">ColorPresentation</a>[]&gt;</td><td><div class="comment"><p>An array of color presentations or a thenable that resolves to such. The lack of a result
can be signaled by returning <code>undefined</code>, <code>null</code>, or an empty array.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="DocumentColorProvider"></a><span class="code-item" id=1386>DocumentColorProvider</span> (cont. 2)

<a name="DocumentColorProvider.provideDocumentColors"></a><span class="ts" id=1388 data-target="#details-1388" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">provideDocumentColors</span><span>(</span><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#ColorInformation">ColorInformation</a>[]&gt;</span>
<div class="details collapse" id="details-1388">
<div class="comment"><p>Provide colors for the given document.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a></td><td><div class="comment"><p>The document in which the command was invoked.</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#ColorInformation">ColorInformation</a>[]&gt;</td><td><div class="comment"><p>An array of <a href="#ColorInformation">color information</a> or a thenable that resolves to such. The lack of a result
can be signaled by returning <code>undefined</code>, <code>null</code>, or an empty array.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="DocumentDropEdit"></a><span class="code-item" id=1573>DocumentDropEdit</span>

<div class="comment"><p>An edit operation applied <a href="#DocumentDropEditProvider">on drop</a>.</p>
</div>

#### Constructors
