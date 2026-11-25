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
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-204.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-206.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="CustomEditorProvider"></a><span class="code-item" id=2535>CustomEditorProvider&lt;T&gt;</span> (co.

## <a name="CustomEditorProvider"></a><span class="code-item" id=2535>CustomEditorProvider&lt;T&gt;</span> (cont. 3)

<a name="CustomEditorProvider.backupCustomDocument"></a><span class="ts" id=2552 data-target="#details-2552" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">backupCustomDocument</span><span>(</span><span class="ident">document</span><span>: </span><span class="type-ref">T</span>, <span class="ident">context</span><span>: </span><a class="type-ref" href="#CustomDocumentBackupContext">CustomDocumentBackupContext</a>, <span class="ident">cancellation</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#CustomDocumentBackup">CustomDocumentBackup</a>&gt;</span>
<div class="details collapse" id="details-2552">
<div class="comment"><p>Back up a dirty custom document.</p>
<p>Backups are used for hot exit and to prevent data loss. Your <a href="#CustomEditorProvider.backupCustomDocument">backupCustomDocument</a> method should persist the resource in
its current state, i.e. with the edits applied. Most commonly this means saving the resource to disk in
the <code>ExtensionContext.storagePath</code>. When the editor reloads and your custom editor is opened for a resource,
your extension should first check to see if any backups exist for the resource. If there is a backup, your
extension should load the file contents from there instead of from the resource in the workspace.</p>
<p><a href="#CustomEditorProvider.backupCustomDocument">backupCustomDocument</a> is triggered approximately one second after the user stops editing the document. If the user
rapidly edits the document, <a href="#CustomEditorProvider.backupCustomDocument">backupCustomDocument</a> will not be invoked until the editing stops.</p>
<p><a href="#CustomEditorProvider.backupCustomDocument">backupCustomDocument</a> is not invoked when <code>auto save</code> is enabled (since auto save already persists the resource).</p>
</div>

## <a name="CustomEditorProvider"></a><span class="code-item" id=2535>CustomEditorProvider&lt;T&gt;</span> (cont. 4)

<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">document</span><span>: </span><span class="type-ref">T</span></td><td><div class="comment"><p>Document to backup.</p>
</div></td></tr>
<tr><td><span class="ident">context</span><span>: </span><a class="type-ref" href="#CustomDocumentBackupContext">CustomDocumentBackupContext</a></td><td><div class="comment"><p>Information that can be used to backup the document.</p>
</div></td></tr>
<tr><td><span class="ident">cancellation</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>Token that signals the current backup since a new backup is coming in. It is up to your
extension to decided how to respond to cancellation. If for example your extension is backing up a large file
in an operation that takes time to complete, your extension may decide to finish the ongoing backup rather
than cancelling it to ensure that the editor has some valid backup.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#CustomDocumentBackup">CustomDocumentBackup</a>&gt;</td><td><div class="comment"><p>A <a href="#Thenable">Thenable</a> signaling that the backup has completed.</p>
</div></td></tr>
</table>
</div>
</div>
