---
title: "VS Code API: <a name=\"DocumentDropEditProvider\"></a><span class=\"code-item\" id=1584>DocumentDropEditProvider&lt;T&gt;</s"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"DocumentDropEditProvider\"></a><span class=\"code-item\" id=1584>DocumentDropEditProvider&lt;T&gt;</s."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-255.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-257.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="DocumentDropEditProvider"></a><span class="code-item" id=1584>DocumentDropEditProvider&lt;T&gt;</s.

## <a name="DocumentDropEditProvider"></a><span class="code-item" id=1584>DocumentDropEditProvider&lt;T&gt;</span> (cont. 3)

<a name="DocumentDropEditProvider.resolveDocumentDropEdit"></a><span class="ts" id=1593 data-target="#details-1593" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">resolveDocumentDropEdit</span><span>(</span><span class="ident">edit</span><span>: </span><span class="type-ref">T</span>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<span class="type-ref">T</span>&gt;</span>
<div class="details collapse" id="details-1593">
<div class="comment"><p>Optional method which fills in the <a href="#DocumentDropEdit.additionalEdit">DocumentDropEdit.additionalEdit</a> before the edit is applied.</p>
<p>This is called once per edit and should be used if generating the complete edit may take a long time.
Resolve can only be used to change <a href="#DocumentDropEdit.additionalEdit">DocumentDropEdit.additionalEdit</a>.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">edit</span><span>: </span><span class="type-ref">T</span></td><td><div class="comment"><p>The <a href="#DocumentDropEdit">DocumentDropEdit</a> to resolve.</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<span class="type-ref">T</span>&gt;</td><td><div class="comment"><p>The resolved edit or a thenable that resolves to such. It is OK to return the given
<code>edit</code>. If no result is returned, the given <code>edit</code> is used.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="DocumentDropEditProviderMetadata"></a><span class="code-item" id=1596>DocumentDropEditProviderMetadata</span>

<div class="comment"><p>Provides additional metadata about how a <a href="#DocumentDropEditProvider">DocumentDropEditProvider</a> works.</p>
</div>

#### Properties

<a name="DocumentDropEditProviderMetadata.dropMimeTypes"></a><span class="ts" id=1598 data-target="#details-1598" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">dropMimeTypes</span><span>: </span>readonly <span class="type-intrinsic">string</span>[]</span>
<div class="details collapse" id="details-1598">
<div class="comment"><p>List of <a href="#DataTransfer">DataTransfer</a> mime types that the provider can handle.</p>
<p>This can either be an exact mime type such as <code>image/png</code>, or a wildcard pattern such as <code>image/*</code>.</p>
<p>Use <code>text/uri-list</code> for resources dropped from the explorer or other tree views in the workbench.</p>
<p>Use <code>files</code> to indicate that the provider should be invoked if any <a href="#DataTransferFile">files</a> are present in the <a href="#DataTransfer">DataTransfer</a>.
Note that <a href="#DataTransferFile">DataTransferFile</a> entries are only created when dropping content from outside the editor, such as
from the operating system.</p>
</div>
</div>
