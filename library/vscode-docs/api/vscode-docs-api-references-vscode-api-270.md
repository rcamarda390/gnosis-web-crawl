---
title: "VS Code API: <a name=\"DocumentPasteEditProvider\"></a><span class=\"code-item\" id=1605>DocumentPasteEditProvider&lt;T&gt;<"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"DocumentPasteEditProvider\"></a><span class=\"code-item\" id=1605>DocumentPasteEditProvider&lt;T&gt;<."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-269.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-271.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="DocumentPasteEditProvider"></a><span class="code-item" id=1605>DocumentPasteEditProvider&lt;T&gt;<.

## <a name="DocumentPasteEditProvider"></a><span class="code-item" id=1605>DocumentPasteEditProvider&lt;T&gt;</span> (cont. 5)

<a name="DocumentPasteEditProvider.resolveDocumentPasteEdit"></a><span class="ts" id=1621 data-target="#details-1621" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">resolveDocumentPasteEdit</span><span>(</span><span class="ident">pasteEdit</span><span>: </span><span class="type-ref">T</span>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<span class="type-ref">T</span>&gt;</span>
<div class="details collapse" id="details-1621">
<div class="comment"><p>Optional method which fills in the <a href="#DocumentPasteEdit.additionalEdit">DocumentPasteEdit.additionalEdit</a> before the edit is applied.</p>
<p>This is called once per edit and should be used if generating the complete edit may take a long time.
Resolve can only be used to change <a href="#DocumentPasteEdit.insertText">DocumentPasteEdit.insertText</a> or <a href="#DocumentPasteEdit.additionalEdit">DocumentPasteEdit.additionalEdit</a>.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">pasteEdit</span><span>: </span><span class="type-ref">T</span></td><td><div class="comment"><p>The <a href="#DocumentPasteEdit">DocumentPasteEdit</a> to resolve.</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<span class="type-ref">T</span>&gt;</td><td><div class="comment"><p>The resolved paste edit or a thenable that resolves to such. It is OK to return the given

## <a name="DocumentPasteEditProvider"></a><span class="code-item" id=1605>DocumentPasteEditProvider&lt;T&gt;</span> (cont. 6)

<code>pasteEdit</code>. If no result is returned, the given <code>pasteEdit</code> is used.</p>
</div></td></tr>
</table>
</div>
</div>
