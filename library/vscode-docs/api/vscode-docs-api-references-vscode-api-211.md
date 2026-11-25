---
title: "VS Code API: <a name=\"CustomReadonlyEditorProvider\"></a><span class=\"code-item\" id=2523>CustomReadonlyEditorProvider&lt;"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"CustomReadonlyEditorProvider\"></a><span class=\"code-item\" id=2523>CustomReadonlyEditorProvider&lt;."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-210.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-212.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="CustomReadonlyEditorProvider"></a><span class="code-item" id=2523>CustomReadonlyEditorProvider&lt;.

## <a name="CustomReadonlyEditorProvider"></a><span class="code-item" id=2523>CustomReadonlyEditorProvider&lt;T&gt;</span> (cont. 1)

<a name="CustomReadonlyEditorProvider.openCustomDocument"></a><span class="ts" id=2526 data-target="#details-2526" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">openCustomDocument</span><span>(</span><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a>, <span class="ident">openContext</span><span>: </span><a class="type-ref" href="#CustomDocumentOpenContext">CustomDocumentOpenContext</a>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><span class="type-ref">T</span> &#124; <span class="type-ref">Thenable</span>&lt;<span class="type-ref">T</span>&gt;</span>
<div class="details collapse" id="details-2526">
<div class="comment"><p>Create a new document for a given resource.</p>
<p><code>openCustomDocument</code> is called when the first time an editor for a given resource is opened. The opened
document is then passed to <a href="#CustomReadonlyEditorProvider.resolveCustomEditor">resolveCustomEditor</a> so that the editor can be shown to the user.</p>
<p>Already opened <a href="#CustomDocument">CustomDocuments</a> are re-used if the user opened additional editors. When all editors for a
given resource are closed, the <a href="#CustomDocument">CustomDocuments</a> is disposed of. Opening an editor at this point will
trigger another call to <code>openCustomDocument</code>.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>Uri of the document to open.</p>
</div></td></tr>

## <a name="CustomReadonlyEditorProvider"></a><span class="code-item" id=2523>CustomReadonlyEditorProvider&lt;T&gt;</span> (cont. 2)

<tr><td><span class="ident">openContext</span><span>: </span><a class="type-ref" href="#CustomDocumentOpenContext">CustomDocumentOpenContext</a></td><td><div class="comment"><p>Additional information about the opening custom document.</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token that indicates the result is no longer needed.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">T</span> &#124; <span class="type-ref">Thenable</span>&lt;<span class="type-ref">T</span>&gt;</td><td><div class="comment"><p>The custom document.</p>
</div></td></tr>
</table>
</div>
</div>
