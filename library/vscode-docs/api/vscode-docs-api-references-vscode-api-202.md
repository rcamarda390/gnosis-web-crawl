---
title: "VS Code API: <a name=\"CustomDocumentEditEvent\"></a><span class=\"code-item\" id=2503>CustomDocumentEditEvent&lt;T&gt;</spa"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"CustomDocumentEditEvent\"></a><span class=\"code-item\" id=2503>CustomDocumentEditEvent&lt;T&gt;</spa."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-201.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-203.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="CustomDocumentEditEvent"></a><span class="code-item" id=2503>CustomDocumentEditEvent&lt;T&gt;</spa.

## <a name="CustomDocumentEditEvent"></a><span class="code-item" id=2503>CustomDocumentEditEvent&lt;T&gt;</span> (cont. 1)

<a name="CustomDocumentEditEvent.redo"></a><span class="ts" id=2509 data-target="#details-2509" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">redo</span><span>(</span><span>)</span><span>: </span><span class="type-intrinsic">void</span> &#124; <span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-2509">
<div class="comment"><p>Redo the edit operation.</p>
<p>This is invoked by the editor when the user redoes this edit. To implement <code>redo</code>, your
extension should restore the document and editor to the state they were in just after this
edit was added to the editor&#39;s internal edit stack by <a href="#CustomEditorProvider.onDidChangeCustomDocument">CustomEditorProvider.onDidChangeCustomDocument</a>.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span> &#124; <span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="CustomDocumentEditEvent"></a><span class="code-item" id=2503>CustomDocumentEditEvent&lt;T&gt;</span> (cont. 2)

<a name="CustomDocumentEditEvent.undo"></a><span class="ts" id=2507 data-target="#details-2507" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">undo</span><span>(</span><span>)</span><span>: </span><span class="type-intrinsic">void</span> &#124; <span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-2507">
<div class="comment"><p>Undo the edit operation.</p>
<p>This is invoked by the editor when the user undoes this edit. To implement <code>undo</code>, your
extension should restore the document and editor to the state they were in just before this
edit was added to the editor&#39;s internal edit stack by <a href="#CustomEditorProvider.onDidChangeCustomDocument">CustomEditorProvider.onDidChangeCustomDocument</a>.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span> &#124; <span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
