---
title: "VS Code API: <a name=\"DocumentDropEdit\"></a><span class=\"code-item\" id=1573>DocumentDropEdit</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"DocumentDropEdit\"></a><span class=\"code-item\" id=1573>DocumentDropEdit</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-253.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-255.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="DocumentDropEdit"></a><span class="code-item" id=1573>DocumentDropEdit</span> (cont. 1).

## <a name="DocumentDropEdit"></a><span class="code-item" id=1573>DocumentDropEdit</span> (cont. 1)

<a name="DocumentDropEdit.DocumentDropEdit"></a><span class="ts" id=1575 data-target="#details-1575" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">DocumentDropEdit</span><span>(</span><span class="ident">insertText</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#SnippetString">SnippetString</a>, <span class="ident">title</span><span>?</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">kind</span><span>?</span><span>: </span><a class="type-ref" href="#DocumentDropOrPasteEditKind">DocumentDropOrPasteEditKind</a><span>)</span><span>: </span><a class="type-ref" href="#DocumentDropEdit">DocumentDropEdit</a></span>
<div class="details collapse" id="details-1575">
<div class="comment"></div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">insertText</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#SnippetString">SnippetString</a></td><td><div class="comment"><p>The text or snippet to insert at the drop location.</p>
</div></td></tr>
<tr><td><span class="ident">title</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>Human readable label that describes the edit.</p>
</div></td></tr>
<tr><td><span class="ident">kind</span><span>?</span><span>: </span><a class="type-ref" href="#DocumentDropOrPasteEditKind">DocumentDropOrPasteEditKind</a></td><td><div class="comment"><p><a href="#DocumentDropOrPasteEditKind">Kind</a> of the edit.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#DocumentDropEdit">DocumentDropEdit</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

## <a name="DocumentDropEdit"></a><span class="code-item" id=1573>DocumentDropEdit</span> (cont. 2)

<a name="DocumentDropEdit.additionalEdit"></a><span class="ts" id=1583 data-target="#details-1583" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">additionalEdit</span><span>?</span><span>: </span><a class="type-ref" href="#WorkspaceEdit">WorkspaceEdit</a></span>
<div class="details collapse" id="details-1583">
<div class="comment"><p>An optional additional edit to apply on drop.</p>
</div>
</div>

<a name="DocumentDropEdit.insertText"></a><span class="ts" id=1582 data-target="#details-1582" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">insertText</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#SnippetString">SnippetString</a></span>
<div class="details collapse" id="details-1582">
<div class="comment"><p>The text or snippet to insert at the drop location.</p>
</div>
</div>

<a name="DocumentDropEdit.kind"></a><span class="ts" id=1580 data-target="#details-1580" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">kind</span><span>?</span><span>: </span><a class="type-ref" href="#DocumentDropOrPasteEditKind">DocumentDropOrPasteEditKind</a></span>
<div class="details collapse" id="details-1580">
<div class="comment"><p><a href="#DocumentDropOrPasteEditKind">Kind</a> of the edit.</p>
</div>
</div>

<a name="DocumentDropEdit.title"></a><span class="ts" id=1579 data-target="#details-1579" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">title</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-1579">
<div class="comment"><p>Human readable label that describes the edit.</p>
</div>
</div>
