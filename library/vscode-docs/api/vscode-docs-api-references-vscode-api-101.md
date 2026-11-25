---
title: "VS Code API: workspace (cont. 5)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: workspace (cont. 5)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-100.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-102.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: workspace (cont. 5).

## workspace (cont. 5)

<a name="workspace.workspaceFolders"></a><span class="ts" id=3514 data-target="#details-3514" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">workspaceFolders</span><span>: </span>readonly <a class="type-ref" href="#WorkspaceFolder">WorkspaceFolder</a>[] &#124; <span class="type-intrinsic">undefined</span></span>
<div class="details collapse" id="details-3514">
<div class="comment"><p>List of workspace folders (0-N) that are open in the editor. <code>undefined</code> when no workspace
has been opened.</p>
<p>Refer to <a href="https://code.visualstudio.com/docs/editor/workspaces">https://code.visualstudio.com/docs/editor/workspaces</a> for more information
on workspaces.</p>
</div>
</div>

#### Events

<a name="workspace.onDidChangeConfiguration"></a><span class="ts" id=3536 data-target="#details-3536" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeConfiguration</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#ConfigurationChangeEvent">ConfigurationChangeEvent</a>&gt;</span>
<div class="details collapse" id="details-3536">
<div class="comment"><p>An event that is emitted when the <a href="#WorkspaceConfiguration">configuration</a> changed.</p>
</div>
</div>

<a name="workspace.onDidChangeNotebookDocument"></a><span class="ts" id=3525 data-target="#details-3525" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeNotebookDocument</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#NotebookDocumentChangeEvent">NotebookDocumentChangeEvent</a>&gt;</span>
<div class="details collapse" id="details-3525">
<div class="comment"><p>An event that is emitted when a <a href="#NotebookDocument">notebook</a> has changed.</p>
</div>
</div>

## workspace (cont. 6)

<a name="workspace.onDidChangeTextDocument"></a><span class="ts" id=3521 data-target="#details-3521" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeTextDocument</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#TextDocumentChangeEvent">TextDocumentChangeEvent</a>&gt;</span>
<div class="details collapse" id="details-3521">
<div class="comment"><p>An event that is emitted when a <a href="#TextDocument">text document</a> is changed. This usually happens
when the <a href="#TextDocument.getText">contents</a> changes but also when other things like the
<a href="#TextDocument.isDirty">dirty</a>-state changes.</p>
</div>
</div>

<a name="workspace.onDidChangeWorkspaceFolders"></a><span class="ts" id=3517 data-target="#details-3517" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeWorkspaceFolders</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#WorkspaceFoldersChangeEvent">WorkspaceFoldersChangeEvent</a>&gt;</span>
<div class="details collapse" id="details-3517">
<div class="comment"><p>An event that is emitted when a workspace folder is added or removed.</p>
<p><strong>Note:</strong> this event will not fire if the first workspace folder is added, removed or changed,
because in that case the currently executing extensions (including the one that listens to this
event) will be terminated and restarted so that the (deprecated) <code>rootPath</code> property is updated
to point to the first workspace folder.</p>
</div>
</div>
