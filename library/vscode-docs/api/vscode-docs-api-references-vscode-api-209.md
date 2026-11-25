---
title: "VS Code API: <a name=\"CustomEditorProvider\"></a><span class=\"code-item\" id=2535>CustomEditorProvider&lt;T&gt;</span> (co"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"CustomEditorProvider\"></a><span class=\"code-item\" id=2535>CustomEditorProvider&lt;T&gt;</span> (co."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-208.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-210.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="CustomEditorProvider"></a><span class="code-item" id=2535>CustomEditorProvider&lt;T&gt;</span> (co.

## <a name="CustomEditorProvider"></a><span class="code-item" id=2535>CustomEditorProvider&lt;T&gt;</span> (cont. 11)

<a name="CustomEditorProvider.saveCustomDocument"></a><span class="ts" id=2539 data-target="#details-2539" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">saveCustomDocument</span><span>(</span><span class="ident">document</span><span>: </span><span class="type-ref">T</span>, <span class="ident">cancellation</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-2539">
<div class="comment"><p>Save a custom document.</p>
<p>This method is invoked by the editor when the user saves a custom editor. This can happen when the user
triggers save while the custom editor is active, by commands such as <code>save all</code>, or by auto save if enabled.</p>
<p>The implementer must persist the custom editor. This usually means writing the
file data for the custom document to disk. After <a href="#CustomEditorProvider.saveCustomDocument">saveCustomDocument</a> completes, any associated
editor instances will no longer be marked as dirty.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">document</span><span>: </span><span class="type-ref">T</span></td><td><div class="comment"><p>Document to save.</p>
</div></td></tr>
<tr><td><span class="ident">cancellation</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>Token that signals the save is no longer required (for example, if another save was triggered).</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</td><td><div class="comment"><p>A <a href="#Thenable">Thenable</a> that saving has completed.</p>

## <a name="CustomEditorProvider"></a><span class="code-item" id=2535>CustomEditorProvider&lt;T&gt;</span> (cont. 12)

</div></td></tr>
</table>
</div>
</div>

<a name="CustomEditorProvider.saveCustomDocumentAs"></a><span class="ts" id=2543 data-target="#details-2543" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">saveCustomDocumentAs</span><span>(</span><span class="ident">document</span><span>: </span><span class="type-ref">T</span>, <span class="ident">destination</span><span>: </span><a class="type-ref" href="#Uri">Uri</a>, <span class="ident">cancellation</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-2543">
<div class="comment"><p>Save a custom document to a different location.</p>
<p>This method is invoked by the editor when the user triggers &#39;save as&#39; on a custom editor. The implementer must
persist the custom editor to <a href="#CustomEditorProvider.saveCustomDocumentAs.destination">destination</a>.</p>
<p>When the user accepts save as, the current editor is be replaced by an non-dirty editor for the newly saved file.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">document</span><span>: </span><span class="type-ref">T</span></td><td><div class="comment"><p>Document to save.</p>
</div></td></tr>
<tr><td><span class="ident">destination</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>Location to save to.</p>
</div></td></tr>
<tr><td><span class="ident">cancellation</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>Token that signals the save is no longer required.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
