---
title: "VS Code API: window (cont. 6)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: window (cont. 6)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-70.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-72.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: window (cont. 6).

## window (cont. 6)

<a name="window.onDidChangeTextEditorOptions"></a><span class="ts" id=2876 data-target="#details-2876" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeTextEditorOptions</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#TextEditorOptionsChangeEvent">TextEditorOptionsChangeEvent</a>&gt;</span>
<div class="details collapse" id="details-2876">
<div class="comment"><p>An <a href="#Event">Event</a> which fires when the options of an editor have changed.</p>
</div>
</div>

<a name="window.onDidChangeTextEditorSelection"></a><span class="ts" id=2874 data-target="#details-2874" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeTextEditorSelection</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#TextEditorSelectionChangeEvent">TextEditorSelectionChangeEvent</a>&gt;</span>
<div class="details collapse" id="details-2874">
<div class="comment"><p>An <a href="#Event">Event</a> which fires when the selection in an editor has changed.</p>
</div>
</div>

<a name="window.onDidChangeTextEditorViewColumn"></a><span class="ts" id=2877 data-target="#details-2877" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeTextEditorViewColumn</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#TextEditorViewColumnChangeEvent">TextEditorViewColumnChangeEvent</a>&gt;</span>
<div class="details collapse" id="details-2877">
<div class="comment"><p>An <a href="#Event">Event</a> which fires when the view column of an editor has changed.</p>
</div>
</div>

## window (cont. 7)

<a name="window.onDidChangeTextEditorVisibleRanges"></a><span class="ts" id=2875 data-target="#details-2875" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeTextEditorVisibleRanges</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#TextEditorVisibleRangesChangeEvent">TextEditorVisibleRangesChangeEvent</a>&gt;</span>
<div class="details collapse" id="details-2875">
<div class="comment"><p>An <a href="#Event">Event</a> which fires when the visible ranges of an editor has changed.</p>
</div>
</div>

<a name="window.onDidChangeVisibleNotebookEditors"></a><span class="ts" id=2879 data-target="#details-2879" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeVisibleNotebookEditors</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;readonly <a class="type-ref" href="#NotebookEditor">NotebookEditor</a>[]&gt;</span>
<div class="details collapse" id="details-2879">
<div class="comment"><p>An <a href="#Event">Event</a> which fires when the <a href="#window.visibleNotebookEditors">visible notebook editors</a>
has changed.</p>
</div>
</div>

<a name="window.onDidChangeVisibleTextEditors"></a><span class="ts" id=2873 data-target="#details-2873" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeVisibleTextEditors</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;readonly <a class="type-ref" href="#TextEditor">TextEditor</a>[]&gt;</span>
<div class="details collapse" id="details-2873">
<div class="comment"><p>An <a href="#Event">Event</a> which fires when the array of <a href="#window.visibleTextEditors">visible editors</a>
has changed.</p>
</div>
</div>
