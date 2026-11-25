---
title: "VS Code API: window (cont. 4)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: window (cont. 4)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-69.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-71.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: window (cont. 4).

## window (cont. 4)

<a name="window.onDidChangeActiveTextEditor"></a><span class="ts" id=2872 data-target="#details-2872" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeActiveTextEditor</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#TextEditor">TextEditor</a> &#124; <span class="type-intrinsic">undefined</span>&gt;</span>
<div class="details collapse" id="details-2872">
<div class="comment"><p>An <a href="#Event">Event</a> which fires when the <a href="#window.activeTextEditor">active editor</a>
has changed. <em>Note</em> that the event also fires when the active editor changes
to <code>undefined</code>.</p>
</div>
</div>

<a name="window.onDidChangeNotebookEditorSelection"></a><span class="ts" id=2882 data-target="#details-2882" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeNotebookEditorSelection</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#NotebookEditorSelectionChangeEvent">NotebookEditorSelectionChangeEvent</a>&gt;</span>
<div class="details collapse" id="details-2882">
<div class="comment"><p>An <a href="#Event">Event</a> which fires when the <a href="#NotebookEditor.selections">notebook editor selections</a>
have changed.</p>
</div>
</div>

## window (cont. 5)

<a name="window.onDidChangeNotebookEditorVisibleRanges"></a><span class="ts" id=2883 data-target="#details-2883" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeNotebookEditorVisibleRanges</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#NotebookEditorVisibleRangesChangeEvent">NotebookEditorVisibleRangesChangeEvent</a>&gt;</span>
<div class="details collapse" id="details-2883">
<div class="comment"><p>An <a href="#Event">Event</a> which fires when the <a href="#NotebookEditor.visibleRanges">notebook editor visible ranges</a>
have changed.</p>
</div>
</div>

<a name="window.onDidChangeTerminalShellIntegration"></a><span class="ts" id=2890 data-target="#details-2890" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeTerminalShellIntegration</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#TerminalShellIntegrationChangeEvent">TerminalShellIntegrationChangeEvent</a>&gt;</span>
<div class="details collapse" id="details-2890">
<div class="comment"><p>Fires when shell integration activates or one of its properties changes in a terminal.</p>
</div>
</div>

<a name="window.onDidChangeTerminalState"></a><span class="ts" id=2889 data-target="#details-2889" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeTerminalState</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#Terminal">Terminal</a>&gt;</span>
<div class="details collapse" id="details-2889">
<div class="comment"><p>An <a href="#Event">Event</a> which fires when a <a href="#Terminal.state">terminal&#39;s state</a> has changed.</p>
</div>
</div>
