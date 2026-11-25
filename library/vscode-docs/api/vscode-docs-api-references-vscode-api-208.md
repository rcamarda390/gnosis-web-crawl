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
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-207.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-209.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="CustomEditorProvider"></a><span class="code-item" id=2535>CustomEditorProvider&lt;T&gt;</span> (co.

## <a name="CustomEditorProvider"></a><span class="code-item" id=2535>CustomEditorProvider&lt;T&gt;</span> (cont. 9)

<a name="CustomEditorProvider.revertCustomDocument"></a><span class="ts" id=2548 data-target="#details-2548" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">revertCustomDocument</span><span>(</span><span class="ident">document</span><span>: </span><span class="type-ref">T</span>, <span class="ident">cancellation</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-2548">
<div class="comment"><p>Revert a custom document to its last saved state.</p>
<p>This method is invoked by the editor when the user triggers <code>File: Revert File</code> in a custom editor. (Note that
this is only used using the editor&#39;s <code>File: Revert File</code> command and not on a <code>git revert</code> of the file).</p>
<p>The implementer must make sure all editor instances (webviews) for <a href="#CustomEditorProvider.revertCustomDocument.document">document</a>
are displaying the document in the same state is saved in. This usually means reloading the file from the
workspace.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">document</span><span>: </span><span class="type-ref">T</span></td><td><div class="comment"><p>Document to revert.</p>
</div></td></tr>
<tr><td><span class="ident">cancellation</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>Token that signals the revert is no longer required.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>

## <a name="CustomEditorProvider"></a><span class="code-item" id=2535>CustomEditorProvider&lt;T&gt;</span> (cont. 10)

<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</td><td><div class="comment"><p>A <a href="#Thenable">Thenable</a> signaling that the revert has completed.</p>
</div></td></tr>
</table>
</div>
</div>
