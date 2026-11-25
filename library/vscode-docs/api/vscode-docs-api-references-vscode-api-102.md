---
title: "VS Code API: workspace (cont. 7)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: workspace (cont. 7)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-101.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-103.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: workspace (cont. 7).

## workspace (cont. 7)

<a name="workspace.onDidCloseNotebookDocument"></a><span class="ts" id=3529 data-target="#details-3529" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidCloseNotebookDocument</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#NotebookDocument">NotebookDocument</a>&gt;</span>
<div class="details collapse" id="details-3529">
<div class="comment"><p>An event that is emitted when a <a href="#NotebookDocument">notebook</a> is disposed.</p>
<p><em>Note 1:</em> There is no guarantee that this event fires when an editor tab is closed.</p>
<p><em>Note 2:</em> A notebook can be open but not shown in an editor which means this event can fire
for a notebook that has not been shown in an editor.</p>
</div>
</div>

<a name="workspace.onDidCloseTextDocument"></a><span class="ts" id=3520 data-target="#details-3520" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidCloseTextDocument</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#TextDocument">TextDocument</a>&gt;</span>
<div class="details collapse" id="details-3520">
<div class="comment"><p>An event that is emitted when a <a href="#TextDocument">text document</a> is disposed or when the language id
of a text document <a href="#languages.setTextDocumentLanguage">has been changed</a>.</p>
<p><em>Note 1:</em> There is no guarantee that this event fires when an editor tab is closed, use the
<a href="#window.onDidChangeVisibleTextEditors">onDidChangeVisibleTextEditors</a>-event to know when editors change.</p>
<p><em>Note 2:</em> A document can be open but not shown in an editor which means this event can fire
for a document that has not been shown in an editor.</p>
</div>
</div>

## workspace (cont. 8)

<a name="workspace.onDidCreateFiles"></a><span class="ts" id=3531 data-target="#details-3531" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidCreateFiles</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#FileCreateEvent">FileCreateEvent</a>&gt;</span>
<div class="details collapse" id="details-3531">
<div class="comment"><p>An event that is emitted when files have been created.</p>
<p><em>Note:</em> This event is triggered by user gestures, like creating a file from the
explorer, or from the <a href="#workspace.applyEdit">workspace.applyEdit</a>-api, but this event is <em>not</em> fired when
files change on disk, e.g triggered by another application, or when using the
<a href="#FileSystem">workspace.fs</a>-api.</p>
</div>
</div>

<a name="workspace.onDidDeleteFiles"></a><span class="ts" id=3533 data-target="#details-3533" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidDeleteFiles</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#FileDeleteEvent">FileDeleteEvent</a>&gt;</span>
<div class="details collapse" id="details-3533">
<div class="comment"><p>An event that is emitted when files have been deleted.</p>
<p><em>Note 1:</em> This event is triggered by user gestures, like deleting a file from the
explorer, or from the <a href="#workspace.applyEdit">workspace.applyEdit</a>-api, but this event is <em>not</em> fired when
files change on disk, e.g triggered by another application, or when using the
<a href="#FileSystem">workspace.fs</a>-api.</p>
<p><em>Note 2:</em> When deleting a folder with children only one event is fired.</p>
</div>
</div>
