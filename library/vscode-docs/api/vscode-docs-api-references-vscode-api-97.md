---
title: "VS Code API: window (cont. 64)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: window (cont. 64)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-96.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-98.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: window (cont. 64).

## window (cont. 64)

<a name="window.showWorkspaceFolderPick"></a><span class="ts" id=2745 data-target="#details-2745" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">showWorkspaceFolderPick</span><span>(</span><span class="ident">options</span><span>?</span><span>: </span><a class="type-ref" href="#WorkspaceFolderPickOptions">WorkspaceFolderPickOptions</a><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#WorkspaceFolder">WorkspaceFolder</a>&gt;</span>
<div class="details collapse" id="details-2745">
<div class="comment"><p>Shows a selection list of <a href="#workspace.workspaceFolders">workspace folders</a> to pick from.
Returns <code>undefined</code> if no folder is open.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">options</span><span>?</span><span>: </span><a class="type-ref" href="#WorkspaceFolderPickOptions">WorkspaceFolderPickOptions</a></td><td><div class="comment"><p>Configures the behavior of the workspace folder list.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#WorkspaceFolder">WorkspaceFolder</a>&gt;</td><td><div class="comment"><p>A promise that resolves to the workspace folder or <code>undefined</code>.</p>
</div></td></tr>
</table>
</div>
</div>

## window (cont. 65)

<a name="window.withProgress"></a><span class="ts" id=2797 data-target="#details-2797" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">withProgress</span><span>&lt;</span>R<span>&gt;</span><span>(</span><span class="ident">options</span><span>: </span><a class="type-ref" href="#ProgressOptions">ProgressOptions</a>, <span class="ident">task</span><span>: </span>(progress: <a class="type-ref" href="#Progress&amp;lt;T&amp;gt;">Progress</a>&lt;{increment: <span class="type-intrinsic">number</span>, message: <span class="type-intrinsic">string</span>}&gt;, token: <a class="type-ref" href="#CancellationToken">CancellationToken</a>) =&gt; <span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#R">R</a>&gt;<span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#R">R</a>&gt;</span>
<div class="details collapse" id="details-2797">
<div class="comment"><p>Show progress in the editor. Progress is shown while running the given callback
and while the promise it returned isn&#39;t resolved nor rejected. The location at which
progress should show (and other details) is defined via the passed <a href="#ProgressOptions">ProgressOptions</a>.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">options</span><span>: </span><a class="type-ref" href="#ProgressOptions">ProgressOptions</a></td><td><div class="comment"><p>A <a href="#ProgressOptions">ProgressOptions</a>-object describing the options to use for showing progress, like its location</p>
</div></td></tr>
