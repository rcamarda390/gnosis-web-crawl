---
title: "VS Code API: <a name=\"DocumentPasteEdit\"></a><span class=\"code-item\" id=1624>DocumentPasteEdit</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"DocumentPasteEdit\"></a><span class=\"code-item\" id=1624>DocumentPasteEdit</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-265.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-267.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="DocumentPasteEdit"></a><span class="code-item" id=1624>DocumentPasteEdit</span>.

## <a name="DocumentPasteEdit"></a><span class="code-item" id=1624>DocumentPasteEdit</span>

<div class="comment"><p>An edit the applies a paste operation.</p>
</div>

#### Constructors

<a name="DocumentPasteEdit.DocumentPasteEdit"></a><span class="ts" id=1626 data-target="#details-1626" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">DocumentPasteEdit</span><span>(</span><span class="ident">insertText</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#SnippetString">SnippetString</a>, <span class="ident">title</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">kind</span><span>: </span><a class="type-ref" href="#DocumentDropOrPasteEditKind">DocumentDropOrPasteEditKind</a><span>)</span><span>: </span><a class="type-ref" href="#DocumentPasteEdit">DocumentPasteEdit</a></span>
<div class="details collapse" id="details-1626">
<div class="comment"><p>Create a new paste edit.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">insertText</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#SnippetString">SnippetString</a></td><td><div class="comment"><p>The text or snippet to insert at the pasted locations.</p>
</div></td></tr>
<tr><td><span class="ident">title</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>Human readable label that describes the edit.</p>
</div></td></tr>
<tr><td><span class="ident">kind</span><span>: </span><a class="type-ref" href="#DocumentDropOrPasteEditKind">DocumentDropOrPasteEditKind</a></td><td><div class="comment"><p><a href="#DocumentDropOrPasteEditKind">Kind</a> of the edit.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#DocumentPasteEdit">DocumentPasteEdit</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

## <a name="DocumentPasteEdit"></a><span class="code-item" id=1624>DocumentPasteEdit</span> (cont. 1)

<a name="DocumentPasteEdit.additionalEdit"></a><span class="ts" id=1633 data-target="#details-1633" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">additionalEdit</span><span>?</span><span>: </span><a class="type-ref" href="#WorkspaceEdit">WorkspaceEdit</a></span>
<div class="details collapse" id="details-1633">
<div class="comment"><p>An optional additional edit to apply on paste.</p>
</div>
</div>

<a name="DocumentPasteEdit.insertText"></a><span class="ts" id=1632 data-target="#details-1632" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">insertText</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#SnippetString">SnippetString</a></span>
<div class="details collapse" id="details-1632">
<div class="comment"><p>The text or snippet to insert at the pasted locations.</p>
<p>If your edit requires more advanced insertion logic, set this to an empty string and provide an <a href="#DocumentPasteEdit.additionalEdit">additional edit</a> instead.</p>
</div>
</div>

<a name="DocumentPasteEdit.kind"></a><span class="ts" id=1631 data-target="#details-1631" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">kind</span><span>: </span><a class="type-ref" href="#DocumentDropOrPasteEditKind">DocumentDropOrPasteEditKind</a></span>
<div class="details collapse" id="details-1631">
<div class="comment"><p><a href="#DocumentDropOrPasteEditKind">Kind</a> of the edit.</p>
</div>
</div>

<a name="DocumentPasteEdit.title"></a><span class="ts" id=1630 data-target="#details-1630" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">title</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-1630">
<div class="comment"><p>Human readable label that describes the edit.</p>
</div>
</div>
