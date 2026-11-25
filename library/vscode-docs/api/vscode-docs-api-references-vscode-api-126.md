---
title: "VS Code API: workspace (cont. 58)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: workspace (cont. 58)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-125.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-127.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: workspace (cont. 58).

## workspace (cont. 58)

<a name="workspace.saveAs"></a><span class="ts" id=3418 data-target="#details-3418" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">saveAs</span><span>(</span><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#Uri">Uri</a>&gt;</span>
<div class="details collapse" id="details-3418">
<div class="comment"><p>Saves the editor identified by the given resource to a new file name as provided by the user and
returns the resulting resource or <code>undefined</code> if save was not successful or cancelled or no editor
with the given resource was found.</p>
<p><strong>Note</strong> that an editor with the provided resource must be opened in order to be saved as.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>the associated uri for the opened editor to save as.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#Uri">Uri</a>&gt;</td><td><div class="comment"><p>A thenable that resolves when the save-as operation has finished.</p>
</div></td></tr>
</table>
</div>
</div>

## workspace (cont. 59)

<a name="workspace.updateWorkspaceFolders"></a><span class="ts" id=3395 data-target="#details-3395" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">updateWorkspaceFolders</span><span>(</span><span class="ident">start</span><span>: </span><span class="type-intrinsic">number</span>, <span class="ident">deleteCount</span><span>: </span><span class="type-intrinsic">number</span>, <span>...</span><span class="ident">workspaceFoldersToAdd</span><span>: </span>Array&lt;{name: <span class="type-intrinsic">string</span>, uri: <a class="type-ref" href="#Uri">Uri</a>}&gt;<span>)</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-3395">
<div class="comment"><p>This method replaces <code>deleteCount</code> <a href="#workspace.workspaceFolders">workspace folders</a> starting at index <code>start</code>
by an optional set of <code>workspaceFoldersToAdd</code> on the <code>vscode.workspace.workspaceFolders</code> array. This &quot;splice&quot;
behavior can be used to add, remove and change workspace folders in a single operation.</p>
<p><strong>Note:</strong> in some cases calling this method may result in the currently executing extensions (including the
one that called this method) to be terminated and restarted. For example when the first workspace folder is
added, removed or changed the (deprecated) <code>rootPath</code> property is updated to point to the first workspace
folder. Another case is when transitioning from an empty or single-folder workspace into a multi-folder
workspace (see also: <a href="https://code.visualstudio.com/docs/editor/workspaces">https://code.visualstudio.com/docs/editor/workspaces</a>).</p>
<p>Use the <a href="#workspace.onDidChangeWorkspaceFolders">onDidChangeWorkspaceFolders()</a> event to get notified when the
workspace folders have been updated.</p>
