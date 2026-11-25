---
title: "VS Code API: workspace (cont. 9)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: workspace (cont. 9)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-102.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-104.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: workspace (cont. 9).

## workspace (cont. 9)

<a name="workspace.onDidGrantWorkspaceTrust"></a><span class="ts" id=3538 data-target="#details-3538" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidGrantWorkspaceTrust</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-3538">
<div class="comment"><p>Event that fires when the current workspace has been trusted.</p>
</div>
</div>

<a name="workspace.onDidOpenNotebookDocument"></a><span class="ts" id=3528 data-target="#details-3528" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidOpenNotebookDocument</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#NotebookDocument">NotebookDocument</a>&gt;</span>
<div class="details collapse" id="details-3528">
<div class="comment"><p>An event that is emitted when a <a href="#NotebookDocument">notebook</a> is opened.</p>
</div>
</div>

## workspace (cont. 10)

<a name="workspace.onDidOpenTextDocument"></a><span class="ts" id=3519 data-target="#details-3519" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidOpenTextDocument</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#TextDocument">TextDocument</a>&gt;</span>
<div class="details collapse" id="details-3519">
<div class="comment"><p>An event that is emitted when a <a href="#TextDocument">text document</a> is opened or when the language id
of a text document <a href="#languages.setTextDocumentLanguage">has been changed</a>.</p>
<p>To add an event listener when a visible text document is opened, use the <a href="#TextEditor">TextEditor</a> events in the
<a href="#window">window</a> namespace. Note that:</p>
<ul>
<li>The event is emitted before the <a href="#TextDocument">document</a> is updated in the
<a href="#window.activeTextEditor">active text editor</a></li>
<li>When a <a href="#TextDocument">text document</a> is already open (e.g.: open in another <a href="#window.visibleTextEditors">visible text editor</a>) this event is not emitted</li>
</ul>
</div>
</div>

## workspace (cont. 11)

<a name="workspace.onDidRenameFiles"></a><span class="ts" id=3535 data-target="#details-3535" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidRenameFiles</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#FileRenameEvent">FileRenameEvent</a>&gt;</span>
<div class="details collapse" id="details-3535">
<div class="comment"><p>An event that is emitted when files have been renamed.</p>
<p><em>Note 1:</em> This event is triggered by user gestures, like renaming a file from the
explorer, and from the <a href="#workspace.applyEdit">workspace.applyEdit</a>-api, but this event is <em>not</em> fired when
files change on disk, e.g triggered by another application, or when using the
<a href="#FileSystem">workspace.fs</a>-api.</p>
<p><em>Note 2:</em> When renaming a folder with children only one event is fired.</p>
</div>
</div>

<a name="workspace.onDidSaveNotebookDocument"></a><span class="ts" id=3527 data-target="#details-3527" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidSaveNotebookDocument</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#NotebookDocument">NotebookDocument</a>&gt;</span>
<div class="details collapse" id="details-3527">
<div class="comment"><p>An event that is emitted when a <a href="#NotebookDocument">notebook</a> is saved.</p>
</div>
</div>
